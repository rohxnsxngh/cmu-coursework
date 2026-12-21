from scipy.io import loadmat
from matplotlib import pyplot as plt
import numpy as np
import math
import os

def pca_fun(input_data, target_k): 
    """
    Performs PCA to reduce dimensionality.
    
    Parameters:
    - input_data: n x d array containing n d-dimensional data points (array)
    - target_k: target dimensionality k < d (int > 0)
    
    Returns:
    - d x k matrix containing k eigenvectors (array)
    """
    # Center the data
    mean_vector = np.mean(input_data, axis=0)
    centered_data = input_data - mean_vector
    
    # Compute covariance matrix
    covariance_matrix = np.cov(centered_data, rowvar=False)
    
    # Calculate eigenvectors and eigenvalues
    eigenvalues, eigenvectors = np.linalg.eigh(covariance_matrix)  # Use eigh since covariance matrix is symmetric
    
    # Sort eigenvectors by eigenvalues (descending order)
    sorted_indices = np.argsort(eigenvalues)[::-1]
    eigenvectors = eigenvectors[:, sorted_indices]
    
    # Select the top k eigenvectors
    top_k_eigenvectors = eigenvectors[:, :target_k]
    
    return top_k_eigenvectors

# of plots
top_k = 10
cols = 5   # Number of columns
rows = math.ceil(top_k / cols)  # Number of rows

# Define the local path to face_data.mat
current_dir = os.path.dirname(__file__)  # Directory of the current script
file_name = 'face_data.mat'
file_path = os.path.join(current_dir, file_name)

# Load the data
data = loadmat(file_path)
raw_image = data['image'][0]  # Each element is a 50x50 face
person_id = data['personID'][0]
subset_id = data['subsetID'][0]

# Preprocess the images into a data matrix (each row is an unrolled image)
data_matrix = np.array([img.flatten() for img in raw_image])

# Apply PCA to reduce dimensionality
eigenfaces = pca_fun(data_matrix, target_k=top_k)

# Create the grid layout for original images
original_faces_grid = np.zeros((50 * rows, 50 * cols))

# Fill the grid with original images
for i in range(top_k):
    row = i // cols  # Determine the row
    col = i % cols   # Determine the column
    original_faces_grid[row * 50:(row + 1) * 50, col * 50:(col + 1) * 50] = raw_image[i+20]

# Plot the grid of original images
plt.figure(figsize=(10, 10))
plt.imshow(original_faces_grid, cmap='gray')
plt.axis('off')
plt.title(f"Original Faces: {rows} x {cols}")
plt.show()

# Visualize eigenfaces
eigenfaces_grid = np.zeros((50 * rows, 50 * cols))

# Reshape top-k eigenfaces to 50x50 and populate the grid
for i in range(top_k):
    row = i // cols
    col = i % cols
    eigenface_image = eigenfaces[:, i].reshape(50, 50)  # Reshape to 50x50
    eigenfaces_grid[row * 50:(row + 1) * 50, col * 50:(col + 1) * 50] = eigenface_image

# Plot the grid of eigenfaces
plt.figure(figsize=(10, 10))
plt.imshow(eigenfaces_grid, cmap='gray')
plt.axis('off')
plt.title(f"Eigenfaces: {rows} x {cols}")
plt.show()
