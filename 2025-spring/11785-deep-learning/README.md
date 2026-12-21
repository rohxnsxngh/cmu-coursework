# 11-785 - Introduction to Deep Learning

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Spring 2025

## About

Four homeworks that each pair a from-scratch NumPy part (part 1) with a PyTorch part on a Kaggle-style dataset (part 2), plus a team project. The from-scratch parts build up a small library, `mytorch`, from linear layers to multi-head attention. The project trims PointNeXt into smaller variants for detecting people in LiDAR point clouds.

## Contents

| Folder | Topic | What is there |
| --- | --- | --- |
| [hw1/part1-mytorch](hw1/part1-mytorch) | MLPs from scratch | Linear, activations, batch norm, losses, SGD; bonus Adam, AdamW and dropout |
| [hw1/part1-autograd](hw1/part1-autograd) | Autograd engine (bonus) | Operation-recording engine with backward functions, layers and losses built on it |
| [hw1/part2-phoneme-recognition](hw1/part2-phoneme-recognition) | Frame-level phoneme classification | MLP notebook, [notes](hw1/part2-phoneme-recognition/notes.md), run log. Best logged validation accuracy 86.02% |
| [hw2/part1-cnn](hw2/part1-cnn) | CNNs from scratch | Conv1d/2d, transposed conv, pooling, resampling, scanning MLP, CNN model |
| [hw2/part2-face-verification](hw2/part2-face-verification) | Face classification and verification | Final notebook (no outputs), an early baseline run with outputs that did not train (50.9% verification), [notes](hw2/part2-face-verification/notes.md), run log. Best logged verification accuracy 97.9% |
| [hw3/part1-rnn-ctc](hw3/part1-rnn-ctc) | RNN, GRU and CTC from scratch | Cells, classifier and character predictor, CTC loss, greedy and beam search |
| [hw3/part2-speech-to-phoneme](hw3/part2-speech-to-phoneme) | Utterance to phoneme sequence | Pyramidal BiLSTM + CTC notebook (no outputs), [notes](hw3/part2-speech-to-phoneme/notes.md), run log. Lowest logged validation edit distance 4.73 |
| [hw4](hw4) | Transformers | `mytorch` attention and the shared `hw4lib` library used by both notebooks below |
| [hw4/part1-language-model.ipynb](hw4/part1-language-model.ipynb) | Causal transformer language model | Character-level model, test perplexity 3.43; sample attention maps and generations in [hw4/expts/test-lm](hw4/expts/test-lm) |
| [hw4/part2-speech-recognition.ipynb](hw4/part2-speech-recognition.ipynb) | Encoder-decoder speech recognition | Joint CE + CTC training, beam search, [notes](hw4/part2-notes.md), [run log](hw4/part2-wandb-runs.csv). Validation CER 14.36% at the last epoch |
| [project](project) | TinyPointNeXt (team project) | Report source, [tinypointnext.tex](project/tinypointnext.tex), and figures. A 4-block encoder uses 0.2591M parameters against 1.3638M for the baseline, at 93.86% accuracy against 92.67% |

The notebooks, class skeletons, docstrings, the `hw4lib` framework and its tokenizer files, and `hw4/requirements.txt` started from course handouts. That scaffolding belongs to the 11-785 course staff; my work is the implementations and experiments filled in on top.

## Running it

- **From-scratch parts:** Python 3 with `numpy` (and `scipy` for HW1 and HW2 activations). Run from inside each part's folder so `mytorch` and `models` import. HW2 modules import each other by bare name, so put `mytorch/`, `mytorch/nn/` and `models/` on `PYTHONPATH`.
- **Part 2 notebooks:** `torch`, `torchaudio`, `torchvision`, `torchinfo`, `torchsummary`, `torchsummaryX`, `pyyaml`, `scikit-learn`, `scipy`, `pandas`, `matplotlib`, `tqdm`, `wandb`, `kaggle`, `pytorch_metric_learning`, `python-Levenshtein`. They were written for Kaggle GPUs.
- **HW4:** install [hw4/requirements.txt](hw4/requirements.txt) and start the notebooks from `hw4/`. Each one writes its own `config.yaml`. Skip the setup cells, which are for the original cluster, and the `tests.*` cells.
- **Credentials:** set your own values where you see `YOUR_WANDB_API_KEY`, `YOUR_KAGGLE_USERNAME` and `YOUR_KAGGLE_API_KEY`.
- **Data:** supply it yourself and update the paths. HW1-HW3 use the course's Kaggle competition data (`11785-spring-25-hw-1-p-2`, `11785-hw-2-p-2-face-verification-spring-2025` and `11785-s25-hw3p2`), which may not be open to the public. HW4 uses [s25-hw4-data](https://www.kaggle.com/datasets/cmu11785/s25-hw4-data).

## Not included

- Assignment writeups, starter notebooks, sandbox scripts, autograders, tests, reference results and quiz answers: they belong to the course. See the [course site](https://deeplearning.cs.cmu.edu/).
- Datasets, checkpoints and submission files. Dataset face images were also removed from the HW2 baseline notebook's outputs.
- The `MLP` model in the HW1 autograd bonus, which I never completed, and an earlier version of the HW1 part 2 notebook.
- Attention maps and generated text from intermediate HW4 part 1 epochs.
- Project code, data and compiled PDFs. The PDFs carry teammates' contact details; compile `tinypointnext.tex` with `IEEEtran` instead. The method builds on [PointNeXt](https://github.com/guochengqian/PointNeXt) and [Dynablox](https://github.com/ethz-asl/dynablox).
