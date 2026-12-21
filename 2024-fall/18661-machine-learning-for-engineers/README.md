# 18-661 - Introduction to Machine Learning for Engineers

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Fall 2024

## About

A graduate introduction to machine learning that pairs derivations with small implementations. The seven homeworks move from probability and regression through SVMs, trees and neural networks to clustering, PCA and basic reinforcement learning.

## Contents

| Folder | Topic | What is there |
| --- | --- | --- |
| [hw1](hw1/) | Probability, linear algebra, matrix calculus, MLE/MAP | Written solutions; `lighthouse.ipynb` (Bayesian estimate of a lighthouse position) |
| [hw2](hw2/) | Linear, ridge and non-linear regression, Naive Bayes | Written solutions; `ridge-regression.py`, `nonlinear-regression.py`; result plots |
| [hw3](hw3/) | Naive Bayes, logistic regression, SVM | Written solutions; `svm.ipynb` (soft-margin SVM solved with cvxpy) |
| [hw4](hw4/) | SVM duality, nearest neighbors, decision trees, AdaBoost | Written solutions |
| [hw5](hw5/) | Perceptrons, neural networks | Written solutions; `npnn/` (NumPy neural network for MNIST) with `main.py`; plots and SGD training log |
| [hw6](hw6/) | PCA, k-means, online k-means, Gaussian mixtures | Written solutions |
| [hw7](hw7/) | Gridworld, bandits, eigenfaces, value iteration, SARSA | Written solutions; `pca.py`, `VI_SARSA.py`; eigenface plots |
| [midterm-notes](midterm-notes/) | Midterm revision | My formula sheet (LaTeX source) |

Selected results:

- hw3 SVM on UCI Heart Disease: best test accuracy 85.54% (C = 0.003).
- hw5 network on MNIST: validation accuracy 97.9% in the last epoch of the saved SGD run (learning rate 0.1).

Assignment scaffolding belongs to the course staff. This covers the notebook prompts in hw1 and hw3, the script skeletons in hw7, and the hw5 `npnn` package structure and docstrings; `npnn/base.py` and `npnn/dataset.py` are entirely course-provided and are kept only so the code imports. My work in hw5 is the forward/backward passes, training loop, optimizers and experiments.

## Running it

Python 3 with `numpy`, `pandas`, `matplotlib`, `scipy`, `scikit-learn`, `tqdm`, `cvxpy` (with the ECOS solver), `ucimlrepo` and an older `gym` release (hw7 uses the pre-0.26 `reset`/`step` API).

Run scripts from inside their own folder after supplying the data:

| Code | Needs |
| --- | --- |
| `hw1/lighthouse.ipynb` | Nothing; it generates its own samples |
| `hw2/ridge-regression.py` | `hw2/winequality_small.csv`: a small white-wine sample of [UCI Wine Quality](https://archive.ics.uci.edu/dataset/186/wine+quality) with an added `type` column and a `quality` target |
| `hw2/nonlinear-regression.py` | `hw2/nonlinear-regression-data.csv`: course data with columns `X` and `Noisy_y` |
| `hw3/svm.ipynb` | Nothing; it downloads [UCI Heart Disease](https://archive.ics.uci.edu/dataset/45/heart+disease) |
| `hw5/main.py` | `hw5/mnist.npz` (and `hw5/mnist_test.npz` for `--save_pred`): [MNIST](http://yann.lecun.com/exdb/mnist/) as arrays named `image` and `label` |
| `hw7/pca.py` | `hw7/face_data.mat`: course data with 50x50 face images under `image`, `personID`, `subsetID` |
| `hw7/VI_SARSA.py` | The course's `lib/` package (`common_utils`, `regEnvs`), which defines the deterministic FrozenLake environments; without it the script does not run |

`midterm-formula-sheet.tex` needs a `src/default.tex` style file that is not in this repository.

## Not included

- Homework handouts, instructor solutions, past exams and exam solutions, and practice problems: these belong to the course staff.
- Datasets, saved test predictions, and PDF or notebook exports that duplicated the files here.
- Classmates' names: the acknowledgement lines in the hw1 and hw3 PDFs, which credited classmates I discussed the problems with, were redacted for their privacy.
- Third-party references:
  - K. B. Petersen and M. S. Pedersen, [*The Matrix Cookbook*](https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf), 2012.
  - G. Thomas, [*Mathematics for Machine Learning*](https://gwthomas.github.io/docs/math4ml.pdf), UC Berkeley, 2018.
  - S. Roweis, *Matrix Identities*, 1999.
