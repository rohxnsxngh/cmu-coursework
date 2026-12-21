import numpy as np


class Softmax:
    """
    A generic Softmax activation function that can be used for any dimension.
    """
    def __init__(self, dim=-1):
        """
        :param dim: Dimension along which to compute softmax (default: -1, last dimension)
        DO NOT MODIFY
        """
        self.dim = dim

    def forward(self, Z):
        """
        :param Z: Data Z (*) to apply activation function to input Z.
        :return: Output returns the computed output A (*).
        """
        if self.dim > len(Z.shape) or self.dim < -len(Z.shape):
            raise ValueError("Dimension to apply softmax to is greater than the number of dimensions in Z")
        
        # Store input for backward pass
        self.Z = Z
        
        # Compute the softmax in a numerically stable way
        # Shift values to prevent overflow
        shifted_Z = Z - np.max(Z, axis=self.dim, keepdims=True)
        
        # Compute exponentials
        exp_values = np.exp(shifted_Z)
        
        # Compute softmax values along the specified dimension
        self.A = exp_values / np.sum(exp_values, axis=self.dim, keepdims=True)
        
        return self.A

    def backward(self, dLdA):
        """
        :param dLdA: Gradient of loss wrt output
        :return: Gradient of loss with respect to activation input
        """
        # Get the shape of the input
        shape = self.A.shape
        # Find the dimension along which softmax was applied
        C = shape[self.dim]
        
        # Move the dimension we want to operate on to the last axis
        # This makes matrix operations more straightforward
        perm = list(range(len(shape)))
        perm.pop(self.dim)
        perm.append(self.dim)
        
        A_perm = np.moveaxis(self.A, self.dim, -1)
        dLdA_perm = np.moveaxis(dLdA, self.dim, -1)
        
        # Reshape to 2D for easier computation
        orig_shape = A_perm.shape
        batch_size = np.prod(orig_shape[:-1])
        
        A_flat = A_perm.reshape(-1, C)
        dLdA_flat = dLdA_perm.reshape(-1, C)
        
        # Compute the Jacobian and the gradient
        dLdZ_flat = np.zeros_like(dLdA_flat)
        
        for i in range(batch_size):
            # Calculate Jacobian for this sample
            # diag(a) - a * a^T
            a = A_flat[i:i+1].T  # Column vector
            jacob = np.diag(a.flatten()) - np.dot(a, a.T)
            
            # Compute gradient through the Jacobian
            dLdZ_flat[i] = np.dot(dLdA_flat[i], jacob)
        
        # Reshape back to original dimensions
        dLdZ_perm = dLdZ_flat.reshape(orig_shape)
        
        # Move the dimension back to its original position
        dLdZ = np.moveaxis(dLdZ_perm, -1, self.dim)
        
        return dLdZ
 

    