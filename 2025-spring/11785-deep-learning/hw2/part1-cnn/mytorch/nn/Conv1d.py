# Do not import any additional 3rd party external libraries as they will not
# be available to AutoLab and are not needed (or allowed)

import numpy as np
from resampling import *

class Conv1d_stride1():
    def __init__(self, in_channels, out_channels, kernel_size,
                 weight_init_fn=None, bias_init_fn=None):
        # Do not modify this method
        self.in_channels = in_channels
        self.out_channels = out_channels
        self.kernel_size = kernel_size

        if weight_init_fn is None:
            self.W = np.random.normal(0, 1.0, (out_channels, in_channels, kernel_size))
        else:
            self.W = weight_init_fn(out_channels, in_channels, kernel_size)

        if bias_init_fn is None:
            self.b = np.zeros(out_channels)
        else:
            self.b = bias_init_fn(out_channels)

        self.dLdW = np.zeros(self.W.shape)
        self.dLdb = np.zeros(self.b.shape)

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_size)
        Return:
            Z (np.array): (batch_size, out_channels, output_size)
        """
        self.A = A
        batch_size, in_channels, input_size = A.shape
        output_size = input_size - self.kernel_size + 1
        
        # Initialize output
        Z = np.zeros((batch_size, self.out_channels, output_size))
        
        # Perform convolution
        for i in range(output_size):
            window = A[:, :, i:i + self.kernel_size]
            Z[:, :, i] = np.tensordot(window, self.W, axes=([1, 2], [1, 2]))
        
        # Add bias
        Z += self.b.reshape(1, -1, 1)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, out_channels, output_size)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_size)
        """
        batch_size, out_channels, output_size = dLdZ.shape
        
        # Initialize gradients
        dLdA = np.zeros_like(self.A)
        self.dLdW.fill(0.0)
        self.dLdb.fill(0.0)
        
        # Compute dLdb
        self.dLdb = np.sum(dLdZ, axis=(0, 2))
        
        # Compute dLdW
        for i in range(output_size):
            window = self.A[:, :, i:i + self.kernel_size]
            dLdZ_i = dLdZ[:, :, i]
            for b in range(batch_size):
                self.dLdW += np.einsum('i,jk->ijk', 
                                     dLdZ_i[b], 
                                     window[b])
        
        # Compute dLdA
        padded_dLdZ = np.pad(dLdZ, 
                            ((0, 0), (0, 0), (self.kernel_size - 1, self.kernel_size - 1)))
        flipped_W = np.flip(self.W, axis=2)
        
        for b in range(batch_size):
            for i in range(self.A.shape[2]):
                window = padded_dLdZ[b, :, i:i + self.kernel_size]
                dLdA[b, :, i] = np.tensordot(flipped_W, window, axes=([0, 2], [0, 1]))
        
        return dLdA


class Conv1d():
    def __init__(self, in_channels, out_channels, kernel_size, stride,
                padding=0, weight_init_fn=None, bias_init_fn=None):
        """
        Argument:
            in_channels (int): number of input channels
            out_channels (int): number of output channels
            kernel_size (int): kernel size
            stride (int): stride
            padding (int): amount of zero padding on each side
        """
        self.stride = stride
        self.padding = padding
        
        # Initialize Conv1d_stride1 and Downsample1d instances
        self.conv1d_stride1 = Conv1d_stride1(in_channels, out_channels, kernel_size,
                                           weight_init_fn, bias_init_fn)
        self.downsample1d = Downsample1d(stride)

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_size)
        Return:
            Z (np.array): (batch_size, out_channels, output_size)
        """
        # Pad the input if needed
        if self.padding > 0:
            A = np.pad(A, ((0, 0), (0, 0), (self.padding, self.padding)), mode='constant')
            
        # First apply Conv1d_stride1
        conv_out = self.conv1d_stride1.forward(A)
        
        # Then downsample
        Z = self.downsample1d.forward(conv_out)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, out_channels, output_size)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_size)
        """
        # First upsample the gradient
        upsampled_grad = self.downsample1d.backward(dLdZ)
        
        # Then compute gradient through Conv1d_stride1
        dLdA = self.conv1d_stride1.backward(upsampled_grad)
        
        # Remove padding gradient if padding was used
        if self.padding > 0:
            dLdA = dLdA[:, :, self.padding:-self.padding]
            
        return dLdA