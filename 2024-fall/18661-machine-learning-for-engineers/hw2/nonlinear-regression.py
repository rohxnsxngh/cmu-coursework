import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from numpy.linalg import inv, pinv
from sklearn.model_selection import train_test_split
from os.path import join
import os
from pathlib import Path

class SinusoidalRegressor:
    def __init__(self):
        self.k = None
        self.weights = None

    def phi(self, x):
        # Basis function for a general 2k, with sin and cos components
        Phi = np.ones((x.shape[0], 2 * self.k + 1))  # Add a bias term, hence the +1
        for i in range(1, self.k + 1):
            Phi[:, 2 * i - 1] = np.sin(i * x)  # Sin component
            Phi[:, 2 * i] = np.cos(i * x)  # Cos component
        return Phi

    def fit(self, X_train, Y_train, k):
        self.k = k
        # Construct the design matrix Phi for all data points in X_train
        Phi_train = self.phi(X_train)
        # Solve for the weights using the normal equation with a pseudo-inverse
        # Make sure the shapes align: Phi.T @ Phi should be a square matrix and Phi.T @ Y_train should be a vector
        self.weights = pinv(Phi_train.T @ Phi_train) @ Phi_train.T @ Y_train
        pass

    def predict(self, X):
        # Check if the model is fitted
        if self.weights is None:
            raise ValueError("Model is not fitted yet.")
        # Apply the learned model
        Phi_X = self.phi(X)
        return Phi_X @ self.weights

    def rmse(self, X_val, Y_val):
        # Predict the values for X_val
        Y_pred = self.predict(X_val)
        # Calculate the RMSE
        return np.sqrt(np.mean((Y_pred - Y_val) ** 2))

if __name__ == '__main__':
    # Change to the script directory
    script_dir = Path(__file__).parent.resolve()
    os.chdir(script_dir)
    print(f"Changed working directory to: {os.getcwd()}")
    
    np.random.seed(61)
    csv_file = 'nonlinear-regression-data.csv'
    data = pd.read_csv(csv_file)
    x = np.array(data['X'])
    y = np.array(data['Noisy_y'])
    
    ### Evaluation Part 0 #################################################################################

    # Split the data into training and validation sets
    X_train, X_val, y_train, y_val = train_test_split(x, y, test_size=16/61, random_state=61)


    ### Evaluation Part 1 and 2 #################################################################################

    # Initialize the model
    train_errors = []
    val_errors = []
    ks = list(range(1, 11))

    # Vary k from 1 to 10 and obtain RMSE error on the training set and validation set
    for k in ks:
        model = SinusoidalRegressor()
        model.fit(X_train, y_train, k)
        train_rmse = model.rmse(X_train, y_train)
        val_rmse = model.rmse(X_val, y_val)
        train_errors.append(train_rmse)
        val_errors.append(val_rmse)
        
    # Plotting the training error and validation error versus k
    # plt.figure(figsize=(10, 6))
    # plt.plot(ks, train_errors, label="Training RMSE", marker='o')
    # plt.plot(ks, val_errors, label="Validation RMSE", marker='o')
    # plt.xlabel('k (Number of sin/cos pairs)')
    # plt.ylabel('RMSE')
    # plt.title('Training and Validation RMSE vs k')
    # plt.legend()
    # plt.grid(True)
    # plt.show()

    # Plotting the training error versus k
    plt.figure(figsize=(8, 6))
    plt.plot(ks, train_errors, label="Training RMSE", marker='o', color='blue')
    plt.xlabel('k (Number of sin/cos pairs)')
    plt.ylabel('Training RMSE')
    plt.title('Training RMSE vs k')
    plt.grid(True)
    plt.show()

    # Plotting the validation error versus k
    plt.figure(figsize=(8, 6))
    plt.plot(ks, val_errors, label="Validation RMSE", marker='o', color='red')
    plt.xlabel('k (Number of sin/cos pairs)')
    plt.ylabel('Validation RMSE')
    plt.title('Validation RMSE vs k')
    plt.grid(True)
    plt.show()

    ### Evaluation Part 4 #################################################################################
    # You will reate separate plots for each k you can use plt.subplots function
    # Create separate plots for each k
    fig, axs = plt.subplots(5, 2, figsize=(15, 25))
    axs = axs.flatten()

    for idx, k in enumerate(ks):
        model = SinusoidalRegressor()
        model.fit(X_train, y_train, k)
        
        # Predict values for plotting
        X_plot = np.linspace(min(x), max(x), 1000)
        Y_plot = model.predict(X_plot)
        
        # Plot original data and predicted curve
        axs[idx].scatter(X_train, y_train, color='blue', label='Training Data')
        axs[idx].scatter(X_val, y_val, color='red', label='Validation Data')
        axs[idx].plot(X_plot, Y_plot, color='green', label=f'Model with k={k}')
        axs[idx].set_xlabel('X')
        axs[idx].set_ylabel('Y')
        axs[idx].legend()
        axs[idx].set_title(f'Model Prediction for k={k}')
        axs[idx].grid(True)

    plt.tight_layout()
    plt.show()
    
    # values of k to plot
    k_values_to_plot = [1, 3, 5, 10]

    # Create subplots for the specified k values
    fig, axs = plt.subplots(2, 2, figsize=(15, 12))  # 2x2 grid for 4 plots
    axs = axs.flatten()  # Flatten the 2x2 grid into a 1D array to easily index

    for idx, k in enumerate(k_values_to_plot):
        model = SinusoidalRegressor()
        model.fit(X_train, y_train, k)
        
        # Predict values for plotting
        X_plot = np.linspace(min(x), max(x), 1000)
        Y_plot = model.predict(X_plot)
        
        # Plot original data and predicted curve
        axs[idx].scatter(X_train, y_train, color='blue', label='Training Data')
        axs[idx].scatter(X_val, y_val, color='red', label='Validation Data')
        axs[idx].plot(X_plot, Y_plot, color='green', label=f'Model with k={k}')
        axs[idx].set_xlabel('X')
        axs[idx].set_ylabel('Y')
        axs[idx].legend()
        axs[idx].set_title(f'Model Prediction for k={k}')
        axs[idx].grid(True)

    plt.tight_layout()
    plt.show()