from os.path import join
import os
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

import util
import visual_words
import visual_recog
from opts import get_opts


def main():
    opts = get_opts()
    
    # Change to the script directory
    script_dir = Path(__file__).parent.resolve()
    os.chdir(script_dir)
    print(f"Changed working directory to: {os.getcwd()}")

    ## Q1.1
    # img_path = join(opts.data_dir, 'aquarium/sun_aztvjgubyrgvirup.jpg')    
    # img = Image.open(img_path)
    # img = np.array(img).astype(np.float32) / 255
    # filter_responses = visual_words.extract_filter_responses(opts, img)
    # util.display_filter_responses(opts, filter_responses)

    ## Q1.2
    # n_cpu = util.get_num_CPU()
    # visual_words.compute_dictionary(opts, n_worker=n_cpu)
    # -----------------------------------------------------
    # # Define the necessary arguments
    # index = 1
    # alpha = 500  # Number of pixels to sample
    # train_files = "aquarium/sun_aztvjgubyrgvirup.jpg"
    # # Combine arguments into a tuple
    # args = (index, alpha, train_files)
    # visual_words.compute_dictionary_one_image(args)
    
    ## Q1.3
    # img_path = join(opts.data_dir, 'aquarium/sun_akfrnesxfdlceikn.jpg')
    # img = Image.open(img_path)
    # img = np.array(img).astype(np.float32)/255
    # dictionary = np.load(join(opts.out_dir, 'dictionary.npy'))
    # wordmap = visual_words.get_visual_words(opts, img, dictionary)
    # util.visualize_wordmap(wordmap)

    ## Q2.1-2.4
    # n_cpu = util.get_num_CPU()
    # --------------------------------------------------------------
    # hist = visual_recog.get_feature_from_wordmap(opts, wordmap)
    # print("hist", hist, sum(hist)) # verify that sum of histogram equals 1
    # --------------------------------------------------------------
    # histograms = visual_recog.get_feature_from_wordmap_SPM(opts, wordmap)
    # print("histogram all", histograms, sum(histograms)) # verify that sum of histogram equals 1
    # --------------------------------------------------------------
    # n_cpu = util.get_num_CPU()
    # visual_recog.build_recognition_system(opts, n_worker=n_cpu)

    ## Q2.5
    n_cpu = util.get_num_CPU()
    conf, accuracy = visual_recog.evaluate_recognition_system(opts, n_worker=n_cpu)
    
    print(conf)
    print(accuracy)
    np.savetxt(join(opts.out_dir, 'confmat.csv'), conf, fmt='%d', delimiter=',')
    np.savetxt(join(opts.out_dir, 'accuracy.txt'), [accuracy], fmt='%g')


if __name__ == '__main__':
    main()
