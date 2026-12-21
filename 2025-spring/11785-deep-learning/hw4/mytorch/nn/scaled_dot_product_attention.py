import numpy as np
from .activation import Softmax

class ScaledDotProductAttention:
    """
    Scaled Dot Product Attention
    """ 
    def __init__(self):
        '''
        Initialize the ScaledDotProductAttention class.
        '''
        # Initialize your softmax layer
        # What dimension should you pass to the softmax constructor?
        self.eps = 1e-4 # DO NOT MODIFY
        self.softmax = Softmax(dim=-1)
        
    
    def forward(self, Q, K, V, mask=None):
        """
        :param Q: Query matrix of shape (N, ..., H, L, E) where L is target sequence length
        :param K: Key matrix of shape (N, ..., H, S, E) where S is source sequence length
        :param V: Value matrix of shape (N, ..., H, S, Ev) where Ev is value dimension
        :param mask: Boolean mask matrix of shape (N, ..., H, L, S) or broadcastable shape where 1/True indicates a position to ignore
        :return: Output matrix of shape (N, ..., H, L, Ev)
        """
        # Store inputs for backward pass
        self.Q = Q
        self.K = K
        self.V = V
        self.mask = mask
        
        # Calculate attention scores: (N, ..., H, L, S)
        # (N, ..., H, L, E) @ (N, ..., H, S, E).transpose(-1, -2) -> (N, ..., H, L, S)
        # Transpose K to swap the last two dimensions for matrix multiplication
        K_transpose = np.transpose(K, (*range(K.ndim-2), K.ndim-1, K.ndim-2))
        
        # Compute dot product
        dot_product = np.matmul(Q, K_transpose)
        
        # Scale by sqrt(E) where E is the embedding dimension
        E = Q.shape[-1]
        scaled_dot_product = dot_product / np.sqrt(E)
        
        # Apply mask before softmax if provided
        # If mask is not None, add -self.eps to the attention scores for positions to ignore
        if mask is not None:
            # Apply the mask (True values in mask are positions to ignore)
            scaled_dot_product = np.where(mask, -self.eps, scaled_dot_product)

        # Compute attention scores: Apply softmax along S dimension (N, ..., H, L, S)
        self.attention_scores = self.softmax.forward(scaled_dot_product)

        # Calculate output: (N, ..., H, L, Ev)
        # (N, ..., H, L, S) @ (N, ..., H, S, Ev) -> (N, ..., H, L, Ev) 
        output = np.matmul(self.attention_scores, V)

        # Return output
        return output
    
    def backward(self, d_output):
        """
        :param d_output: Gradient of loss wrt output of shape (N, ..., H, L, Ev)
        :return: Gradient of loss wrt input Q, K, V
        """
        # Calculate gradients for V: (N, ..., H, S, Ev)
        # Transpose attention_scores to swap L and S dimensions for matrix multiplication
        attention_scores_transpose = np.transpose(self.attention_scores, 
                                                (*range(self.attention_scores.ndim-2), 
                                                  self.attention_scores.ndim-1, 
                                                  self.attention_scores.ndim-2))
        
        # (N, ..., H, S, L) @ (N, ..., H, L, Ev) -> (N, ..., H, S, Ev)
        d_V = np.matmul(attention_scores_transpose, d_output)
        
        # Calculate gradients for attention scores
        # (N, ..., H, L, Ev) @ (N, ..., H, Ev, S) -> (N, ..., H, L, S)
        V_transpose = np.transpose(self.V, (*range(self.V.ndim-2), self.V.ndim-1, self.V.ndim-2))
        d_attention_scores = np.matmul(d_output, V_transpose)
        
        # Backpropagate through softmax
        d_scaled_dot_product = self.softmax.backward(d_attention_scores)
        
        # Scale gradients by sqrt(d_k)
        E = self.Q.shape[-1]
        d_scaled_dot_product = d_scaled_dot_product / np.sqrt(E)
        
        # Calculate gradients for Q and K
        # (N, ..., H, L, S) @ (N, ..., H, S, E) -> (N, ..., H, L, E)
        d_Q = np.matmul(d_scaled_dot_product, self.K)
        
        # Transpose d_scaled_dot_product to swap L and S dimensions
        d_scaled_dot_product_transpose = np.transpose(d_scaled_dot_product, 
                                                      (*range(d_scaled_dot_product.ndim-2), 
                                                        d_scaled_dot_product.ndim-1, 
                                                        d_scaled_dot_product.ndim-2))
        
        # (N, ..., H, S, L) @ (N, ..., H, L, E) -> (N, ..., H, S, E)
        d_K = np.matmul(d_scaled_dot_product_transpose, self.Q)
        
        # Return gradients for Q, K, V
        return d_Q, d_K, d_V

