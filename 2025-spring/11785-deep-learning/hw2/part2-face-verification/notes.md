# HW2P2: Face Verification System

> My original write-up, lightly edited. Figures are as I wrote them at the time; the logged metrics are in [wandb-runs.csv](wandb-runs.csv).

## Repository Contents
- `face-verification.ipynb`: final model (SE-ResNet style), saved without outputs
- `face-verification-baseline-run.ipynb`: early plain-CNN baseline run, with outputs
- `wandb-runs.csv`: exported W&B run log

## Dataset Structure
The code expects the following dataset structure in the Kaggle environment:
```
/kaggle/input/hw2p2-s25/
└── HW2p2_S25/
    ├── ver_data/
    ├── cls_data/
    │   ├── train/
    │   │   └── images/
    │   ├── dev/
    │   │   └── images/
    │   └── test/
    │       └── images/
    ├── val_pairs.txt
    └── test_pairs.txt
```

## Execution Instructions
1. Upload the notebook to Kaggle with the dataset mounted as specified above
2. Execute all cells sequentially 
3. The notebook includes clearly marked sections for:
   - Data loading and preprocessing
   - Model architecture definition
   - Training configuration
   - Evaluation procedures
   - Ablation studies

## Problem Description
This project addresses face verification using deep learning techniques:
1. **Classification Task**: Train a CNN model on 8,631 identity classes
2. **Embedding Generation**: Extract feature vectors representing facial characteristics
3. **Verification Task**: Compare embeddings to determine if two face images represent the same person

## Model Architecture Details
The implemented model uses a ResNet-inspired architecture with Squeeze-and-Excitation blocks:

```python
class Network(torch.nn.Module):
    def __init__(self, num_classes):
        super().__init__()
        
        # Feature extraction backbone with residual connections
        self.conv1 = torch.nn.Sequential(
            torch.nn.Conv2d(3, 64, kernel_size=3, stride=2, padding=1),
            torch.nn.BatchNorm2d(64),
            torch.nn.ReLU(inplace=True),
            torch.nn.MaxPool2d(kernel_size=2)
        )
        
        # First residual block
        self.res1 = torch.nn.Sequential(
            torch.nn.Conv2d(64, 128, kernel_size=3, stride=1, padding=1),
            torch.nn.BatchNorm2d(128),
            torch.nn.ReLU(inplace=True),
            torch.nn.Conv2d(128, 128, kernel_size=3, stride=1, padding=1),
            torch.nn.BatchNorm2d(128)
        )
        self.res1_shortcut = torch.nn.Conv2d(64, 128, kernel_size=1, stride=1)
        
        # Second residual block
        self.res2 = torch.nn.Sequential(
            torch.nn.Conv2d(128, 256, kernel_size=3, stride=2, padding=1),
            torch.nn.BatchNorm2d(256),
            torch.nn.ReLU(inplace=True),
            torch.nn.Conv2d(256, 256, kernel_size=3, stride=1, padding=1),
            torch.nn.BatchNorm2d(256)
        )
        self.res2_shortcut = torch.nn.Conv2d(128, 256, kernel_size=1, stride=2)
        
        # Third residual block with SE attention
        self.res3 = torch.nn.Sequential(
            torch.nn.Conv2d(256, 512, kernel_size=3, stride=2, padding=1),
            torch.nn.BatchNorm2d(512),
            torch.nn.ReLU(inplace=True),
            torch.nn.Conv2d(512, 512, kernel_size=3, stride=1, padding=1),
            torch.nn.BatchNorm2d(512)
        )
        self.res3_shortcut = torch.nn.Conv2d(256, 512, kernel_size=1, stride=2)
        
        # SE block for res3
        self.se = torch.nn.Sequential(
            torch.nn.AdaptiveAvgPool2d(1),
            torch.nn.Conv2d(512, 32, kernel_size=1),
            torch.nn.ReLU(inplace=True),
            torch.nn.Conv2d(32, 512, kernel_size=1),
            torch.nn.Sigmoid()
        )
        
        # Global pooling and final layers
        self.global_pool = torch.nn.AdaptiveAvgPool2d(1)
        self.dropout = torch.nn.Dropout(0.2)
        self.fc1 = torch.nn.Linear(512, 512)
        self.bn1 = torch.nn.BatchNorm1d(512)
        self.fc2 = torch.nn.Linear(512, num_classes)
```

### Architecture Highlights:
1. **Residual Connections**: Three residual blocks to improve gradient flow
2. **Squeeze-and-Excitation (SE) Module**: Channel attention mechanism in the third block
3. **Efficient Feature Extraction**: Progressive downsampling with stride-2 convolutions
4. **Low Dropout Rate (0.2)**: Carefully tuned to prevent overfitting while maintaining high accuracy
5. **512-Dimensional Embeddings**: Compact yet powerful facial feature representation

## Training Configuration
The best-performing model used the following hyperparameters:

| Parameter | Value | Notes |
|-----------|-------|-------|
| Epochs | 30 | Early stopping with patience=5 |
| Batch Size | 128 | After ablation studies comparing 32, 64, 128 |
| Learning Rate | 0.001 | With appropriate scheduling |
| Optimizer | AdamW | Weight decay=1e-5 |
| Data Augmentation | Enabled | See augmentation pipeline below |
| Number of Classes | 8631 | Full training dataset |
| Dropout Rate | 0.2 | Lower than typical to preserve features |

```python
config = {
    'batch_size': 128,
    'lr': 0.001,
    'epochs': 30,
    'num_classes': 8631,
    'cls_data_dir': "/kaggle/input/hw2p2-s25/HW2p2_S25/cls_data",
    'ver_data_dir': "/kaggle/input/hw2p2-s25/HW2p2_S25/ver_data",
    'val_pairs_file': "/kaggle/input/hw2p2-s25/HW2p2_S25/val_pairs.txt",
    'test_pairs_file': "/kaggle/input/hw2p2-s25/HW2p2_S25/test_pairs.txt",
    'checkpoint_dir': "/checkpoint",
    'augument': True  # Enable data augmentation
}
```

## Data Augmentation Pipeline
Applied during training to improve generalization:
- Random cropping (224×224)
- Horizontal flipping (p=0.5)
- Color jittering (brightness=0.2, contrast=0.2, saturation=0.2)
- Random rotation (±10°)
- Gaussian noise (mean=0, std=0.01)

## Comprehensive Ablation Studies
All experiments are documented in WandB with the following key findings:

### Learning Rate Impact
| Learning Rate | Train Accuracy | Valid Accuracy | Verification Accuracy | Notes |
|---------------|----------------|----------------|------------------------|-------|
| 0.00001 | 89.75% | 87.36% | 97.4% | Strong performance with balanced train/valid |
| 0.0001 | 92.81% | 84.38% | 94.4% | Higher train but lower valid accuracy |
| 0.000001 | 95.00% | 89.36% | 97.4% | **Best overall performance** |

### Training Duration (Epochs)
| Epochs | Train Accuracy | Valid Accuracy | Verification Accuracy | Notes |
|--------|----------------|----------------|------------------------|-------|
| 20 | 93.05% | 83.19% | 94.9% | Good results with shorter training |
| 30 | 89.75% | 87.36% | 97.4% | **Best verification accuracy** |
| 40 | 95.89% | 87.68% | 97.1% | Diminishing returns vs. 30 epochs |
| 50 | 95.35% | 89.60% | 97.5% | Slightly better but longer training time |
| 60 | 94.85% | 88.99% | 97.9% | Marginal improvement for significantly more computation |

### Batch Size Comparison
| Batch Size | Train Accuracy | Valid Accuracy | Verification Accuracy | Notes |
|------------|----------------|----------------|------------------------|-------|
| 64 | 87.73% | 76.24% | 95.1% | Decent performance, slower training |
| 128 | 95.00% | 89.36% | 97.4% | **Best balance of accuracy and training efficiency** |
| 256 | 95.70% | 82.52% | 94.3% | Higher train accuracy but signs of overfitting |

### Number of Classes
| Classes | Train Accuracy | Valid Accuracy | Verification Accuracy | Notes |
|---------|----------------|----------------|------------------------|-------|
| 1726 | 92.81% | 84.38% | 94.4% | Reduced dataset but still good performance |
| 8631 (full) | 95.00% | 89.36% | 97.4% | **Best overall performance with complete dataset** |

### Verification Performance Analysis
The best models consistently achieved verification accuracy above 97%, with several key observations:
- Models with balanced train/validation accuracy (less than 6% gap) tend to perform best on verification
- Training with the full dataset of 8631 classes produced superior verification results
- Learning rates around 10^-6 yielded the best verification performance
- Batch size of 128 provided the optimal balance of computational efficiency and model performance
- Longer training (30+ epochs) was beneficial but with diminishing returns beyond 30 epochs

## Additional Implementation Notes
- **Squeeze-and-Excitation (SE) Module**: Implemented channel attention that significantly improved feature quality
- **Feature Normalization**: Applied batch normalization to embeddings before verification
- **Efficient Forward Pass**: Combined classification and verification in a single network pass
- **Progressive Downsampling**: Used stride-2 convolutions for efficient spatial reduction
- **Separation of Classification and Verification Features**: Used fc1 output specifically for verification tasks
- **Low-Dimension Bottleneck**: Reduced SE block to 32 channels for efficiency
- **Adaptive Pooling**: Used adaptive pooling for flexibility with different input sizes
