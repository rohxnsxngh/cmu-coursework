import numpy as np
from mytorch.functional_hw1 import (
    matmul_backward,
    add_backward,
    sub_backward,
    mul_backward,
    div_backward,
    SoftmaxCrossEntropy_backward,
    sum_backward,
)


class LossFN(object):
    """
    Interface for loss functions.

    The class serves as an abstract base class for different loss functions.
    The forward() method should be completed by the derived classes.

    This class is similar to the wrapper functions for the activations that you wrote in functional.py with a couple of key differences:
        1. Notice that instead of passing the autograd object to the forward method, we are instead saving it as a class attribute whenever an LossFN() object is defined. This is so that we can directly call the backward() operation on the loss as follows:
                - loss_fn = LossFN(autograd_object)
                - loss_val = loss_fn(y, y_hat)
                - loss_fn.backward()

        2. Notice that the class has an attribute called self.loss_val. You must save the calculated loss value in this variable.
        This is so that we do not explicitly pass the divergence to the autograd engine's backward method. Rather, calling backward() on the LossFN object will take care of that for you.

    WARNING: DO NOT MODIFY THIS CLASS!
    """

    def __init__(self, autograd_engine):
        self.autograd_engine = autograd_engine
        self.loss_val = None

    def __call__(self, y, y_hat):
        return self.forward(y, y_hat)

    def forward(self, y, y_hat):
        """
        Args:
            - y (np.ndarray) : the ground truth,
            - y_hat (np.ndarray) : the output computed by the network,

        Returns:
            - self.loss_val : the calculated loss value
        """
        raise NotImplementedError

    def backward(self):
        # Call autograd backward here.
        self.autograd_engine.backward(self.loss_val)


class MSELoss(LossFN):
    def __init__(self, autograd_engine):
        super(MSELoss, self).__init__(autograd_engine)

    def forward(self, y, y_hat):
        """
        Compute Mean Squared Error Loss: (1/N) * Σ(y - y_hat)^2
        Breaking down into primitive operations:
        1. diff = y - y_hat
        2. squared = diff * diff
        3. sum = Σ(squared)
        4. mean = sum / N
        
        Args:
            y (np.ndarray): ground truth values
            y_hat (np.ndarray): predicted values
        
        Returns:
            float: computed MSE loss
        """
        diff = y - y_hat
        self.autograd_engine.add_operation(
            inputs=[y, y_hat],
            output=diff,
            gradients_to_update=[None, None],
            backward_operation=sub_backward
        )

        squared = diff * diff
        self.autograd_engine.add_operation(
            inputs=[diff, diff],
            output=squared,
            gradients_to_update=[None, None],
            backward_operation=mul_backward
        )

        total = np.sum(squared)
        self.autograd_engine.add_operation(
            inputs=[squared],
            output=total,
            gradients_to_update=[None],
            backward_operation=sum_backward
        )

        N = np.prod(y.shape)  # total number of elements
        self.loss_val = total / N
        self.autograd_engine.add_operation(
            inputs=[total],
            output=self.loss_val,
            gradients_to_update=[None],
            backward_operation=lambda grad, x: grad / N
        )

        return self.loss_val


# Hint: To simplify things you can just make a backward for this loss and not try to do it for every operation.
class SoftmaxCrossEntropy(LossFN):
    """
    :param A: Output of the model of shape (N, C)
    :param Y: Ground-truth values of shape (N, C)
    """

    def __init__(self, autograd_engine):
        super(SoftmaxCrossEntropy, self).__init__(autograd_engine)

    def forward(self, y, y_hat):
        # Check input dimensions
        if y.ndim != 2 or y_hat.ndim != 2:
            raise ValueError("Both inputs must be 2-dimensional")
        if y.shape != y_hat.shape:
            raise ValueError("Input shapes must match")

        # Compute stable softmax
        # Subtract max for numerical stability
        y_hat_shifted = y_hat - np.max(y_hat, axis=1, keepdims=True)
        exp_y_hat = np.exp(y_hat_shifted)
        softmax = exp_y_hat / (np.sum(exp_y_hat, axis=1, keepdims=True) + 1e-15)

        # Compute cross entropy loss
        # Add small epsilon to avoid log(0)
        log_softmax = np.log(softmax + 1e-15)
        per_sample_loss = -np.sum(y * log_softmax, axis=1)
        
        # Take mean while preserving batch dimension
        self.loss_val = np.mean(per_sample_loss, keepdims=True).astype(y_hat.dtype)
        
        # Record the operation
        self.autograd_engine.add_operation(
            inputs=[y_hat, y],
            output=self.loss_val,
            gradients_to_update=[None, None],
            backward_operation=SoftmaxCrossEntropy_backward
        )
        
        return self.loss_val
