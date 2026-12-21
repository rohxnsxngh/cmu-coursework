import numpy as np

class Linear:
    def __init__(self, in_features, out_features):
        """
        Initialize the weights and biases with zeros
        W shape: (out_features, in_features)
        b shape: (out_features,)  # Changed from (out_features, 1) to match PyTorch
        """
        # DO NOT MODIFY
        self.W = np.zeros((out_features, in_features))
        self.b = np.zeros(out_features)


    def init_weights(self, W, b):
        """
        Initialize the weights and biases with the given values.
        """
        # DO NOT MODIFY
        self.W = W
        self.b = b

    def forward(self, A):
        """
        :param A: Input to the linear layer with shape (*, in_features)
        :return: Output Z with shape (*, out_features)
        
        Handles arbitrary batch dimensions like PyTorch
        """
        # Store input for backward pass
        self.A = A
        
        # Store original shape of input
        self.input_shape = A.shape
        
        # Flatten the input to 2D: (batch_size, in_features)
        batch_size = np.prod(A.shape[:-1])
        A_flat = A.reshape(batch_size, A.shape[-1])
        
        # Perform affine transformation: Z = A*W^T + b
        Z_flat = np.dot(A_flat, self.W.T) + self.b
        
        # Reshape output back to original dimensions
        Z = Z_flat.reshape(*self.input_shape[:-1], self.W.shape[0])
        
        return Z

    def backward(self, dLdZ):
        """
        :param dLdZ: Gradient of loss wrt output Z (*, out_features)
        :return: Gradient of loss wrt input A (*, in_features)
        """
        # Reshape gradient to 2D
        dLdZ_shape = dLdZ.shape
        batch_size = np.prod(dLdZ.shape[:-1])
        dLdZ_flat = dLdZ.reshape(batch_size, dLdZ.shape[-1])
        
        # Reshape stored input to 2D
        A_flat = self.A.reshape(batch_size, self.A.shape[-1])
        
        # Compute gradients
        # dL/dA = dL/dZ * W
        self.dLdA = np.dot(dLdZ_flat, self.W)
        
        # dL/dW = dL/dZ^T * A
        self.dLdW = np.dot(dLdZ_flat.T, A_flat)
        
        # dL/db = sum(dL/dZ) over batch dimension
        self.dLdb = np.sum(dLdZ_flat, axis=0)
        
        # Reshape dL/dA back to match input shape
        dLdA_reshaped = self.dLdA.reshape(*self.input_shape)
        
        # Return gradient of loss wrt input
        return dLdA_reshaped
