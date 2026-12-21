import os, math, multiprocessing
from os.path import join
from copy import copy

import numpy as np
from PIL import Image

import visual_words


def get_feature_from_wordmap(opts, wordmap):
    '''
    Compute histogram of visual words.

    [input]
    * opts      : options
    * wordmap   : numpy.ndarray of shape (H,W)

    [output]
    * hist: numpy.ndarray of shape (K)
    '''

    K = opts.K
    # Flatten the wordmap to a 1D array and compute the histogram
    hist, _ = np.histogram(wordmap.flatten(), bins=np.arange(K + 1))

    # Normalize the histogram
    hist = hist / np.sum(hist)

    return hist


def get_feature_from_wordmap_SPM(opts, wordmap):
    '''
    Compute histogram of visual words using spatial pyramid matching.

    [input]
    * opts      : options
    * wordmap   : numpy.ndarray of shape (H,W)

    [output]
    * hist_all: numpy.ndarray of shape (K*(4^L-1)/3)
    '''
        
    K = opts.K
    L = opts.L
    # Load the dictionary (unused in the current function but might be relevant for other purposes)
    dictionary = np.load(join(opts.out_dir, 'dictionary.npy'))
    dict_size = len(dictionary)
    # print(dict_size)

    hist_all = []

    for l in range(L, -1, -1):
        num_cells = 2.0 ** l
        if l > 1:
            weight = 2.0 ** (l - L - 1)
        else:
            weight = 2.0 ** max(-L, 0)

        # Split the wordmap into (num_cells x num_cells) sub-regions
        sub_maps = [
            sub_mat 
            for sub_row in np.array_split(wordmap, num_cells, axis=0)
            for sub_mat in np.array_split(sub_row, num_cells, axis=1)
        ]

        for sub_map in sub_maps:
            hist = get_feature_from_wordmap(opts, sub_map)
            hist_all.append(hist * weight)

    hist_all = np.concatenate(hist_all)

    if np.sum(hist_all) > 0:
        hist_all /= np.sum(hist_all)

    return hist_all
    
    
def get_image_feature(opts, img_index, img_path, label):
    '''
    Extracts the spatial pyramid matching feature.

    [input]
    * opts      : options
    * img_index : index of the image in the dataset
    * img_path  : path of image file to read
    * label     : label of the image

    [output]
    * feature: numpy.ndarray of shape (K*(4^L-1)/3)
    '''

    data_dir = opts.data_dir
    out_dir = opts.out_dir
    spm_layer_num = opts.L

    dictionary = np.load(join(out_dir, 'dictionary.npy'))

    img = Image.open(join(data_dir, img_path))
    img = np.array(img).astype(np.float32) / 255.0

    wordmap = visual_words.get_visual_words(opts, img, dictionary)

    features = get_feature_from_wordmap_SPM(opts, wordmap)

    np.savez(join("../temp", f"train_{img_index}.npz"), features=features, labels=label, allow_pickle=True)
    pass


def process_image(args):
    # multiprocessing.Pool.map expects a function that takes a single argument, but get_image_feature takes multiple arguments
    # Helper Function (process_image): This function unpacks the arguments tuple and calls get_image_feature with the appropriate arguments
    return get_image_feature(*args)


def build_recognition_system(opts, n_worker=1):
    '''
    Creates a trained recognition system by generating training features from all training images.

    [input]
    * opts        : options
    * n_worker  : number of workers to process in parallel

    [saved]
    * features: numpy.ndarray of shape (N,M)
    * labels: numpy.ndarray of shape (N)
    * dictionary: numpy.ndarray of shape (K,3F)
    * SPM_layer_num: number of spatial pyramid layers
    '''

    data_dir = opts.data_dir
    out_dir = opts.out_dir
    spm_layer_num = opts.L
    K = opts.K

    # Read training file paths and labels
    with open(join(data_dir, 'train_files.txt')) as f:
        train_files = f.read().splitlines()
    train_labels = np.loadtxt(join(data_dir, 'train_labels.txt'), dtype=np.int32)

    dictionary = np.load(join(out_dir, 'dictionary.npy'))

    # Create parameter list for multiprocessing
    img_len = len(train_files)
    parameter_list = [(opts, img_index, img_path, label) for img_index, img_path, label in zip(range(img_len), train_files, train_labels)]

    # Extract features in parallel
    with multiprocessing.Pool(n_worker) as pool:
        pool.map(process_image, parameter_list)

    # Collect all features
    features = []
    for i in range(img_len):
        temp = np.load(join("../temp", f"train_{i}.npz"), allow_pickle=True)
        features.append(temp['features'])

    # Save the trained recognition system
    np.savez_compressed(join(out_dir, 'trained_system.npz'),
                        features=np.array(features),
                        labels=train_labels,
                        dictionary=dictionary,
                        SPM_layer_num=spm_layer_num)
    
    pass 

def distance_to_set(word_hist, histograms):
    '''
    Compute similarity between a histogram of visual words with all training image histograms.

    [input]
    * word_hist: numpy.ndarray of shape (K)
    * histograms: numpy.ndarray of shape (N,K)

    [output]
    * hist_dist: numpy.ndarray of shape (N)
    '''

    # Compute the element-wise minimum between the query histogram and each training histogram
    hist_min = np.minimum(word_hist, histograms)

    # Sum the element-wise minima along the histogram bins to get similarity scores
    similarity = np.sum(hist_min, axis=1)

    return similarity 

def process_images(opts, dictionary, features, train_labels, img_path, true_label):
    '''
    Processes an image to compute the features and get the predicted label.

    [input]
    * opts        : options
    * dictionary  : dictionary for visual words
    * features    : training features
    * train_labels: training labels
    * img_path    : path to the image file
    * true_label  : true label of the image

    [output]
    * true_label  : true label of the image
    * pre_label   : predicted label of the image
    '''
    img = np.array(Image.open(img_path).convert('RGB')).astype(np.float32) / 255.0
    wordmap = visual_words.get_visual_words(opts, img, dictionary)
    test_feat = get_feature_from_wordmap_SPM(opts, wordmap)
    sim = distance_to_set(test_feat, features)
    pre_label = train_labels[np.argmax(sim)]
    # print("pre_label:", pre_label, "true_label", true_label, "image path", img_path)
    return true_label, pre_label
    
def evaluate_recognition_system(opts, n_worker=1):
    '''
    Evaluates the recognition system for all test images and returns the confusion matrix.

    [input]
    * opts        : options
    * n_worker  : number of workers to process in parallel

    [output]
    * conf: numpy.ndarray of shape (8,8)
    * accuracy: accuracy of the evaluated system
    '''

    data_dir = opts.data_dir
    out_dir = opts.out_dir

    # Load the trained system
    trained_system = np.load(join(out_dir, 'trained_system.npz'))
    dictionary = trained_system['dictionary']
    features = trained_system['features']
    train_labels = trained_system['labels']
    spm_layer_num = trained_system['SPM_layer_num']

    test_opts = copy(opts)
    test_opts.K = dictionary.shape[0]
    test_opts.L = spm_layer_num

    test_files = open(join(data_dir, 'test_files.txt')).read().splitlines()
    test_labels = np.loadtxt(join(data_dir, 'test_labels.txt'), dtype=np.int32)
    test_len = len(test_files)

    # Initialize confusion matrix
    num_classes = 8
    conf = np.zeros((num_classes, num_classes), dtype=int)

    # Prepare arguments for worker processes
    args = [(test_opts, dictionary, features, train_labels, join(data_dir, test_files[i]), test_labels[i]) for i in range(test_len)]

    # Use multiprocessing to process images in parallel
    with multiprocessing.Pool(n_worker) as pool:
        results = pool.starmap(process_images, args)

    # Update confusion matrix based on results
    for true_label, pre_label in results:
        conf[true_label, pre_label] += 1

    # Calculate accuracy
    accuracy = np.trace(conf) / np.sum(conf)
    
    return conf, accuracy

