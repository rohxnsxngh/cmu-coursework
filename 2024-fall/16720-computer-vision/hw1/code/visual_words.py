import os, multiprocessing
from os.path import join, isfile

import numpy as np
from PIL import Image
import scipy.ndimage
import skimage.color
import sklearn.cluster
from multiprocessing import Pool
from opts import get_opts


def extract_filter_responses(opts, img):
    '''
    Extracts the filter responses for the given image.

    [input]
    * opts    : options
    * img    : numpy.ndarray of shape (H,W) or (H,W,3)
    [output]
    * filter_responses: numpy.ndarray of shape (H,W,3F)
    '''
    
    filter_scales = opts.filter_scales

    # Ensure the input image has 3 channels (RGB)
    if len(img.shape) < 3:
        img = np.tile(img[:, :, np.newaxis], (1, 1, 3))
    
    if img.shape[-1] > 3:
        img = img[:, :, :3]

    # Convert the image from RGB to LAB color space
    lab_img = skimage.color.rgb2lab(img)

    num_scales = len(filter_scales)
    num_filters = 4  # Gaussian, Laplacian of Gaussian, Gradient X, Gradient Y
    num_channels = 3  # Assuming RGB channels
    num_filter_responses = num_scales * num_filters

    height, width = img.shape[:2]
    filter_responses = np.zeros((height, width, num_channels * num_filter_responses))

    for scale_idx, scale in enumerate(filter_scales):
        for channel in range(num_channels):
            response_idx = scale_idx * num_filters * num_channels + channel

            # Apply filters
            filter_responses[:, :, response_idx + num_channels * 0] = scipy.ndimage.gaussian_filter(
                lab_img[:, :, channel], sigma=scale)  # Gaussian
            filter_responses[:, :, response_idx + num_channels * 1] = scipy.ndimage.gaussian_laplace(
                lab_img[:, :, channel], sigma=scale)  # Laplacian of Gaussian
            filter_responses[:, :, response_idx + num_channels * 3] = scipy.ndimage.gaussian_filter(
                lab_img[:, :, channel], sigma=scale, order=[1, 0])  # Gradient X
            filter_responses[:, :, response_idx + num_channels * 2] = scipy.ndimage.gaussian_filter(
                lab_img[:, :, channel], sigma=scale, order=[0, 1])  # Gradient Y

    return filter_responses

def compute_dictionary_one_image(args):
    '''
    Extracts a random subset of filter responses of an image and save it to disk
    This is a worker function called by compute_dictionary

    Your are free to make your own interface based on how you implement compute_dictionary
    '''
    # Load and process images
    opts = get_opts()
    index, alpha, train_files = args
    img = Image.open('../data/'+(train_files))
    img = np.array(img).astype(np.float32) / 255

    # randomly collect pixels
    filter_response = extract_filter_responses(opts, img)
    random_y = np.random.choice(filter_response.shape[0], int(alpha))
    random_x = np.random.choice(filter_response.shape[1], int(alpha))

    sub_img = filter_response[random_y, random_x, :]
    np.save(os.path.join('../temp/', str(index) + '.npy'), sub_img)
    pass

def compute_dictionary(opts, n_worker=1):
    '''
    Creates the dictionary of visual words by clustering using k-means.

    [input]
    * opts         : options
    * n_worker     : number of workers to process in parallel
    
    [saved]
    * dictionary : numpy.ndarray of shape (K,3F)
    '''

    data_dir = opts.data_dir
    feat_dir = opts.feat_dir
    out_dir = opts.out_dir
    K = opts.K
    alpha = opts.alpha
    
    # Read training file names
    train_files_path = join(data_dir, 'train_files.txt')
    if not os.path.exists(train_files_path):
        raise FileNotFoundError(f"Train files list not found: {train_files_path}")
    
    with open(train_files_path, 'r') as f:
        train_files = f.read().splitlines()

    img_size = len(train_files)
    if img_size == 0:
        raise ValueError("No training files found.")

    img_list = np.arange(img_size)
    alpha_list = np.full(img_size, alpha)

    # Parallel processing
    args = list(zip(img_list, alpha_list, train_files))
    with Pool(n_worker) as worker:
        worker.map(compute_dictionary_one_image, args)

    # Collect filter responses
    filter_responses = []
    for i in range(img_size):
        temp_file_path = join("../temp/", f'{i}.npy')
        if not os.path.exists(temp_file_path):
            raise FileNotFoundError(f"Temporary file not found: {temp_file_path}")
        temp_files = np.load(temp_file_path)
        filter_responses.append(temp_files)

    filter_responses = np.concatenate(filter_responses, axis=0)

    # K-means clustering
    kmeans = sklearn.cluster.KMeans(n_clusters=K)
    kmeans.fit(filter_responses)
    dictionary = kmeans.cluster_centers_

    # Save the dictionary
    np.save(join(out_dir, 'dictionary.npy'), dictionary)
    pass

def get_visual_words(opts, img, dictionary):
    '''
    Compute visual words mapping for the given img using the dictionary of visual words.

    [input]
    * opts    : options
    * img    : numpy.ndarray of shape (H,W) or (H,W,3)
    
    [output]
    * wordmap: numpy.ndarray of shape (H,W)
    '''
     
    if img.ndim not in [2, 3]:
        raise ValueError(f"Invalid image shape: {img.shape}. Image should be 2D or 3D.")

    if img.ndim == 2:
        img = np.expand_dims(img, axis=2)
        
    if dictionary.ndim != 2:
        raise ValueError(f"Invalid dictionary shape: {dictionary.shape}. Dictionary should be 2D.")

    H, W = img.shape[:2]

    # Extract filter responses
    filted_img = extract_filter_responses(opts, img)
    filted_img = filted_img.reshape(H * W, dictionary.shape[-1])

    if filted_img.shape[1] != dictionary.shape[1]:
        raise ValueError(f"Filter response shape mismatch: {filted_img.shape[1]} and dictionary shape: {dictionary.shape[1]}.")

    # Compute distances and map to visual words
    distances = scipy.spatial.distance.cdist(filted_img, dictionary, 'euclidean')
    word_indices = np.argmin(distances, axis=1)
    wordmap = word_indices.reshape(H, W)

    return wordmap    

