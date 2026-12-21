# DO NOT import any additional 3rd party external libraries as they will not
# be available to AutoLab and are not needed (or allowed)​
import numpy as np
from flatten import *
from Conv1d import *
from linear import *
from activation import *
from loss import *

class CNN(object):
    def __init__(self, input_width, num_input_channels, num_channels, kernel_sizes, strides,
                 num_linear_neurons, activations, conv_weight_init_fn, bias_init_fn,
                 linear_weight_init_fn, criterion, lr):
        # Don't change this -->
        self.train_mode = True
        self.nlayers = len(num_channels)
        self.activations = activations
        self.criterion = criterion
        self.lr = lr
        # <---------------------

        # Initialize convolutional layers
        self.convolutional_layers = []
        prev_channels = num_input_channels
        
        # Create each convolutional layer
        for i in range(self.nlayers):
            conv_layer = Conv1d(
                in_channels=prev_channels,
                out_channels=num_channels[i],
                kernel_size=kernel_sizes[i],
                stride=strides[i],
                weight_init_fn=conv_weight_init_fn,
                bias_init_fn=bias_init_fn
            )
            self.convolutional_layers.append(conv_layer)
            prev_channels = num_channels[i]

        # Initialize flatten layer
        self.flatten = Flatten()

        # Calculate input size for linear layer
        test_input = np.zeros((1, num_input_channels, input_width))
        test_output = test_input
        for i in range(self.nlayers):
            test_output = self.convolutional_layers[i].forward(test_output)
        test_output = self.flatten.forward(test_output)
        linear_input_size = test_output.shape[1]

        # Initialize linear layer
        self.linear_layer = Linear(linear_input_size, num_linear_neurons)
        self.linear_layer.W = linear_weight_init_fn(num_linear_neurons, linear_input_size)
        self.linear_layer.b = bias_init_fn(num_linear_neurons)

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, num_input_channels, input_width)
        Return:
            Z (np.array): (batch_size, num_linear_neurons)
        """
        Z = A
        
        # Forward through convolutional layers
        for i in range(self.nlayers):
            Z = self.convolutional_layers[i].forward(Z)
            Z = self.activations[i].forward(Z)
        
        # Flatten the output
        Z = self.flatten.forward(Z)
        
        # Forward through linear layer
        Z = self.linear_layer.forward(Z)
        
        # Save output for backward pass
        self.Z = Z
        
        return self.Z

    def backward(self, labels):
        """
        Argument:
            labels (np.array): (batch_size, num_linear_neurons)
        Return:
            grad (np.array): (batch size, num_input_channels, input_width)
        """
        m, _ = labels.shape
        self.loss = self.criterion.forward(self.Z, labels).sum()
        grad = self.criterion.backward()
        
        # Backward through linear layer
        grad = self.linear_layer.backward(grad)
        
        # Backward through flatten layer
        grad = self.flatten.backward(grad)
        
        # Backward through convolutional layers
        for i in range(self.nlayers - 1, -1, -1):
            grad = self.activations[i].backward(grad)
            grad = self.convolutional_layers[i].backward(grad)
        
        return grad

    def zero_grads(self):
        # Do not modify this method
        for i in range(self.nlayers):
            self.convolutional_layers[i].conv1d_stride1.dLdW.fill(0.0)
            self.convolutional_layers[i].conv1d_stride1.dLdb.fill(0.0)
        self.linear_layer.dLdW.fill(0.0)
        self.linear_layer.dLdb.fill(0.0)

    def step(self):
        # Do not modify this method
        for i in range(self.nlayers):
            self.convolutional_layers[i].conv1d_stride1.W = (self.convolutional_layers[i].conv1d_stride1.W -
                                                             self.lr * self.convolutional_layers[i].conv1d_stride1.dLdW)
            self.convolutional_layers[i].conv1d_stride1.b = (self.convolutional_layers[i].conv1d_stride1.b -
                                                             self.lr * self.convolutional_layers[i].conv1d_stride1.dLdb)
        self.linear_layer.W = (self.linear_layer.W - self.lr * self.linear_layer.dLdW)
        self.linear_layer.b = (self.linear_layer.b - self.lr * self.linear_layer.dLdb)

    def train(self):
        # Do not modify this method
        self.train_mode = True

    def eval(self):
        # Do not modify this method
        self.train_mode = False