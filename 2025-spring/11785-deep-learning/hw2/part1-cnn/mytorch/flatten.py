import numpy as np

class Flatten():
    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, in_width)
        Return:
            Z (np.array): (batch_size, in_channels * in_width)
        """
        self.A_shape = A.shape  # Store for backward pass
        batch_size = A.shape[0]
        
        # Flatten all dimensions after the batch dimension
        Z = A.reshape(batch_size, -1)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch size, in channels * in width)
        Return:
            dLdA (np.array): (batch size, in channels, in width)
        """
        # Reshape gradient back to the input shape
        dLdA = dLdZ.reshape(self.A_shape)
        
        return dLdA