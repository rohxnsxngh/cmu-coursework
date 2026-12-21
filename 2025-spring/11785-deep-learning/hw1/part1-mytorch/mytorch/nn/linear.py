import numpy as np


class Linear:
    def __init__(self, in_features, out_features, debug=False):
        """
        Initialize the weights and biases with zeros (Hint: check np.zeros method)
        Read the writeup (Hint: Linear Layer Section Table) to identify the right shapes for `W` and `b`.
        """
        self.debug = debug
        self.W = np.zeros((in_features, out_features))  # matrix of zeroes that correlated to the in and out features
        self.b = np.zeros((1, out_features))  # matrix column of zeroes that correlates to the out features

    def forward(self, A):
        """
        :param A: Input to the linear layer with shape (N, C0)
        :return: Output of linear layer with shape (N, C1)

        Read the writeup (Hint: Linear Layer Section) for implementation details for `Z`
        """
        self.A = A
        self.N = A.shape[0]  # store the batch size parameter of the input A

        # Think how can `self.ones` help in the calculations and uncomment below code snippet.
        self.ones = np.ones((self.N, 1))

        # Z func from pdf
        Z = np.dot(A, self.W.T) + np.dot(self.ones, self.b.T)
        return Z  # What should be the return value?

    def backward(self, dLdZ):
        """
        :param dLdZ: Gradient of loss wrt output Z (N, C1)
        :return: Gradient of loss wrt input A (N, C0)

        Read the writeup (Hint: Linear Layer Section) for implementation details below variables.
        """
        # Gradient wrt input A: dLdA = dLdZ * W^T
        dLdA = np.dot(dLdZ, self.W)
        # Gradient wrt weights W: dLdW = A^T * dLdZ
        self.dLdW = np.dot(dLdZ.T, self.A)
        # Gradient wrt bias b: dLdb = sum of dLdZ along batch dimension
        self.dLdb = np.dot(dLdZ.T, self.ones)

        if self.debug:
            self.dLdA = dLdA

        return dLdA  # What should be the return value?
