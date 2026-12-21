# Homework 3 Part 2: Automatic Speech Recognition (ASR)

> My original write-up, lightly edited. Figures are as I wrote them at the time; the logged metrics are in [wandb-runs.csv](wandb-runs.csv).

## Overview

This project implements an end-to-end Automatic Speech Recognition (ASR) system using a pyramidal bidirectional LSTM model. The system processes MFCC (Mel-frequency cepstral coefficients) features extracted from audio and outputs phoneme sequences.

## Architecture

The model architecture consists of three main components:

1. **Encoder**:
   - CNN layers for initial feature extraction (2 convolutional layers with batch normalization)
   - Bidirectional LSTM layers (2 layers) for sequential processing
   - Pyramidal BLSTM (2 layers) for downsampling and feature extraction 
   - Dropout applied between layers for regularization

2. **Decoder**:
   - MLP with multiple linear layers with ReLU activations
   - Dropout for regularization
   - Final linear layer and LogSoftmax to output phoneme probabilities

3. **CTC Loss**:
   - Connectionist Temporal Classification loss function for training
   - Blank index set to the index of blank phoneme

## Key Features

- **Data Augmentation**: Time and frequency masking for MFCCs
- **Pyramidal BiLSTM**: Reduces sequence length and increases feature dimension
- **Mixed Precision Training**: Using FP16 for faster training
- **CTC Beam Search Decoding**: For accurate phoneme prediction

## Hyperparameters

Best performing hyperparameters based on ablation studies:

- **Embedding Size**: 324
- **Batch Size**: 32
- **Learning Rate**: 0.001
- **Epochs**: 284 (maximum)
- **Encoder Dropout**: 0.2
- **LSTM Dropout**: 0.2
- **Decoder Dropout**: 0.2
- **Test Beam Width**: 10
- **Train Beam Width**: 3

## Training Details

The model was trained on the CMU phoneme dataset with the following approach:

- **Optimizer**: AdamW with weight decay 1e-5
- **Learning Rate Scheduler**: ReduceLROnPlateau with factor 0.5 and patience 2
- **Validation Metric**: Levenshtein distance between predicted and ground truth phoneme sequences
- **Early Stopping**: Based on validation Levenshtein distance
- **Best Validation Distance**: Approximately 12.8

## Data Processing

- MFCC features are normalized (zero mean, unit variance)
- Sequences are padded and packed for efficient LSTM processing
- Time and frequency masking applied for data augmentation

## How to Run the Code

1. The code is contained in the notebook `speech-to-phoneme.ipynb`
2. The notebook is designed to run in Kaggle with GPU support
3. To run locally, ensure you have the required dependencies:
   ```
   pip install torch torchaudio torchinfo python-Levenshtein wandb
   ```
4. Set the `config.yaml` parameters as needed
5. Execute the cells in order

## Ablation Studies

Multiple experiments were conducted to optimize the model architecture and hyperparameters:

1. **Embedding Size**: Tested values 64, 128, 256, and 324. Higher embedding sizes generally performed better, with 324 giving the best results.
2. **Dropout Rates**: Tested various combinations of encoder, LSTM, and decoder dropout. The combination of 0.2 for all three was optimal.
3. **Beam Width**: Higher beam width during testing (10) improved accuracy compared to narrower beams.
4. **Layer Configuration**: Tested different numbers of CNN and LSTM layers. The final architecture had 2 CNN layers and 2 pyramidal BLSTM layers.

## WandB Results

The exported run log is in [wandb-runs.csv](wandb-runs.csv).

Key observations from ablation studies:
- Larger embedding sizes consistently improved performance but required more GPU memory
- Dropout was crucial for preventing overfitting
- Learning rate of 0.001 with ReduceLROnPlateau scheduling worked best
- Data augmentation with time and frequency masking improved generalization

## Results

The final model achieved a validation Levenshtein distance of approximately 12.8, demonstrating effective phoneme recognition capabilities. The model successfully captures temporal dependencies in speech data and produces coherent phoneme sequences.
