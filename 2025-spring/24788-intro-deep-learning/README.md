# 24-788 - Introduction to Deep Learning

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Spring 2025

## About

Weekly PyTorch and NumPy notebooks that build up from hand-set perceptrons to convolutional, graph and recurrent networks. Most weeks pair a from-scratch implementation of one operator with training a small model on an engineering or vision dataset.

## Contents

| Folder | Topic | What is there |
| --- | --- | --- |
| [hw1](hw1/) | Perceptrons as logic gates | Notebook; config and weights for the AND, OR, XOR and XNOR networks |
| [hw2](hw2/) | MLP regression on airfoil self-noise | Notebook, model/training configs, trained weights |
| [hw3](hw3/) | 2D convolution and average pooling in NumPy | Notebook (padding, stride, dilation) |
| [hw4](hw4/) | Convolutional ResNet on CIFAR-10 | Notebook, configs, experiment table and one saved run in `results/`; best logged test accuracy 82.61% |
| [hw5](hw5/) | Graph convolution operator and a GNN for molecular solubility | Notebook, configs, trained weights |
| [hw6](hw6/) | LSTM cell in NumPy and a stacked LSTM for fluid-flow prediction | Notebook, configs, trained weights |

The notebooks mix my work with course scaffolding. The problem text, figures, helper cells and the `hwN_utils.py` modules (plotting, training helpers, sanity checks) were written by the course staff.

## Running it

Python 3 with `torch`, `torchvision`, `numpy`, `pandas`, `openpyxl`, `matplotlib`, `tqdm`, `pyyaml`; `torch_geometric` for hw5; `ipywidgets` and `ipympl` for the interactive figures in hw3 and hw6. Run each notebook from its own folder.

CIFAR-10 (hw4) downloads through `torchvision`. The other datasets were handed out by the course and must be supplied at these paths:

- hw2: `data/train.npy`, `data/val.npy` (based on the [UCI Airfoil Self-Noise](https://archive.ics.uci.edu/dataset/291/airfoil+self+noise) data; the course split is not reproduced here)
- hw5: `data/train.npy` (molecular graphs with log-solubility labels)
- hw6: `data/p_train.npy`, `data/u_train.npy` (flow parameters and velocity trajectories)

## Not included

- Midterm exam and my answers to it: exam material is not published.
- Course datasets listed above.
- PDF/HTML exports of the notebooks, submission zips, and an earlier draft of hw4. The hw4 results folder holds one saved run; the experiment table also lists a second run whose files were not kept.
