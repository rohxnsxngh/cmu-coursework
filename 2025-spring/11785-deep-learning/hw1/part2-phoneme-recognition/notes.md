# HW1P2 Speech Recognition Model Documentation

> My original write-up, lightly edited. Figures are as I wrote them at the time; the logged metrics are in [wandb-runs.csv](wandb-runs.csv).

## Running the Code

The code is implemented in a Jupyter notebook (`phoneme-recognition.ipynb`). To run:

1. Upload the notebook to a Kaggle environment with GPU access
2. Make sure the following datasets are available:
   - 11785-spring-25-hw-1-p-2/11785-s25-hw1p2
   - model-checkpoint (for resuming training)
3. Run all cells in sequence

## Model Architecture

The model uses a deep feed-forward neural network for frame-level phoneme recognition:

- Input layer: (context_size * 2 + 1) * 28 features
- Hidden layers:
  - Linear(input_size, 1024) + BatchNorm + GELU + Dropout(0.25)
  - Linear(1024, 4096) + BatchNorm + GELU + Dropout(0.25)  
  - Linear(4096, 2048) + BatchNorm + GELU + Dropout(0.25)
  - Linear(2048, 1024) + BatchNorm + GELU + Dropout(0.25)
- Output layer: Linear(1024, num_phonemes)

## Hyperparameters

Best performing configuration:
- Context size: 64 frames
- Batch size: 512
- Learning rate: 1e-7
- Weight decay: 0.05
- Dropout: 0.25
- Optimizer: AdamW
- Scheduler: StepLR (step_size=70, gamma=0.5)
- Weight initialization: Kaiming Normal
- Epochs: 172

## Data Processing & Augmentation

- Applied cepstral mean normalization
- Context padding using zero-padding
- Data augmentations:
  - Frequency masking (mask_param=4)
  - Time masking (mask_param=8)
  - Applied with 70% probability

## Training Details

- Mixed precision training with AMP for improved performance
- Checkpoint saving for best validation accuracy
- Early stopping based on validation metrics
- Cross-entropy loss function
- Trained on NVIDIA Tesla T4 GPU

## Architecture Evolution & Ablation Studies

The exported run log is in [wandb-runs.csv](wandb-runs.csv).

### Network Architecture Exploration

I experimented with several architectural patterns:

1. Pyramid Structure
   - Gradually decreasing layer sizes (4096 -> 2048 -> 1024)
   - Found to be less effective due to information bottleneck

2. Inverse Pyramid
   - Gradually increasing layer sizes (1024 -> 2048 -> 4096)
   - Showed promise but suffered from overfitting

3. Cylinder Structure
   - Constant width layers (2048 throughout)
   - Good baseline but lacked model capacity

4. Diamond Structure (Final Choice)
   - Expanding then contracting (1024 -> 4096 -> 2048 -> 1024)
   - Best performance due to:
     - Initial expansion captures complex patterns
     - Middle bottleneck forces feature compression
     - Final contraction reduces overfitting
     - Better gradient flow through skip-like connections

### Key Ablation Findings

1. Context Window Size
   - Tested: 16, 25, 32, 48, 64 frames
   - Larger contexts (64) captured more temporal dependencies
   - Diminishing returns beyond 64 frames
   - Trade-off between computation and accuracy

2. Augmentation Strategies
   - FreqMask alone: 2% improvement
   - TimeMask alone: 1.5% improvement
   - Combined: 3.5% improvement
   - Optimal parameters found through grid search:
     - freq_mask_param = 4
     - time_mask_param = 8

3. Learning Rate Evolution
   - Started with 1e-3: unstable training
   - Tried 1e-5: slow convergence
   - Final 1e-7: optimal balance
   - StepLR scheduler crucial for stability

4. Initialization & Normalization
   - Xavier initialization: slower convergence
   - Kaiming normal: faster and more stable
   - BatchNorm crucial for deep architecture
   - Dropout (0.25) prevented overfitting

### Failed Experiments & Learnings

1. Residual Connections
   - Tried skip connections between layers
   - Increased model complexity without clear benefits
   - Removed for simplicity

2. Layer Sizes
   - Tested larger layers (8192 nodes)
   - Hit parameter budget too quickly
   - Smaller, well-structured layers more effective

3. Advanced Schedulers
   - Tried CosineAnnealing: too aggressive
   - ReduceLROnPlateau: less predictable
   - Simple StepLR provided best stability

4. Activation Functions
   - ReLU: baseline performance
   - LeakyReLU: minimal improvement
   - GELU: best results, especially with batch norm

## Additional Notes

The model architecture and training pipeline have been carefully designed to stay within the 20 million parameter limit while maximizing performance on the phoneme recognition task.

### Performance Ceiling and Future Improvements

While the current model achieves a solid 86% accuracy, I believe there's potential to push past 87% with better learning rate management. The main limitation I encountered was with the ReduceLROnPlateau scheduler:

1. Current Implementation:
   - Using StepLR with fixed steps (50 epochs, gamma=0.5)
   - Predictable but potentially suboptimal learning rate decay
   - Limited ability to respond to training dynamics

2. ReduceLROnPlateau Challenges:
   - Initial experiments showed promising but inconsistent results
   - Difficult to tune patience and factor parameters
   - Training would sometimes stall or learning rate would decay too aggressively
   - Validation loss plateaus weren't always indicative of needing LR adjustment

3. Potential Solutions:
   - More extensive hyperparameter search for ReduceLROnPlateau
   - Custom scheduling based on both loss and accuracy metrics
   - Implementing a validation-based early stopping mechanism
   - Gradient tracking to inform learning rate adjustments

The current model's performance might be hitting a local optimum due to the rigid learning rate schedule. A more adaptive approach could potentially help explore better parameter spaces and break through the current accuracy ceiling. These are things I would try if I had more time and more compute power and resources.
