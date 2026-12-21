import numpy as np
from resampling import *

class MaxPool2d_stride1():
    def __init__(self, kernel):
        self.kernel = kernel

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_height, input_width)
        Return:
            Z (np.array): (batch_size, in_channels, output_height, output_width)
        """
        self.A = A
        batch_size, channels, in_height, in_width = A.shape
        out_height = in_height - self.kernel + 1
        out_width = in_width - self.kernel + 1
        
        # Initialize output
        Z = np.zeros((batch_size, channels, out_height, out_width))
        
        # Store indices for backward pass
        self.max_indices = np.zeros(Z.shape + (2,))  # Store (h, w) indices
        
        # Perform max pooling
        for h in range(out_height):
            for w in range(out_width):
                window = A[:, :, h:h + self.kernel, w:w + self.kernel]
                Z[:, :, h, w] = np.max(window.reshape(batch_size, channels, -1), axis=2)
                
                # Store indices of max elements
                for b in range(batch_size):
                    for c in range(channels):
                        idx = np.unravel_index(
                            np.argmax(window[b, c]),
                            (self.kernel, self.kernel)
                        )
                        self.max_indices[b, c, h, w] = [idx[0], idx[1]]
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, in_channels, output_height, output_width)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_height, input_width)
        """
        batch_size, channels, out_height, out_width = dLdZ.shape
        dLdA = np.zeros_like(self.A)
        
        # Distribute gradients to max elements only
        for h in range(out_height):
            for w in range(out_width):
                for b in range(batch_size):
                    for c in range(channels):
                        h_idx, w_idx = self.max_indices[b, c, h, w].astype(int)
                        dLdA[b, c, h + h_idx, w + w_idx] += dLdZ[b, c, h, w]
        
        return dLdA


class MeanPool2d_stride1():
    def __init__(self, kernel):
        self.kernel = kernel

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_height, input_width)
        Return:
            Z (np.array): (batch_size, in_channels, output_height, output_width)
        """
        self.A = A
        batch_size, channels, in_height, in_width = A.shape
        out_height = in_height - self.kernel + 1
        out_width = in_width - self.kernel + 1
        
        # Initialize output
        Z = np.zeros((batch_size, channels, out_height, out_width))
        
        # Perform mean pooling
        for h in range(out_height):
            for w in range(out_width):
                window = A[:, :, h:h + self.kernel, w:w + self.kernel]
                Z[:, :, h, w] = np.mean(window.reshape(batch_size, channels, -1), axis=2)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, in_channels, output_height, output_width)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_height, input_width)
        """
        batch_size, channels, out_height, out_width = dLdZ.shape
        dLdA = np.zeros_like(self.A)
        
        # Distribute gradients evenly to all elements in window
        scale_factor = 1.0 / (self.kernel * self.kernel)
        for h in range(out_height):
            for w in range(out_width):
                dLdA[:, :, h:h + self.kernel, w:w + self.kernel] += \
                    dLdZ[:, :, h:h + 1, w:w + 1] * scale_factor
        
        return dLdA


class MaxPool2d():
    def __init__(self, kernel, stride):
        self.kernel = kernel
        self.stride = stride
        
        # Create instances of MaxPool2d_stride1 and Downsample2d
        self.maxpool2d_stride1 = MaxPool2d_stride1(kernel)
        self.downsample2d = Downsample2d(stride)

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_height, input_width)
        Return:
            Z (np.array): (batch_size, in_channels, output_height, output_width)
        """
        # First apply max pooling with stride 1
        pooled = self.maxpool2d_stride1.forward(A)
        
        # Then downsample
        Z = self.downsample2d.forward(pooled)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, in_channels, output_height, output_width)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_height, input_width)
        """
        # First upsample the gradient
        upsampled_grad = self.downsample2d.backward(dLdZ)
        
        # Then backpropagate through max pooling
        dLdA = self.maxpool2d_stride1.backward(upsampled_grad)
        
        return dLdA


class MeanPool2d():
    def __init__(self, kernel, stride):
        self.kernel = kernel
        self.stride = stride
        
        # Create instances of MeanPool2d_stride1 and Downsample2d
        self.meanpool2d_stride1 = MeanPool2d_stride1(kernel)
        self.downsample2d = Downsample2d(stride)

    def forward(self, A):
        """
        Argument:
            A (np.array): (batch_size, in_channels, input_height, input_width)
        Return:
            Z (np.array): (batch_size, in_channels, output_height, output_width)
        """
        # First apply mean pooling with stride 1
        pooled = self.meanpool2d_stride1.forward(A)
        
        # Then downsample
        Z = self.downsample2d.forward(pooled)
        
        return Z

    def backward(self, dLdZ):
        """
        Argument:
            dLdZ (np.array): (batch_size, in_channels, output_height, output_width)
        Return:
            dLdA (np.array): (batch_size, in_channels, input_height, input_width)
        """
        # First upsample the gradient
        upsampled_grad = self.downsample2d.backward(dLdZ)
        
        # Then backpropagate through mean pooling
        dLdA = self.meanpool2d_stride1.backward(upsampled_grad)
        
        return dLdA