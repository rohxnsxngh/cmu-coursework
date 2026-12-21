# Do not import any additional 3rd party external libraries as they will not
# be available to AutoLab and are not needed (or allowed)

import numpy as np

class Adam():
    def __init__(self, model, lr, beta1=0.9, beta2=0.999, eps=1e-8):
        self.l = model.layers[::2] # every second layer is activation function
        self.beta1 = beta1
        self.beta2 = beta2
        self.eps = eps
        self.lr = lr
        self.t = 0

        self.m_W = [np.zeros(l.W.shape, dtype="f") for l in self.l]
        self.v_W = [np.zeros(l.W.shape, dtype="f") for l in self.l]

        self.m_b = [np.zeros(l.b.shape, dtype="f") for l in self.l]
        self.v_b = [np.zeros(l.b.shape, dtype="f") for l in self.l]

    def step(self):
            self.t += 1
            for layer_id, layer in enumerate(self.l):
                # Calculate updates for weights
                grad_W = layer.dLdW
                self.m_W[layer_id] = self.beta1 * self.m_W[layer_id] + (1 - self.beta1) * grad_W
                self.v_W[layer_id] = self.beta2 * self.v_W[layer_id] + (1 - self.beta2) * np.square(grad_W)
                # Bias correction for weights
                m_hat_W = self.m_W[layer_id] / (1 - self.beta1**self.t)
                v_hat_W = self.v_W[layer_id] / (1 - self.beta2**self.t)
                # Update weights (using original shape)
                layer.W = layer.W - self.lr * m_hat_W / (np.sqrt(v_hat_W) + self.eps)
                # Calculate updates for bias
                grad_b = layer.dLdb
                self.m_b[layer_id] = self.beta1 * self.m_b[layer_id] + (1 - self.beta1) * grad_b
                self.v_b[layer_id] = self.beta2 * self.v_b[layer_id] + (1 - self.beta2) * np.square(grad_b)
                # Bias correction for biases
                m_hat_b = self.m_b[layer_id] / (1 - self.beta1**self.t)
                v_hat_b = self.v_b[layer_id] / (1 - self.beta2**self.t)
                # Update biases
                layer.b = layer.b - self.lr * m_hat_b / (np.sqrt(v_hat_b) + self.eps)
