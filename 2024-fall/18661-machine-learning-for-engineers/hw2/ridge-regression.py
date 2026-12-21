import pandas as pd
from sklearn.model_selection import train_test_split
import numpy as np
import matplotlib.pyplot as plt
from os.path import join
import os
from pathlib import Path

class RidgeRegression:
    def __init__(self):
        self.weights = None

    def fit(self, X_train, y_train, lambda_val):
        # Add a bias term with ones to the features
        X_train_bias = np.c_[np.ones(X_train.shape[0]), X_train]
        self.weights = np.linalg.inv(X_train_bias.T @ X_train_bias + lambda_val * np.eye(X_train_bias.shape[1])) @ X_train_bias.T @ y_train
        pass
        

    def predict(self, X):
        # Add a bias term with ones to the features
        X_bias = np.c_[np.ones(X.shape[0]), X]
        
        # Predict the values of the dependent variable
        return X_bias @ self.weights

    def rmse(self, X_val, y_val):
        # Predict the values using the learned model
        y_pred = self.predict(X_val)
        
        # Compute the RMSE error on the validation set
        return np.sqrt(np.mean((y_pred - y_val) ** 2))

if __name__ == '__main__':
    
    # Change to the script directory
    script_dir = Path(__file__).parent.resolve()
    os.chdir(script_dir)
    print(f"Changed working directory to: {os.getcwd()}")
    
    file_path = 'winequality_small.csv' 
    data = pd.read_csv(file_path)
    # print("data", data)
    data.dropna(inplace=True)
    X = data.drop(['type', 'quality'], axis=1)
    y = data['quality']
    X = np.array(X).astype(float)
    y = np.array(y).astype(float)

    X_train, X_val_test, y_train, y_val_test = train_test_split(X, y, test_size=0.4, random_state=61)
    X_val, X_test, y_val, y_test = train_test_split(X_val_test, y_val_test, test_size=0.5, random_state=61)


    ## Evaluation Part 1 #######################################################################################################
    # Initialize lists to store the values of lambda and the corresponding coefficients
    lambdas = [a * 10**b for a in range(1, 10) for b in range(-5, 2)]
    lambdas.sort()
    coefficients = []

    # Fit the model for each lambda and store the learned coefficients
    ridge_model = RidgeRegression()
    for lambda_val in lambdas:
        ridge_model.fit(X_train, y_train, lambda_val)
        coefficients.append(ridge_model.weights)
        
    # Convert coefficients list to numpy array for easier plotting
    coefficients = np.array(coefficients)
    # print("coefficients", coefficients)

    # Plot each coefficient path
    plt.figure(figsize=(10, 6))
    for i in range(coefficients.shape[1]):
        plt.plot(lambdas, coefficients[:, i], label=f'Coefficient {i}')
    plt.xscale('log')
    plt.xlabel('Lambda')
    plt.ylabel('Coefficient Value')
    plt.title('Ridge Coefficients as a Function of Regularization')
    plt.legend()
    plt.show()

    ## Evaluation Part 2 #################################################################################################

    rmse_values = []

    # Fit the model and calculate RMSE for each lambda
    for lambda_val in lambdas:
        ridge_model.fit(X_train, y_train, lambda_val)
        rmse_values.append(ridge_model.rmse(X_val, y_val))

    # Find the lambda value that minimizes the RMSE
    optimal_lambda = lambdas[np.argmin(rmse_values)]
    print(f"Optimal lambda value: {optimal_lambda}")

    # Plot the RMSE values
    plt.figure(figsize=(10, 6))
    plt.plot(lambdas, rmse_values, marker='o')
    plt.xscale('log')
    plt.xlabel('Lambda')
    plt.ylabel('RMSE')
    plt.title('RMSE as a Function of Regularization (Lambda)')
    plt.show()

    ## Evaluation Part 3 ############################################################################################################
    # Fit a model using the optimal lambda and the full training dataset (training + validation)
    X_train_val = np.vstack([X_train, X_val])
    y_train_val = np.hstack([y_train, y_val])
    ridge_model.fit(X_train_val, y_train_val, optimal_lambda)

    # Predict on the test set (use first 20 samples)
    y_test_pred = ridge_model.predict(X_test[:20])

    # Plot the true vs predicted values
    plt.figure(figsize=(10, 6))
    plt.plot(range(20), y_test[:20], marker='o', label='True Values')
    plt.plot(range(20), y_test_pred, marker='x', label='Predicted Values')
    plt.xlabel('Sample Index')
    plt.ylabel('Quality')
    plt.title('True vs Predicted Wine Quality (First 20 Samples)')
    plt.legend()
    plt.show()

    ## Evaluation Part 4 ######################################################################################################
    L = 20  # Number of independent datasets
    N_sub = 50  # Number of samples in each dataset

    # Create L different datasets from X_train
    datasets = [train_test_split(X_train, y_train, train_size=N_sub, random_state=i) for i in range(L)]

    # Store the predictions
    all_predictions = np.zeros((len(lambdas), L, len(X_val)))

    for i, lambda_val in enumerate(lambdas):
        for j, (X_sub, _, y_sub, _) in enumerate(datasets):
            ridge_model.fit(X_sub, y_sub, lambda_val)
            all_predictions[i, j, :] = ridge_model.predict(X_val)

    # Calculate variance for each lambda
    variances = np.var(all_predictions, axis=1)  # Shape: (len(lambdas), len(X_val))

    # Average the variances across all validation samples
    mean_variances = np.mean(variances, axis=1)

    # Plot the variance against lambdas (single line)
    plt.figure(figsize=(10, 6))
    plt.plot(lambdas, mean_variances, label='Average Variance')
    plt.xscale('log')
    plt.xlabel('Lambda')
    plt.ylabel('Variance')
    plt.title('Average Prediction Variance vs Lambda')
    plt.legend()
    plt.show()