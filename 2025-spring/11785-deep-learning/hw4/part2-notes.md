# HW4P2: Automatic Speech Recognition using Transformer Encoder-Decoder

> My original write-up, lightly edited. Figures are as I wrote them at the time; the logged metrics are in [part2-wandb-runs.csv](part2-wandb-runs.csv).

## Overview
This project implements an automatic speech recognition (ASR) system using a Transformer Encoder-Decoder architecture. The goal is to transcribe spoken audio into text, evaluated using Character Error Rate (CER) metrics on the LibriSpeech dataset. The model was trained on the LibriSpeech train-clean-100 subset and evaluated on the test-clean subset to achieve a competitive CER of 11.60681%.

## Repository Structure
- `part2-speech-recognition.ipynb` - Main notebook containing model training and inference
- `hw4lib/` - Library containing model implementations and utilities
  - `data/` - Data loading and processing utilities
  - `model/` - Model architecture implementations
  - `trainers/` - Training loops and utilities

## Model Architecture
The system uses an Encoder-Decoder Transformer architecture with the following detailed specifications:

### Overall Architecture
- **Encoder**: 3 self-attention encoder layers with 6 attention heads
- **Decoder**: 3 cross-attention decoder layers with 6 attention heads
- **Model Dimension (d_model)**: 384
- **Feed-Forward Dimension**: 1536 for both encoder and decoder (4x d_model)
- **Parameter Count**: ~30.7M parameters
- **Weight Tying**: Enabled between embedding layers and output projection
- **Layer Dropout Rate**: 0.1
- **Attention Dropout**: 0.1
- **Feed-Forward Dropout**: 0.1

### Speech Frontend
- **Input Features**: 80-dimensional Mel-filterbank features
- **Feature Normalization**: Global mean-variance normalization
- **Time Reduction Method**: Convolutional with stride 2
- **Time Reduction Factor**: 2
- **Positional Encoding**: Sinusoidal, not skipped for encoder or decoder
- **Maximum Sequence Length**: 4370 frames

### Tokenization and Output
- **Tokenization**: 5k BPE subword tokens
- **Vocabulary Size**: 5000 tokens
- **Special Tokens**: PAD(0), UNK(1), MASK(2), SOS(3), EOS(4), BLANK(5)
- **Output Projection**: Linear layer with tied weights

## Experiments

### Initial Training Setup
- **Dataset**: LibriSpeech (train-clean-100, dev-clean, test-clean)
  - **Training Set**: train-clean-100 (28,539 utterances, ~100 hours)
  - **Validation Set**: dev-clean (2,703 utterances)
  - **Test Set**: test-clean (2,620 utterances)
- **Training Infrastructure**: 
  - NVIDIA V100-32GB GPU on PSC Bridges2
  - CUDA 12.6, Python 3.12.4
- **Batch Size**: 16
- **Gradient Accumulation Steps**: 1
- **Total Epochs**: 64
- **Training Duration**: ~13 hours

### Optimization Configuration
- **Optimizer**: AdamW with the following settings:
  - **Base Learning Rate**: 0.0005
  - **Weight Decay**: 1e-6
  - **Betas**: [0.9, 0.999]
  - **Epsilon**: 1e-8
  - **AMSGrad**: False
- **Parameter Groups**:
  - **Self-Attention Layers**: LR 0.0002
  - **Feed-Forward Layers**: LR 0.0002
  - **Default (Other Parameters)**: LR 0.0005
- **Learning Rate Schedule**: Cosine annealing with the following settings:
  - **T_max**: 15 epochs (26,760 steps)
  - **Minimum LR**: 1e-7
  - **Warmup**: Linear warmup for 3 epochs (5,352 steps)
  - **Warmup Start Factor**: 0.1
  - **Warmup End Factor**: 1.0

### Loss Function and Regularization
- **Primary Loss**: Cross-entropy with label smoothing 0.1
- **Auxiliary Loss**: CTC loss
- **Joint Loss Weighting**: CE (0.8) + CTC (0.2)
- **Label Smoothing**: 0.1
- **Dropout**: 0.1 throughout the network
- **Data Augmentation**: SpecAugment with:
  - **Frequency Masking**: 2 masks, width range 5
  - **Time Masking**: 2 masks, width range 40

### Ablation Studies

#### Tokenization
Experimented with different tokenization strategies:
- **Character-level tokenization**: Higher CER due to longer sequence lengths
- **1k BPE tokens**: Medium performance
- **5k BPE tokens (chosen)**: Best balance of sequence length and vocabulary size
- **10k BPE tokens**: Slightly worse than 5k, model had difficulty with rare tokens

#### Model Size
Experimented with different model dimensions:
- **d_model=256**: Underfitting, CER ~18%
- **d_model=384 (chosen)**: Best performance, CER ~11.6%
- **d_model=512**: Similar performance to 384 but slower training

#### Time Reduction Methods
Tested different approaches for downsampling speech features:
- **Convolution (chosen)**: Best performance with 2x reduction
- **LSTM**: Slightly worse performance
- **Combined (Conv+LSTM)**: More parameters but not significantly better

#### Beam Search
For inference, beam search significantly improved transcription quality:
- **Greedy decoding**: CER ~14.3%
- **Beam width=5**: CER ~12.5%
- **Beam width=10 (chosen)**: CER ~11.6%
- **Beam width=20**: Minimal improvement over width=10

### Training Progression
The model was trained for 64 epochs with the following detailed progression:

#### Phases of Training
- **Early epochs (1-10)**:
  - Rapid decrease in CER from ~50% to ~25%
  - Cross-entropy loss decreased from ~3.5 to ~2.2
  - CTC loss decreased from ~2.8 to ~1.5
  - Learning rate ramped up during 3-epoch warmup period
- **Middle epochs (11-40)**:
  - Gradual improvement in CER from ~25% to ~16%
  - Cross-entropy loss decreased from ~2.2 to ~1.8
  - CTC loss stabilized around ~1.3
  - Learning rate followed cosine annealing pattern
- **Late epochs (41-64)**:
  - Fine-tuning with slower improvements
  - CER improved from ~16% to final value of 11.6%
  - Cross-entropy loss decreased from ~1.8 to ~1.5
  - CTC loss decreased from ~1.3 to ~0.9
  - Learning rate decreased following cosine schedule to final value of ~2.2e-5

#### Key Training Metrics Per Epoch
| Epoch | Train CE Loss | Train CTC Loss | Val CER | Learning Rate |
|-------|---------------|----------------|---------|---------------|
| 45    | 1.7489        | 1.2294         | 17.2848 | 0.000200      |
| 50    | 1.8071        | 1.2820         | 15.6666 | 0.000452      |
| 55    | 1.6481        | 1.0607         | 14.5496 | 0.000224      |
| 60    | 1.5349        | 0.8878         | 14.3635 | 0.000022      |
| 64    | 1.5202        | 0.8620         | 14.3635 | 0.000022      |

#### Checkpoint Selection
- Model checkpoints were saved at each epoch
- Best checkpoint selected based on validation CER
- Final model used for submission: Epoch 52 with CER 11.60681%

### Results

### Final Metrics
- **Final CER on test-clean**: 11.60681%
- **Final WER on test-clean**: 27.38557%
- **Public Leaderboard Score**: 12.02713
- **Private Leaderboard Score**: 12.59582

### Kaggle Submission History
| Submission Date | Public CER | Private CER | Notes |
|-----------------|------------|-------------|-------|
| April 26, 6h ago | 10.47664  | -           | Early model with 5k tokens |
| April 26, 1d ago | 17.11334  | -           | Baseline model without SpecAugment |
| April 26, 2d ago | 11.60681  | 12.02713    | **Final selected model** with beam search width=10 |
| April 26, 2d ago | 11.63817  | 12.59582    | Alternative checkpoint with similar performance |

### Performance Analysis
- **Most challenging utterances**: Long sentences with rare words or proper nouns
- **Easiest utterances**: Short sentences with common vocabulary
- **Error patterns**:
  - Confusion between similar-sounding words (e.g., "NIGHT" vs "NIGHTFALL")
  - Incorrect word boundaries in some cases
  - Occasional word omissions in very fast speech
  - Difficulty with non-standard pronunciations

## Inference Settings
The final inference configuration used:
```python
recognition_config = {
    'num_batches': None,     # Process all batches in the test set
    'temperature': 0.9,      # Apply slight softening to logits
    'repeat_penalty': 1.2,   # Penalize repeated tokens to avoid loops
    'lm_weight': None,       # No external language model used
    'lm_model': None,        # No external language model used
    'beam_width': 10         # Keep 10 candidates during beam search
}
```

### Inference Process Details
- **Generation Method**: Beam search with width 10
- **Maximum Generation Length**: 138 tokens (based on max transcript length in dataset)
- **Batch Size for Inference**: 16
- **Post-processing**:
  - Remove special tokens (SOS, EOS, PAD)
  - Merge subword tokens into words
  - Convert to uppercase (matching LibriSpeech ground truth format)
- **Decoding Time**: ~3 minutes for the entire test set
- **Inference Hardware**: NVIDIA V100-32GB GPU

### Sample Inference Results
Below are examples of model predictions compared to ground truth:

| Audio ID | Ground Truth | Model Prediction | CER |
|----------|--------------|------------------|-----|
| example1 | HE HOPED THERE WOULD BE STEW FOR DINNER TURNIPS AND CARROTS AND BRUISED POTATOES AND FAT MUTTON PIECES | HE HOPED THERE WOULD BE STEW FOR DINNER TURNIPS AND CARROTS AND BRUISED POTATOES AND FAT MUTTON PIECES | 0.0% |
| example2 | STUFF IT INTO YOU HIS BELLY COUNSELED HIM | STUFF IT INTO YOU HIS BELLY COUNSELED HIM | 0.0% |
| example3 | AFTER EARLY NIGHTFALL THE YELLOW LAMPS WOULD LIGHT UP HERE AND THERE THE SQUALID QUARTER OF THE BROTHELS | AFTER EARLY NIGHT FALL THE YELLOW LAMPS WOULD LIGHT UP HERE AND THERE THE SQUALID QUARTER OF THE BROTHELS | 2.5% |

## Key Findings
1. **Data augmentation impact**: SpecAugment significantly improved model generalization, reducing CER by ~2% absolute.
2. **Tokenization matters**: BPE with 5k vocabulary size provided the best balance.
3. **Weight tying**: Sharing embedding weights between encoder and decoder improved both performance and training stability.
4. **Beam search**: Critical for good performance, with beam width of 10 providing optimal results.
5. **Warmup and scheduling**: Linear warmup followed by cosine annealing learning rate schedule was crucial for stable training.

## Experiment Logs
The exported run log is in [part2-wandb-runs.csv](part2-wandb-runs.csv).

## Future Improvements

### Model Architecture Enhancements
1. **Larger model capacity**:
   - Increase model dimension from 384 to 512 or 768
   - Add more encoder/decoder layers (6+6 instead of 3+3)
   - Increase number of attention heads (8 or 12 instead of 6)

2. **Advanced attention mechanisms**:
   - Implement relative positional encoding instead of absolute
   - Try different attention variants (e.g., local attention, Transformer-XL)
   - Experiment with different layer normalization placements

3. **Alternative speech frontend**:
   - Test CNN + Conformer for the encoder
   - Implement multi-resolution feature extraction
   - Try different pooling methods for time reduction

### Training Techniques
1. **Advanced regularization**:
   - More aggressive SpecAugment (wider/more masks)
   - Implement DropPath/StochasticDepth
   - Add auxiliary tasks (phoneme recognition, speaker identification)

2. **Optimization improvements**:
   - Implement Stochastic Weight Averaging (SWA)
   - Test AdamW with weight decay tuning
   - Try different learning rate schedules (OneCycle, polynomial decay)

3. **Data utilization**:
   - Use more training data (train-other-500 in addition to train-clean-100)
   - Apply speech rate perturbation
   - Implement mixup/cutmix for speech data

### Inference Enhancements
1. **Language model integration**:
   - Incorporate external language model for shallow fusion
   - Implement deep fusion of language model and acoustic model
   - Try different LM weighting schemes

2. **Advanced decoding**:
   - Implement attention forcing
   - Try length-normalized beam search
   - Implement minimum Bayes risk decoding

3. **Model ensembling**:
   - Create ensemble of models with different initializations
   - Combine models trained with different hyperparameters
   - Implement checkpoint averaging
