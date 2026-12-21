"""Neural Network model."""

from .modules import Module
from .optimizer import Optimizer

import numpy as np


def categorical_cross_entropy(pred, labels, epsilon=1e-10):
    """Cross entropy loss function.

    Parameters
    ----------
    pred : np.array
        Softmax label predictions. Should have shape (batch, num_classes).
    labels : np.array
        One-hot true labels. Should have shape (batch, num_classes).
    epsilon : float
        Small constant to add to the log term of cross entropy to help
        with numerical stability.

    Returns
    -------
    float
        Cross entropy loss.
    """
    assert(np.shape(pred) == np.shape(labels))
    return np.mean(-np.sum(labels * np.log(pred + epsilon), axis=1))


def categorical_accuracy(pred, labels):
    """Accuracy statistic.

    Parameters
    ----------
    pred : np.array
        Softmax label predictions. Should have shape (batch, num_classes).
    labels : np.array
        One-hot true labels. Should have shape (batch, num_classes).

    Returns
    -------
    float
        Mean accuracy in this batch.
    """
    assert(np.shape(pred) == np.shape(labels))
    return np.mean(np.argmax(pred, axis=1) == np.argmax(labels, axis=1))


class Sequential:
    """Sequential neural network model.

    Parameters
    ----------
    modules : Module[]
        List of modules (i.e., layers), from first to last (except the final activation layer).
    loss : Module
        Final output activation and loss function.
    optimizer : Optimizer
        Optimization policy to use during training.
    """

    def __init__(self, modules, loss=None, optimizer=None):

        for module in modules:
            assert(isinstance(module, Module))
        assert(isinstance(loss, Module))
        assert(isinstance(optimizer, Optimizer))

        self.modules = modules
        self.loss = loss

        self.params = []
        for module in modules:
            self.params += module.trainable_weights

        self.optimizer = optimizer
        self.optimizer.initialize(self.params)

    def forward(self, X, train=True):
        """Model forward pass.

        Parameters
        ----------
        X : np.array
            Input data

        Keyword Args
        ------------
        train : bool
            Indicates whether we are training or testing.

        Returns
        -------
        np.array
            Batch predictions; should have shape (batch, num_classes).
        """
        for module in self.modules:
            X = module.forward(X, train=train)
        
        # Apply the final activation (loss) layer
        output = self.loss.forward(X, train=train)
        return output

    def backward(self, y):
        """Model backwards pass.

        Parameters
        ----------
        y : np.array
            True labels.
        """
        # Start with the gradient from the loss layer
        grad = self.loss.backward(y)
        
        # Backpropagate through each module in reverse order
        for module in reversed(self.modules):
            grad = module.backward(grad)

    def train(self, dataset):
        """Fit model on dataset for a single epoch.

        Parameters
        ----------
        X : np.array
            Input images
        dataset : Dataset
            Training dataset with batches already split.

        Notes
        -----
        You may find tqdm, which creates progress bars, to be helpful:

        Returns
        -------
        (float, float)
            [0] Mean train loss during this epoch.
            [1] Mean train accuracy during this epoch.
        """
        total_loss = 0
        total_accuracy = 0
        num_batches = dataset.size  # Number of batches in the dataset

        for X, y in dataset:
            # Forward pass
            pred = self.forward(X, train=True)

            # Compute loss and accuracy
            loss = categorical_cross_entropy(pred, y)
            acc = categorical_accuracy(pred, y)
            
            total_loss += loss
            total_accuracy += acc

            # Backward pass
            self.backward(y)

            # Apply gradients to update parameters
            self.optimizer.apply_gradients(self.params)

        # Compute mean loss and accuracy over all batches
        mean_loss = total_loss / num_batches
        mean_accuracy = total_accuracy / num_batches

        return mean_loss, mean_accuracy

    def test(self, dataset):
        """Compute test/validation loss for dataset.

        Parameters
        ----------
        dataset : Dataset
            Validation dataset with batches already split.

        Returns
        -------
        (float, float)
            [0] Mean test loss.
            [1] Test accuracy.
        """
        total_loss = 0
        total_accuracy = 0
        num_batches = dataset.size  # Number of batches in the dataset

        for X, y in dataset:
            # Forward pass without updating weights
            pred = self.forward(X, train=False)

            # Compute loss and accuracy
            loss = categorical_cross_entropy(pred, y)
            acc = categorical_accuracy(pred, y)

            total_loss += loss
            total_accuracy += acc

        # Compute mean loss and accuracy over all batches
        mean_loss = total_loss / num_batches
        mean_accuracy = total_accuracy / num_batches

        return mean_loss, mean_accuracy
