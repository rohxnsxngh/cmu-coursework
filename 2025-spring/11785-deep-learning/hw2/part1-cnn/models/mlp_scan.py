# DO NOT import any additional 3rd party external libraries as they will not
# be available to AutoLab and are not needed (or allowed)

from flatten import *
from Conv1d import *
from linear import *
from activation import *
from loss import *
import numpy as np

class CNN_SimpleScanningMLP():
    def __init__(self):
        # For input size (batch_size, 24, 128)
        self.conv1 = Conv1d(in_channels=24, out_channels=8, kernel_size=8, stride=4)  # Output: (batch_size, 8, 31)
        self.conv2 = Conv1d(in_channels=8, out_channels=16, kernel_size=1, stride=1)  # Output: (batch_size, 16, 31)
        self.conv3 = Conv1d(in_channels=16, out_channels=4, kernel_size=1, stride=1)  # Output: (batch_size, 4, 31)
        
        self.flatten = Flatten()
        self.layers = [
            self.conv1,
            ReLU(),
            self.conv2,
            ReLU(),
            self.conv3,
            self.flatten
        ]

    def init_weights(self, weights):
        w1, w2, w3 = weights
        
        # Process weights for conv1
        w1_t = w1.T
        w1_reshaped = w1_t.reshape(8, 8, 24)
        self.conv1.conv1d_stride1.W = np.transpose(w1_reshaped, (0, 2, 1))
        
        # Process weights for conv2
        w2_t = w2.T
        w2_reshaped = w2_t.reshape(16, 1, 8)
        self.conv2.conv1d_stride1.W = np.transpose(w2_reshaped, (0, 2, 1))
        
        # Process weights for conv3
        w3_t = w3.T
        w3_reshaped = w3_t.reshape(4, 1, 16)
        self.conv3.conv1d_stride1.W = np.transpose(w3_reshaped, (0, 2, 1))

    def forward(self, A):
        Z = A
        for layer in self.layers:
            Z = layer.forward(Z)
        return Z

    def backward(self, dLdZ):
        dLdA = dLdZ
        for layer in self.layers[::-1]:
            dLdA = layer.backward(dLdA)
        return dLdA


class CNN_DistributedScanningMLP():
    def __init__(self):
        # Your code goes here -->
        # self.conv1 = ???
        # self.conv2 = ???
        # self.conv3 = ???
        # ...
        # <---------------------
        self.conv1 = Conv1d(in_channels=24, out_channels=2, kernel_size=2, stride=2)
        self.conv2 = Conv1d(in_channels=2, out_channels=8, kernel_size=2, stride=2)
        self.conv3 = Conv1d(in_channels=8, out_channels=4, kernel_size=2, stride=1)
        self.layers = [
            self.conv1, ReLU(),
            self.conv2, ReLU(),
            self.conv3, Flatten()
        ]

    def __call__(self, A):
        # Do not modify this method
        return self.forward(A)

    def init_weights(self, weights):
        """
        Args:
        w1 (np.array): (kernel_size * in_channels, out_channels)
        w2 (np.array): (kernel_size * in_channels, out_channels)
        w3 (np.array): (kernel_size * in_channels, out_channels)
        """
        w1, w2, w3 = weights[0], weights[1], weights[2]
        # Load the weights for your CNN from the MLP Weights given
        # w1, w2, w3 contain the weights for the three layers of the MLP
        # Load them appropriately into the CNN
        W1 = w1[:, :2].T
        W1 = W1.reshape((2, 8, 24))
        W1 = W1[:, :2, :]
        W1 = W1.transpose((0, 2, 1))
        self.conv1.conv1d_stride1.W = W1

        W2 = w2[:, :8].T
        W2 = W2.reshape((8, 4, 2))
        W2 = W2[:, :2, :]
        W2 = W2.transpose((0, 2, 1))
        self.conv2.conv1d_stride1.W = W2

        W3 = w3.T
        W3 = W3.reshape((4, 2, 8))
        W3 = W3.transpose((0, 2, 1))
        self.conv3.conv1d_stride1.W = W3

    def forward(self, A):
        """
        Do not modify this method

        Argument:
        A (np.array): (batch size, in channel, in width)
        Return:
        Z (np.array): (batch size, out channel , out width)
        """
        Z = A
        for layer in self.layers:
            Z = layer.forward(Z)
        return Z

    def backward(self, dLdZ):
        """
        Do not modify this method

        Argument:
        dLdZ (np.array): (batch size, out channel, out width)
        Return:
        dLdA (np.array): (batch size, in channel, in width)
        """
        dLdA = dLdZ
        for layer in self.layers[::-1]:
            dLdA = layer.backward(dLdA)
        return dLdA