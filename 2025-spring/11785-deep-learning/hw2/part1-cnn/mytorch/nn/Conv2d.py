import numpy as np
from resampling import *

class Conv2d_stride1():
    def __init__(self, in_channels, out_channels,
                 kernel_size, weight_init_fn=None, bias_init_fn=None):
        # Do not modify this method
        self.in_channels = in_channels
        self.out_channels = out_channels
        self.kernel_size = kernel_size

        if weight_init_fn is None:
            self.W = np.random.normal(
                0, 1.0, (out_channels, in_channels, kernel_size, kernel_size))
        else:
            self.W = weight_init_fn(
                out_channels,
                in_channels,
                kernel_size,
                kernel_size)

        if bias_init_fn is None:
            self.b = np.zeros(out_channels)
        else:
            self.b = bias_init_fn(out_channels)

        self.dLdW = np.zeros(self.W.shape)
        self.dLdb = np.zeros(self.b.shape)

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_height, input_width)
        Return:
            Z (np.array): (batch_size, out_channels, output_height, output_width)
        """
        self.A = A
        batch_size, in_channels, in_height, in_width = A.shape
        
        # Calculate output dimensions
        out_height = in_height - self.kernel_size + 1
        out_width = in_width - self.kernel_size + 1
        
        # Initialize output
        Z = np.zeros((batch_size, self.out_channels, out_height, out_width))
        
        # Perform 2D convolution
        for h in range(out_height):
            for w in range(out_width):
                # Extract the current window
                window = A[:, :, h:h + self.kernel_size, w:w + self.kernel_size]
                # Compute convolution using tensordot
                Z[:, :, h, w] = np.tensordot(window, self.W, axes=([1, 2, 3], [1, 2, 3]))
        
        # Add bias
        Z += self.b.reshape(1, -1, 1, 1)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, out_channels, output_height, output_width)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_height, input_width)
        """
        batch_size, out_channels, out_height, out_width = dLdZ.shape
        
        # Initialize gradients
        dLdA = np.zeros_like(self.A)
        self.dLdW.fill(0.0)
        self.dLdb.fill(0.0)
        
        # Compute dLdb
        self.dLdb = np.sum(dLdZ, axis=(0, 2, 3))
        
        # Compute dLdW
        for h in range(out_height):
            for w in range(out_width):
                window = self.A[:, :, h:h + self.kernel_size, w:w + self.kernel_size]
                dLdZ_hw = dLdZ[:, :, h, w]
                for b in range(batch_size):
                    self.dLdW += np.einsum('i,jkl->ijkl',
                                         dLdZ_hw[b],
                                         window[b])
        
        # Compute dLdA
        padded_dLdZ = np.pad(dLdZ, 
                            ((0, 0), (0, 0), 
                             (self.kernel_size - 1, self.kernel_size - 1),
                             (self.kernel_size - 1, self.kernel_size - 1)))
        flipped_W = np.flip(np.flip(self.W, axis=2), axis=3)
        
        for b in range(batch_size):
            for h in range(self.A.shape[2]):
                for w in range(self.A.shape[3]):
                    window = padded_dLdZ[b, :, h:h + self.kernel_size, w:w + self.kernel_size]
                    dLdA[b, :, h, w] = np.tensordot(flipped_W, window, 
                                                   axes=([0, 2, 3], [0, 1, 2]))
        
        return dLdA


class Conv2d():
    def __init__(self, in_channels, out_channels, kernel_size, stride, padding=0,
                weight_init_fn=None, bias_init_fn=None):
        # Do not modify the variable names
        self.stride = stride
        self.pad = padding
        
        # Initialize Conv2d() and Downsample2d() instance
        self.conv2d_stride1 = Conv2d_stride1(in_channels, out_channels, kernel_size,
                                           weight_init_fn, bias_init_fn)
        self.downsample2d = Downsample2d(stride)

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_height, input_width)
        Return:
            Z (np.array): (batch_size, out_channels, output_height, output_width)
        """
        # Pad the input appropriately using np.pad() function
        if self.pad > 0:
            A = np.pad(A, ((0, 0), (0, 0), 
                          (self.pad, self.pad), 
                          (self.pad, self.pad)), mode='constant')
        
        # Call Conv2d_stride1
        conv_out = self.conv2d_stride1.forward(A)
        
        # Downsample
        Z = self.downsample2d.forward(conv_out)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, out_channels, output_height, output_width)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_height, input_width)
        """
        # Call downsample2d backward
        upsampled_grad = self.downsample2d.backward(dLdZ)
        
        # Call Conv2d_stride1 backward
        dLdA = self.conv2d_stride1.backward(upsampled_grad)
        
        # Unpad the gradient if padding was used
        if self.pad > 0:
            dLdA = dLdA[:, :, self.pad:-self.pad, self.pad:-self.pad]
            
        return dLdA