import numpy as np
from mytorch.functional_hw1 import matmul_backward, add_backward


class Linear():
    def __init__(self, in_features, out_features, autograd_engine):
        """
        Do not modify
        """
        self.W = np.random.uniform(
            -np.sqrt(1 / in_features),
            np.sqrt(1 / in_features),
            size=(out_features, in_features)
        )  # flip this to out x in to mimic pytorch
        self.b = np.random.uniform(
            -np.sqrt(1 / in_features),
            np.sqrt(1 / in_features),
            size=(out_features, 1)
        )  # just change this to 1-d after implementing broadcasting
        self.dW = np.zeros(self.W.shape)
        self.db = np.zeros(self.b.shape)
        self.momentum_W = np.zeros(self.W.shape)
        self.momentum_b = np.zeros(self.b.shape)
        self.autograd_engine = autograd_engine

    def __call__(self, x):
        return self.forward(x)

    def forward(self, x):
        """
            Computes the affine transformation forward pass of the Linear Layer

            Args:
                - x (np.ndarray): the input array,

            Returns:
                - (np.ndarray): the output of this forward computation.
        """
        # TODO: Use the primitive operations to calculate the affine transformation of the linear layer.
        # TODO: Remember to use add_operation to record these operations in the autograd engine after each operation.
        # TODO: Remember to return the computed value.
        # Note: Remember you need to pass the same op and dims you are using for the calculation to backward op using add_operation().
        # Note: How can you prevent constant value update in gradient calculation? Read more about the 'None' parameter.
        # Matrix multiplication x @ W^T
        # For input x we use None as we don't update its gradient directly
        # For W we use self.dW.T as we need to track its gradient
        W_T = self.W.T
        h = np.matmul(x, W_T)
        self.autograd_engine.add_operation(
            inputs=[x, W_T],
            output=h,
            gradients_to_update=[None, self.dW.T],
            backward_operation=matmul_backward
        )
        
        # Add bias
        # We need to reshape bias for broadcasting
        # For bias we use self.db as we need to track its gradient
        b_broadcasted = np.broadcast_to(self.b.T, h.shape)
        y = h + b_broadcasted
        self.autograd_engine.add_operation(
            inputs=[h, b_broadcasted],
            output=y,
            gradients_to_update=[None, self.db.T],
            backward_operation=add_backward
        )
        
        return y
