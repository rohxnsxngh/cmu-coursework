import numpy as np


class CTC(object):

    def __init__(self, BLANK=0):
        """
        Initialize instance variables

        Argument(s)
        -----------
        
        BLANK (int, optional): blank label index. Default 0.
        """
        self.BLANK = BLANK


    def extend_target_with_blank(self, target):
        """Extend target sequence with blank.

        Input
        -----
        target: (np.array, dim = (target_len,))
                target output
        ex: [B,IY,IY,F]

        Return
        ------
        extSymbols: (np.array, dim = (2 * target_len + 1,))
                    extended target sequence with blanks
        ex: [-,B,-,IY,-,IY,-,F,-]

        skipConnect: (np.array, dim = (2 * target_len + 1,))
                    skip connections
        ex: [0,0,0,1,0,0,0,1,0]
        """
        # Insert blanks between each target symbol and at the beginning and end
        extended_symbols = [self.BLANK]
        for symbol in target:
            extended_symbols.append(symbol)
            extended_symbols.append(self.BLANK)

        N = len(extended_symbols)

        # Compute skip connections for faster decoding
        skip_connect = np.zeros(N)
        for i in range(2, N):
            if extended_symbols[i] != self.BLANK and \
               extended_symbols[i-2] != self.BLANK and \
               extended_symbols[i] != extended_symbols[i-2]:
                skip_connect[i] = 1

        extended_symbols = np.array(extended_symbols).reshape((N,))
        skip_connect = np.array(skip_connect).reshape((N,))

        return extended_symbols, skip_connect


    def get_forward_probs(self, logits, extended_symbols, skip_connect):
        """Compute forward probabilities.

        Input
        -----
        logits: (np.array, dim = (input_len, len(Symbols)))
                predict (log) probabilities

                To get a certain symbol i's logit as a certain time stamp t:
                p(t,s(i)) = logits[t, qextSymbols[i]]

        extSymbols: (np.array, dim = (2 * target_len + 1,))
                    extended label sequence with blanks

        skipConnect: (np.array, dim = (2 * target_len + 1,))
                    skip connections

        Return
        ------
        alpha: (np.array, dim = (input_len, 2 * target_len + 1))
                forward probabilities
        """
        S, T = len(extended_symbols), len(logits)
        alpha = np.zeros(shape=(T, S))

        # Initialize first time step
        alpha[0, 0] = logits[0, extended_symbols[0]]
        if S > 1:
            alpha[0, 1] = logits[0, extended_symbols[1]]
        
        # Forward pass through time and symbols
        for t in range(1, T):
            for s in range(S):
                symbol_prob = logits[t, extended_symbols[s]]
                
                # Case 1: Move from previous symbol
                if s >= 1:
                    alpha[t, s] = alpha[t-1, s-1] * symbol_prob
                
                # Case 2: Stay on current symbol
                if s >= 0:
                    alpha[t, s] += alpha[t-1, s] * symbol_prob
                
                # Case 3: Skip connection if applicable
                if s >= 2 and skip_connect[s]:
                    alpha[t, s] += alpha[t-1, s-2] * symbol_prob

        return alpha


    def get_backward_probs(self, logits, extended_symbols, skip_connect):
        """Compute backward probabilities.

        Input
        -----
        logits: (np.array, dim = (input_len, len(symbols)))
                predict (log) probabilities

                To get a certain symbol i's logit as a certain time stamp t:
                p(t,s(i)) = logits[t,extSymbols[i]]

        extSymbols: (np.array, dim = (2 * target_len + 1,))
                    extended label sequence with blanks

        skipConnect: (np.array, dim = (2 * target_len + 1,))
                    skip connections

        Return
        ------
        beta: (np.array, dim = (input_len, 2 * target_len + 1))
                backward probabilities
        """
        S, T = len(extended_symbols), len(logits)
        beta = np.zeros(shape=(T, S))

        # Initialize last time step
        beta[T-1, S-1] = 1.0
        if S > 1:
            beta[T-1, S-2] = 1.0
        
        # Backward pass through time and symbols
        for t in range(T-2, -1, -1):
            for s in range(S-1, -1, -1):
                # Case 1: Stay on current symbol
                if s < S:
                    beta[t, s] = beta[t+1, s] * logits[t+1, extended_symbols[s]]
                
                # Case 2: Move to next symbol
                if s < S-1:
                    beta[t, s] += beta[t+1, s+1] * logits[t+1, extended_symbols[s+1]]
                
                # Case 3: Skip connection if applicable
                if s < S-2 and skip_connect[s+2]:
                    beta[t, s] += beta[t+1, s+2] * logits[t+1, extended_symbols[s+2]]

        return beta
        

    def get_posterior_probs(self, alpha, beta):
        """Compute posterior probabilities.

        Input
        -----
        alpha: (np.array, dim = (input_len, 2 * target_len + 1))
                forward probability

        beta: (np.array, dim = (input_len, 2 * target_len + 1))
                backward probability

        Return
        ------
        gamma: (np.array, dim = (input_len, 2 * target_len + 1))
                posterior probability
        """
        [T, S] = alpha.shape
        gamma = np.zeros(shape=(T, S))

        for t in range(T):
            # Compute the denominator (sum over all paths)
            sumgamma = np.sum(alpha[t, :] * beta[t, :])
            
            # Avoid division by zero
            if sumgamma > 0:
                gamma[t, :] = alpha[t, :] * beta[t, :] / sumgamma

        return gamma


class CTCLoss(object):

    def __init__(self, BLANK=0):
        """
        Initialize instance variables

        Argument(s)
        -----------
        BLANK (int, optional): blank label index. Default 0.
        """
        super(CTCLoss, self).__init__()

        self.BLANK = BLANK
        self.gammas = []
        self.ctc = CTC()

    def __call__(self, logits, target, input_lengths, target_lengths):
        """Wrapper for the forward method"""
        return self.forward(logits, target, input_lengths, target_lengths)

    def forward(self, logits, target, input_lengths, target_lengths):
        """CTC loss forward

        Computes the CTC Loss by calculating forward, backward, and
        posterior proabilites, and then calculating the avg. loss between
        targets and predicted log probabilities

        Input
        -----
        logits [np.array, dim=(seq_length, batch_size, len(symbols)]:
            log probabilities (output sequence) from the RNN/GRU

        target [np.array, dim=(batch_size, padded_target_len)]:
            target sequences

        input_lengths [np.array, dim=(batch_size,)]:
            lengths of the inputs

        target_lengths [np.array, dim=(batch_size,)]:
            lengths of the target

        Returns
        -------
        loss [float]:
            avg. divergence between the posterior probability and the target
        """
        # Store inputs for backward pass
        self.logits = logits
        self.target = target
        self.input_lengths = input_lengths
        self.target_lengths = target_lengths

        # Output losses will be the mean loss over the batch
        B, _ = target.shape
        total_loss = np.zeros(B)
        self.extended_symbols = []

        for batch_itr in range(B):
            # Process each sequence in the batch
            
            # Extract current sequence and its logits
            target_seq = target[batch_itr, :target_lengths[batch_itr]]
            logit_seq = logits[:input_lengths[batch_itr], batch_itr, :]
            
            # Extend target with blanks and compute necessary probabilities
            ext_symbols, skip_connect = self.ctc.extend_target_with_blank(target_seq)
            self.extended_symbols.append(ext_symbols)
            
            # Forward-backward algorithm
            alpha = self.ctc.get_forward_probs(logit_seq, ext_symbols, skip_connect)
            beta = self.ctc.get_backward_probs(logit_seq, ext_symbols, skip_connect)
            
            # Compute posterior probabilities
            gamma = self.ctc.get_posterior_probs(alpha, beta)
            self.gammas.append(gamma)
            
            # Compute loss for this sequence
            T = logit_seq.shape[0]
            loss = 0.0
            for t in range(T):
                for s in range(len(ext_symbols)):
                    if gamma[t, s] > 0:
                        loss -= gamma[t, s] * np.log(logit_seq[t, ext_symbols[s]])
            
            total_loss[batch_itr] = loss    

        # Return average loss over all batches
        return np.sum(total_loss) / B
        

    def backward(self):
        """
        CTC loss backard

        Calculate the gradients w.r.t the parameters and return the derivative 
        w.r.t the inputs, xt and ht, to the cell.

        Input
        -----
        logits [np.array, dim=(seqlength, batch_size, len(Symbols)]:
            log probabilities (output sequence) from the RNN/GRU

        target [np.array, dim=(batch_size, padded_target_len)]:
            target sequences

        input_lengths [np.array, dim=(batch_size,)]:
            lengths of the inputs

        target_lengths [np.array, dim=(batch_size,)]:
            lengths of the target

        Returns
        -------
        dY [np.array, dim=(seq_length, batch_size, len(extended_symbols))]:
            derivative of divergence w.r.t the input symbols at each time
        """
        T, B, C = self.logits.shape
        dY = np.full_like(self.logits, 0)

        for batch_itr in range(B):
            # Get sequence information for current batch
            target_seq = self.target[batch_itr, :self.target_lengths[batch_itr]]
            logit_seq = self.logits[:self.input_lengths[batch_itr], batch_itr, :]
            
            ext_symbols = self.extended_symbols[batch_itr]
            gamma = self.gammas[batch_itr]
            
            # Compute gradients for this sequence
            T_len = self.input_lengths[batch_itr]
            for t in range(T_len):
                for s in range(len(ext_symbols)):
                    if gamma[t, s] > 0:
                        dY[t, batch_itr, ext_symbols[s]] -= gamma[t, s] / logit_seq[t, ext_symbols[s]]

        return dY