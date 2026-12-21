"""Main script for the solution."""

import numpy as np
import pandas as pd
import argparse
import matplotlib.pyplot as plt

import npnn
# temporary
# import os

def _get_args():
    p = argparse.ArgumentParser()
    p.add_argument("--lr", help="learning rate", type=float, default=0.1)
    p.add_argument("--opt", help="optimizer", default="SGD")
    p.add_argument(
        "--epochs", help="number of epochs to train", type=int, default=20)
    p.add_argument(
        "--save_stats", help="Save statistics to file", action="store_true")
    p.add_argument(
        "--save_pred", help="Save predictions to file", action="store_true")
    ### REMEMBER TO UNCOMMENT THIS WHEN SUBMITTING
    p.add_argument("--dataset", help="Dataset file", default="mnist.npz")
    # p.add_argument("--dataset", help="Dataset file", default="mnist.npz")
    ### Test Dataset
    p.add_argument(
        "--test_dataset", help="Dataset file (test set)",
        default="mnist_test.npz")
    # p.add_argument(
    #     "--test_dataset", help="Dataset file (test set)",
    #     default="mnist_test.npz")
    p.set_defaults(save_stats=False, save_pred=False)
    return p.parse_args()


if __name__ == '__main__':
    args = _get_args()
    # base_path = os.path.dirname(args.dataset)
    # Build the model
    model = npnn.Sequential([
        npnn.Dense(784, 256),
        npnn.ELU(alpha=0.9),
        npnn.Dense(256, 64),
        npnn.ELU(alpha=0.9),
        npnn.Dense(64, 10)
    ], loss=npnn.SoftmaxCrossEntropy(), optimizer=npnn.SGD(learning_rate=args.lr))
    # # -----------------------------------------------------------------------------------------------------
    
    # # Load MNIST data and preprocess
    X, y = npnn.load_mnist(args.dataset)
    X = X.reshape((X.shape[0], -1))
    
    # Split into training and validation sets
    indices = np.random.permutation(len(X))
    train_idx, val_idx = indices[:50000], indices[50000:]
    X_train, y_train = X[train_idx], y[train_idx]
    X_val, y_val = X[val_idx], y[val_idx]

    # Create datasets
    train_dataset = npnn.Dataset(X_train, y_train, batch_size=32)
    val_dataset = npnn.Dataset(X_val, y_val, batch_size=32)
    
    # Track stats
    train_loss, train_accuracy = [], []
    val_loss, val_accuracy = [], []

    # Train for specified epochs
    for epoch in range(args.epochs):
        train_metrics = model.train(train_dataset)
        val_metrics = model.test(val_dataset)
        
        train_loss.append(train_metrics[0])
        train_accuracy.append(train_metrics[1])
        val_loss.append(val_metrics[0])
        val_accuracy.append(val_metrics[1])
        print(f"Epoch {epoch+1}/{args.epochs}, Train Loss: {train_metrics[0]}, Train Acc: {train_metrics[1]}, Val Loss: {val_metrics[0]}, Val Acc: {val_metrics[1]}")

    # Define the base path using the dataset argument as a reference
    # base_path = os.path.dirname(args.dataset)
    # Save stats if specified
    if args.save_stats:
        pd.DataFrame({
            "train_loss": train_loss,
            "train_accuracy": train_accuracy,
            "val_loss": val_loss,
            "val_accuracy": val_accuracy
        }).to_csv(f"stats_{args.opt}_{args.lr}.csv")
        
    # Save predictions.
    if args.save_pred:
        X_test, _ = npnn.load_mnist("mnist_test.npz")
        X_test = X_test.reshape((X_test.shape[0], -1))
        y_pred = np.argmax(model.forward(X_test), axis=1).astype(np.uint8)
        np.save("mnist_test_pred.npy", y_pred)
    
    # Plotting loss and accuracy curves
    epochs = range(1, args.epochs + 1)
    
    # Loss curve
    plt.figure()
    plt.plot(epochs, train_loss, 'bo-', label='Train Loss')
    plt.plot(epochs, val_loss, 'ro-', label='Validation Loss')
    plt.xlabel("Epochs")
    plt.ylabel("Loss")
    plt.legend()
    plt.title("Train vs Validation Loss")
    plt.show()
    
    # Accuracy curve
    plt.figure()
    plt.plot(epochs, train_accuracy, 'bo-', label='Train Accuracy')
    plt.plot(epochs, val_accuracy, 'ro-', label='Validation Accuracy')
    plt.xlabel("Epochs")
    plt.ylabel("Accuracy")
    plt.legend()
    plt.title("Train vs Validation Accuracy")
    plt.show()

    # ----------------------------------------------------------------------------------------------
    ''' 
    3.4.2 Custom Implementation for my file path
    '''
    
    # Save stats if specified
    # if args.save_stats:
    #     pd.DataFrame({
    #         "train_loss": train_loss,
    #         "train_accuracy": train_accuracy,
    #         "val_loss": val_loss,
    #         "val_accuracy": val_accuracy
    #     }).to_csv(f"stats_{args.opt}_{args.lr}.csv")
    
    # Save stats if specified
    # if args.save_stats:
    # pd.DataFrame({
    #     "train_loss": train_loss,
    #     "train_accuracy": train_accuracy,
    #     "val_loss": val_loss,
    #     "val_accuracy": val_accuracy
    # }).to_csv(os.path.join(base_path, f"stats_{args.opt}_{args.lr}.csv"))

    # Save predictions
    # if args.save_pred:
    #     X_test, _ = npnn.load_mnist("mnist_test.npz")
    #     X_test = X_test.reshape((X_test.shape[0], -1))
    #     y_pred = np.argmax(model.forward(X_test), axis=1).astype(np.uint8)
    #     np.save("mnist_test_pred.npy", y_pred)
    
    # if args.save_pred:
    # # Load test dataset
    # X_test, _ = npnn.load_mnist(args.test_dataset)
    # X_test = X_test.reshape((X_test.shape[0], -1))

    # # Get predictions for the test set
    # y_pred = np.argmax(model.forward(X_test, train=False), axis=1).astype(np.uint8)
    
    # # Save predictions to file
    # np.save(os.path.join(base_path, "mnist_test_pred.npy"), y_pred)
    # print("Test predictions saved to mnist_test_pred.npy")
    
    # ------------------------------------------------------------------------------------------
    ''' 
    3.4.3 exploring the range of learning rates for SGD
    '''
 
    # # Define the range of learning rates
    # learning_rates = [0.05, 0.1, 0.2, 0.5, 1.0]
    # lowest_validation_losses = []

    # # Load dataset and create train/validation split
    # X, y = npnn.load_mnist(args.dataset)
    # X = X.reshape((X.shape[0], -1))  # Flatten the data
    # indices = np.random.permutation(len(X))
    # train_idx, val_idx = indices[:50000], indices[50000:]
    # X_train, y_train = X[train_idx], y[train_idx]
    # X_val, y_val = X[val_idx], y[val_idx]

    # # Iterate over each learning rate and track validation losses
    # for lr in learning_rates:
    #     # Initialize model, loss, and optimizer for this learning rate
    #     model = npnn.Sequential(
    #         modules=[
    #             npnn.Dense(784, 256),
    #             npnn.ELU(alpha=0.9),
    #             npnn.Dense(256, 64),
    #             npnn.ELU(alpha=0.9),
    #             npnn.Dense(64, 10)
    #         ],
    #         loss=npnn.SoftmaxCrossEntropy(),
    #         optimizer=npnn.SGD(learning_rate=lr)
    #     )
        
    #     # Prepare Dataset
    #     train_dataset = npnn.Dataset(X_train, y_train, batch_size=32)
    #     val_dataset = npnn.Dataset(X_val, y_val, batch_size=32)
        
    #     # Train the model for 20 epochs and track validation loss
    #     val_losses = []
    #     for epoch in range(20):
    #         model.train(train_dataset)  # Train for one epoch
    #         val_loss, _ = model.test(val_dataset)  # Test on validation set
    #         val_losses.append(val_loss)
    #         print(f"validation loss for {lr} is {val_loss}")
        
    #     # Record the lowest validation loss for this learning rate
    #     lowest_validation_losses.append(min(val_losses))

    # # Convert learning rates to log scale
    # log_learning_rates = np.log10(learning_rates)

    # # Plotting
    # fig, ax = plt.subplots()
    # ax.plot(log_learning_rates, lowest_validation_losses, marker='o')
    # ax.set_xticks(log_learning_rates)
    # ax.set_xticklabels(learning_rates)
    # ax.set_xlabel("Learning Rate")
    # ax.set_ylabel("Lowest Validation Loss")
    # ax.set_title("Effect of Learning Rate on Validation Loss")
    # plt.show()
    
    # ------------------------------------------------------------------------------------------
    ''' 
    3.4.3 exploring the range of learning rates for the Adam Optimizer
    '''

    # learning_rates = [0.05, 0.1, 0.2, 0.5, 1.0]
    # best_val_losses = []
    
    # # Load dataset and create train/validation split
    # X, y = npnn.load_mnist(args.dataset)
    # X = X.reshape((X.shape[0], -1))  # Flatten the data
    # indices = np.random.permutation(len(X))
    # train_idx, val_idx = indices[:50000], indices[50000:]
    # X_train, y_train = X[train_idx], y[train_idx]
    # X_val, y_val = X[val_idx], y[val_idx]

    # for lr in learning_rates:
    #     print(f"Training with learning rate: {lr}")

    #     # Create the model with the Adam optimizer
    #     model = npnn.Sequential(
    #         modules=[
    #             npnn.Dense(784, 256),  # First Dense layer
    #             npnn.ELU(alpha=0.9),  # ELU activation
    #             npnn.Dense(256, 64),  # Second Dense layer
    #             npnn.ELU(alpha=0.9),  # ELU activation
    #             npnn.Dense(64, 10),  # Output layer
    #         ],
    #         loss=npnn.SoftmaxCrossEntropy(),  # Loss function
    #         optimizer=npnn.Adam(learning_rate=lr)  # Adam optimizer with current learning rate
    #     )
        
    #     # Create datasets
    #     train_dataset = npnn.Dataset(X_train, y_train, batch_size=32)
    #     val_dataset = npnn.Dataset(X_val, y_val, batch_size=32)

    #     # Train for the specified number of epochs and record the validation loss
    #     val_losses = []
    #     for epoch in range(args.epochs):
    #         train_loss, train_accuracy = model.train(train_dataset)
    #         val_loss, val_accuracy = model.test(val_dataset)
    #         val_losses.append(val_loss)
    #         print(f"Epoch {epoch + 1}/{args.epochs} - Train loss: {train_loss:.4f}, Val loss: {val_loss:.4f}, Val accuracy: {val_accuracy:.4f}")

    #     best_val_losses.append(min(val_losses))

    # # Plot the results
    # plt.figure()
    # plt.plot(learning_rates, best_val_losses, marker='o')
    # plt.xscale('log')  # Log scale for learning rate
    # plt.xticks(learning_rates, learning_rates)  # Set x-ticks
    # plt.xlabel("Learning Rate")
    # plt.ylabel("Best Validation Loss")
    # plt.title("Adam Optimizer: Best Validation Loss vs Learning Rate")
    # plt.grid()
    # plt.show()

