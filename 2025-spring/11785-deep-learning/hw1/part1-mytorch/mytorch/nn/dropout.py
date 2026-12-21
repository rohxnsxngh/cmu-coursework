# Do not import any additional 3rd party external libraries as they will not
# be available to AutoLab and are not needed (or allowed)

import numpy as np

class Dropout(object):
    def __init__(self, p=0.5):
        self.p = p

    def __call__(self, x):
        return self.forward(x)

    def forward(self, x, train=True):
        if train:
            # Generate mask using binomial distribution (1-p probability of keeping neuron)
            self.mask = np.random.binomial(1, 1-self.p, size=x.shape)
            # Scale up values to maintain same expected sum
            return x * self.mask / (1-self.p)
        else:
            # During inference, return input as is
            return x

    def backward(self, delta):
        # Apply mask without additional scaling
        return delta * self.mask