import numpy as np

from mytorch.nn.linear import Linear
from mytorch.nn.activation import ReLU


class MLP0:
    def __init__(self, debug=False):
        """
        Initialize a single linear layer of shape (2,3).
        Use ReLU activations for the layer.
        """
        self.debug = debug
        self.layers = [Linear(2, 3), ReLU()]
        
        # Transpose weight to match tests
        self.layers[0].W = self.layers[0].W.T
        self.layers[0].b = self.layers[0].b.flatten()
        
        # Debugging: Print layer initialization details
        if self.debug:
            print("[DEBUG] Initialized Linear layer:")
            print(f"    Weight shape: {self.layers[0].W.shape}")
            print(f"    Bias shape: {self.layers[0].b.shape}")

    def forward(self, A0):
        """
        Create your own mytorch.models.MLP0!
        Pass the input through the linear layer followed by the activation layer to get the model output.
        Read the writeup (Hint: MLP0 Section) for further details on MLP0 forward and backward implementation.
        """ 
        # Forward through linear layer (layer0)
        Z0 = self.layers[0].forward(A0)  # Shape: (N, 3)
        # Forward through ReLU activation (f0)
        A1 = self.layers[1].forward(Z0)  # Shape: (N, 3)

        if self.debug:
            self.Z0 = Z0
            self.A1 = A1

        return A1  # What should be the return value?

    def backward(self, dLdA1):
        """
        Create your own mytorch.models.MLP0!
        Read the writeup (Hint: MLP0 Section) for further details on MLP0 forward and backward implementation.
        Refer to the pseudocode in the writeup to implement backpropagation through the model.
        """
        # Backward through ReLU activation (f0)
        dLdZ0 = self.layers[1].backward(dLdA1)  # Shape: (N, 3)
        # Backward through linear layer (layer0)
        dLdA0 = self.layers[0].backward(dLdZ0)  # Shape: (N, 2)

        if self.debug:
            self.dLdZ0 = dLdZ0
            self.dLdA0 = dLdA0

        return dLdA0  # What should be the return value?


class MLP1:
    def __init__(self, debug=False):
        """
        Initialize 2 linear layers.
        Layer 1 of shape (2,3).
        Layer 2 of shape (3, 2).
        Use ReLU activations for both the layers.
        Implement it on the same lines (in a list) as in the MLP0 class.
        """
        self.debug = debug
        self.layers = [
            Linear(2, 3),  # First linear layer
            ReLU(),        # Activation for first layer
            Linear(3, 2),  # Second linear layer
            ReLU()         # Activation for second layer
        ]
        
        # Transpose weight to match tests
        self.layers[0].W = self.layers[0].W.T
        self.layers[0].b = self.layers[0].b.flatten()
        self.layers[2].W = self.layers[2].W.T
        self.layers[2].b = self.layers[2].b.flatten()
        
        # Debugging: Print layer initialization details
        if self.debug:
            print("[DEBUG] Initialized Linear layers:")
            print(f"    Layer 0 - Weight shape: {self.layers[0].W.shape}, Bias shape: {self.layers[0].b.shape}")
            print(f"    Layer 1 - Weight shape: {self.layers[2].W.shape}, Bias shape: {self.layers[2].b.shape}")

    def forward(self, A0):
        """
        Create your own mytorch.models.MLP1!
        Pass the input through the linear layers and corresponding activation layer alternately to get the model output.
        Read the writeup (Hint: MLP1 Section) for further details on MLP1 forward and backward implementation.
        """
        # Forward through first linear layer and activation
        Z0 = self.layers[0].forward(A0)  # Shape: (N, 3)
        A1 = self.layers[1].forward(Z0)  # Shape: (N, 3)

        Z1 = self.layers[2].forward(A1)  # Shape: (N, 2)
        A2 = self.layers[3].forward(Z1)  # Shape: (N, 2)

        if self.debug:
            self.Z0 = Z0
            self.A1 = A1
            self.Z1 = Z1
            self.A2 = A2

        return A2 # What should be the return value?

    def backward(self, dLdA2):
        """
        Create your own mytorch.models.MLP1!
        Read the writeup (Hint: MLP1 Section) for further details on MLP1 forward and backward implementation.
        Refer to the pseudocode in the writeup to implement backpropagation through the model.
        """
        # Backward through second ReLU activation
        dLdZ1 = self.layers[3].backward(dLdA2)  # Shape: (N, 2)
        # Backward through second linear layer
        dLdA1 = self.layers[2].backward(dLdZ1)  # Shape: (N, 3)

        # Backward through first ReLU activation
        dLdZ0 = self.layers[1].backward(dLdA1)  # Shape: (N, 3)
        # Backward through first linear layer
        dLdA0 = self.layers[0].backward(dLdZ0)  # Shape: (N, 2)

        if self.debug:
            self.dLdZ1 = dLdZ1
            self.dLdA1 = dLdA1
            self.dLdZ0 = dLdZ0
            self.dLdA0 = dLdA0

        return dLdA0 # What should be the return value?


class MLP4:
    def __init__(self, debug=False):
        """
        Initialize 4 hidden layers and an output layer of shape below:
        Layer1 (2, 4),
        Layer2 (4, 8),
        Layer3 (8, 8),
        Layer4 (8, 4),
        Output Layer (4, 2).
        Note: Use ReLU activations for ALL the linear layers.
        Implement it on the same lines (in a list) as in the MLP1 class.

        Hint: Refer the diagrammatic view in the writeup for better understanding!
        """
        # Note: List of Hidden and Activation Layers in the correct order.
        self.debug = debug
        self.layers = [
            Linear(2, 4),  # Layer 1
            ReLU(),        # Activation 1
            Linear(4, 8),  # Layer 2
            ReLU(),        # Activation 2
            Linear(8, 8),  # Layer 3
            ReLU(),        # Activation 3
            Linear(8, 4),  # Layer 4
            ReLU(),        # Activation 4
            Linear(4, 2),  # Output Layer
            ReLU()         # Final Activation
        ]
        
        # Transpose weight to match tests
        self.layers[0].W = self.layers[0].W.T
        self.layers[0].b = self.layers[0].b.flatten()
        self.layers[2].W = self.layers[2].W.T
        self.layers[2].b = self.layers[2].b.flatten()
        self.layers[4].W = self.layers[4].W.T
        self.layers[4].b = self.layers[4].b.flatten()
        self.layers[6].W = self.layers[6].W.T
        self.layers[6].b = self.layers[6].b.flatten()
        self.layers[8].W = self.layers[8].W.T
        self.layers[8].b = self.layers[8].b.flatten()

        if self.debug:
            print("[DEBUG] Initialized Layers:")
            for idx, layer in enumerate(self.layers):
                if isinstance(layer, Linear):
                    print(f"    Layer {idx // 2} - Weight shape: {layer.W.shape}, Bias shape: {layer.b.shape}")

    def forward(self, A):
        """
        Create your own mytorch.models.MLP4!
        Pass the input through the linear layers and corresponding activation layer alternately to get the model output.
        Read the writeup (Hint: MLP4 Section) for further details on MLP4 forward and backward implementation.
        """
        if self.debug:
            self.A = [A]

        # L = len(self.layers)
        for _, layer in enumerate(self.layers):
            A = layer.forward(A)  # Pass through each layer
            if self.debug:
                self.A.append(A)

        return A # What should be the return value?

    def backward(self, dLdA):
        """
        Create your own mytorch.models.MLP4!
        Read the writeup (Hint: MLP4 Section) for further details on MLP4 forward and backward implementation.
        Refer to the pseudocode in the writeup to implement backpropagation through the model.
        """
        if self.debug:
            self.dLdA = [dLdA]

        L = len(self.layers)

        for i in reversed(range(L)):
            dLdA = self.layers[i].backward(dLdA)  # Backpropagate through each layer
            if self.debug:
                self.dLdA = [dLdA] + self.dLdA

        return dLdA # What should be the return value?
