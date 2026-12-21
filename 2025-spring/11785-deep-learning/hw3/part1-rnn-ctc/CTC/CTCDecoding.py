import numpy as np

class GreedySearchDecoder(object):

    def __init__(self, symbol_set):
        """
        
        Initialize instance variables

        Argument(s)
        -----------

        symbol_set [list[str]]:
            all the symbols (the vocabulary without blank)

        """

        self.symbol_set = symbol_set


    def decode(self, y_probs):
        """

        Perform greedy search decoding

        Input
        -----

        y_probs [np.array, dim=(len(symbols) + 1, seq_length, batch_size)]
            batch size for part 1 will remain 1, but if you plan to use your
            implementation for part 2 you need to incorporate batch_size

        Returns
        -------

        decoded_path [str]:
            compressed symbol sequence i.e. without blanks or repeated symbols

        path_prob [float]:
            forward probability of the greedy path

        """
        decoded_path = []
        blank = 0
        path_prob = 1.0

        # Get sequence length and batch size
        if len(y_probs.shape) == 3:
            C, T, B = y_probs.shape
            # For now, assume batch_size=1
            probs = y_probs[:, :, 0]
        else:
            C, T = y_probs.shape
            probs = y_probs

        # Initialize previous symbol as blank to handle repeated symbols
        prev_symbol = blank
        
        # Iterate over sequence length
        for t in range(T):
            # Find the symbol with highest probability at this time step
            symbol_idx = np.argmax(probs[:, t])
            
            # Update path probability
            path_prob *= probs[symbol_idx, t]
            
            # If current symbol is not blank and not a repeat of the previous symbol
            if symbol_idx != blank and symbol_idx != prev_symbol:
                # Convert index to symbol from the symbol set
                # The symbol_set does not include blank, so we subtract 1 from index
                if symbol_idx > 0:  # Skip blank symbol (index 0)
                    symbol = self.symbol_set[symbol_idx-1]
                    decoded_path.append(symbol)
            
            # Update previous symbol
            prev_symbol = symbol_idx
        
        # Convert list of symbols to a string
        decoded_sequence = ''.join(decoded_path)
        
        return decoded_sequence, path_prob

class BeamSearchDecoder:
    def __init__(self, symbol_set, beam_width):
        """
        Initialize beam search decoder with vocabulary and beam width.
        
        Args:
            symbol_set (list[str]): Vocabulary without blank symbol
            beam_width (int): Maximum number of hypotheses to keep at each step
        """
        self.symbol_set = symbol_set
        self.beam_width = beam_width
    
    def decode(self, y_probs):
        """
        Perform beam search decoding on probability distribution.
        
        Args:
            y_probs (np.array): Shape (vocab_size+1, sequence_length, batch_size=1)
                                with blank symbol at index 0
        
        Returns:
            tuple: (best_path, merged_path_scores)
                - best_path (str): Highest probability transcription
                - merged_path_scores (dict): All paths with their probabilities
        """
        sequence_length = y_probs.shape[1]
        blank_idx = 0
        
        # Initialize search with empty path
        paths = {("", blank_idx): 1.0}
        
        # Process each timestep
        for t in range(sequence_length):
            new_paths = {}
            
            # Extend each candidate path
            for (prefix, last_idx), prefix_prob in paths.items():
                # Try adding each possible symbol
                for idx in range(len(self.symbol_set) + 1):
                    # Calculate new probability with current symbol
                    current_prob = prefix_prob * y_probs[idx, t, 0]
                    
                    # Handle blank symbol case
                    if idx == blank_idx:
                        new_key = (prefix, blank_idx)
                    else:
                        new_symbol = self.symbol_set[idx - 1]
                        
                        # Apply CTC collapsing rule
                        if idx == last_idx:
                            new_key = (prefix, idx)
                        else:
                            new_key = (prefix + new_symbol, idx)
                    
                    # Accumulate probabilities for identical paths
                    new_paths[new_key] = new_paths.get(new_key, 0) + current_prob
            
            # Prune beam for all but final timestep
            if t < sequence_length - 1:
                paths = dict(sorted(new_paths.items(), key=lambda x: x[1], reverse=True)[:self.beam_width])
            else:
                paths = new_paths
        
        # Merge paths that yield the same transcription
        merged_paths = {}
        for (path, _), prob in paths.items():
            merged_paths[path] = merged_paths.get(path, 0) + prob
        
        # Find the most probable transcription
        best_path = max(merged_paths.items(), key=lambda x: x[1])[0]
        
        # Format output as required
        merged_path_scores = {path: np.array([prob]) for path, prob in merged_paths.items()}
        
        return best_path, merged_path_scores