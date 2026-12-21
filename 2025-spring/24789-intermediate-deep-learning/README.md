# 24-789 - Intermediate Deep Learning

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Spring 2025

## About

A continuation of [24-788](../24788-intro-deep-learning/README.md), with homework numbering carrying on from it. The notebooks cover the main generative model families (VAE, GAN, diffusion), then transformers, self-supervised learning and working with pretrained language models.

## Contents

| Folder | Topic | What is there |
| --- | --- | --- |
| [hw7](hw7/) | Variational autoencoder generating airfoils | Notebook with KL derivation, configs |
| [hw8](hw8/) | GAN generating airfoils | Notebook with written answers, generator/discriminator/training configs |
| [hw9](hw9/) | Diffusion model on MNIST | Notebook with generated samples and the reverse-diffusion figure, configs |
| [hw10](hw10/) | Attention in NumPy; decoder-only transformer for the 1D Burgers equation | Notebook, configs |
| [hw11](hw11/) | Contrastive pre-training (NT-Xent, Barlow Twins losses) on CIFAR-10 | Notebook; linear classifier reaches 58.5% test accuracy |
| [hw12](hw12/) | Retrieval-augmented generation with Gemma, plus parameter-efficient tuning of BLOOMZ-560m | Colab notebook with outputs |

The notebooks mix my work with course scaffolding. The problem text, figures, helper cells and the `hwN_utils.py` modules (plotting, data loading, sanity checks) were written by the course staff.

## Running it

Python 3 with `torch`, `torchvision`, `numpy`, `matplotlib`, `tqdm`, `pyyaml`; `h5py` for hw10; `pandas`, `transformers`, `sentence-transformers`, `peft`, `datasets`, `huggingface_hub`, `gdown` for hw12. Run each notebook from its own folder.

MNIST (hw9) and CIFAR-10 (hw11) download through `torchvision`. Supply the rest yourself:

- hw7, hw8: `data/airfoils.zip`, airfoil coordinate files (source collection: [UIUC Airfoil Coordinates Database](https://m-selig.ae.illinois.edu/ads/coord_database.html))
- hw10: `data/Train_Burgers_v1e-2_N1792_T1_tr50_X1_xr128.hdf5`, a course-provided Burgers equation dataset
- hw12: written for Google Colab with a GPU and Google Drive. `YOUR_HF_DATASET_REPO` stands in for the staff-hosted repository that held the Gemma weights and `text_chunks_and_embeddings_df.csv` (textbook passages with embeddings).

## Not included

- Midterm exam and my answers to it: exam material is not published.
- Datasets listed above.
- hw10 trained weights (`state_dict.pt`, about 13 MB). The last cell of that notebook loads this file, so train first.
- PDF/HTML exports of the notebooks and the blank hw12 starter notebook.
