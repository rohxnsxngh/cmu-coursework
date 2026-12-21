# 16-720 - Computer Vision

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Fall 2024

## About

Five homeworks that build classic computer vision pipelines mostly from scratch in Python: scene classification, planar homographies, two-view 3D reconstruction, neural networks with detection and tracking, and photometric stereo. Homework 1 is a small Python package with a written report; the others are Jupyter notebooks that hold the derivations, code, and results together.

The function skeletons, docstrings, plotting helpers, and question text in these files come from the course staff. The implementations, answers, and results are mine.

## Contents

| Folder | Topic | What is there |
| --- | --- | --- |
| [hw1](hw1/) | Scene classification with bags of visual words and spatial pyramid matching | [Code](hw1/code/), [report](hw1/report.pdf), [filter responses and wordmaps](hw1/results/). Best run: 67% accuracy over 8 scene classes ([confusion matrix](hw1/code/confmat.csv)), up from 54.25% in the initial run |
| [hw2](hw2/) | Planar homographies: FAST/BRIEF matching, normalized DLT, RANSAC, image warping, panorama | [Notebook](hw2/homographies.ipynb), [match and rotation figures](hw2/results/). The ablation write-up in Q2.1.5 and the extra-credit rotation/scale-invariant BRIEF questions were left unfinished |
| [hw3](hw3/) | 3D reconstruction: eight-point algorithm, essential matrix, triangulation, RANSAC, bundle adjustment, multi-view keypoints | [Notebook](hw3/reconstruction.ipynb) |
| [hw4](hw4/) | Fully connected network in NumPy for character recognition, Faster R-CNN detection, IOU-based tracking, text extraction from images | [Notebook](hw4/neural-networks.ipynb). The first trained network reached 74.4% test accuracy; the best learning rate in the sweep (0.003) reached 75% |
| [hw5](hw5/) | Calibrated and uncalibrated photometric stereo, surface integration, bas-relief ambiguity | [Notebook](hw5/photometric-stereo.ipynb) and the surface plots it links to. The notebook title says "HW6"; the assignment was Homework 5 |

## Running it

Python 3 (the notebooks were last run on 3.10) with `numpy`, `scipy`, `scikit-image`, `scikit-learn`, `matplotlib`, `pillow`, and `opencv-python`; hw4 also needs `torch` and `torchvision`.

The data is not in this repository. The code expects:

- **hw1:** scene images in `hw1/data/<class>/`, plus `train_files.txt`, `train_labels.txt`, `test_files.txt`, and `test_labels.txt` in `hw1/data/`. Create an empty `hw1/temp/`, then run from `hw1/code/`. `main.py` only evaluates by default, so first uncomment the calls that build the dictionary (Q1.2) and the recognition system (Q2.1-2.4).
- **hw2:** `hw2/data/` with `cv_cover.jpg`, `cv_desk.png`, `hp_cover.jpg`, and your own panorama pair (`pano_left_desk.jpg`, `pano_right_desk.jpg`).
- **hw3:** the course data unpacked to `hw3/data/`.
- **hw4:** `hw4/data/nist36_{train,valid,test}.mat`, `hw4/car_frames_simple/*.jpg`, `hw4/content/images/*.jpg`, and any street photo as `hw4/example.png`. The Q3.1 cells write `content/q3_weights.pickle`, which Q5 uses.
- **hw5:** `input_1.tif` to `input_7.tif` and `sources.npy` in `/content/data/` (the Colab path; change `data_dir` to run elsewhere).

The notebooks still contain the original download cells, but those links belong to course staff and may no longer work.

## Not included

- **Assignment handouts and the blank hw3 starter notebook:** course property.
- **Datasets and input images:** the hw1 images are a course subset of the [SUN database](http://groups.csail.mit.edu/vision/SUN/); the other inputs were distributed by the course. The stock photo used in hw4 was also left out. Some inputs remain visible inside reports and notebook outputs.
- **Generated files:** the hw1 dictionary and trained system, hw4 weights, and HTML/PDF exports of the notebooks.
- **Full-resolution images:** pictures embedded in the hw2 and hw4 notebooks were downsized or recompressed to keep the files small, and the computer screens in my hw2 desk photos were blurred.
