import torch
import numpy as np
import matplotlib.pyplot as plt
from torchvision import models, transforms
from PIL import Image
import torch.nn.functional as F

# Load the same AlexNet model
model = models.alexnet(weights=models.AlexNet_Weights.IMAGENET1K_V1).eval()

# Load the stop sign image
stop_image = Image.open('input_images/stop.jpg')

# Preprocess for AlexNet (same as ImageNet preprocessing)
preprocess = transforms.Compose([
    transforms.Resize((256, 256)),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

input_tensor = preprocess(stop_image).unsqueeze(0)
input_tensor.requires_grad_(True)

# Forward pass
output = model(input_tensor)
predicted_class = torch.argmax(output, dim=1).item()

# Get gradients for saliency map
model.zero_grad()
output[0, predicted_class].backward()

# Create saliency map
gradients = input_tensor.grad.data.squeeze().abs()
saliency_map = torch.max(gradients, dim=0)[0].numpy()

# Create visualization
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Resize original image for display
display_image = stop_image.resize((224, 224))

# Original image
axes[0].imshow(display_image)
axes[0].set_title('Original Stop Sign')
axes[0].axis('off')

# Saliency map
im1 = axes[1].imshow(saliency_map, cmap='hot', interpolation='nearest')
axes[1].set_title('Saliency Map (AlexNet Layer 10)')
axes[1].axis('off')
plt.colorbar(im1, ax=axes[1], fraction=0.046, pad=0.04)

# Overlay
axes[2].imshow(display_image)
axes[2].imshow(saliency_map, cmap='hot', alpha=0.4, interpolation='nearest')
axes[2].set_title(f'Saliency Overlay\n(Predicted: class {predicted_class})')
axes[2].axis('off')

plt.tight_layout()
plt.savefig('2c_alexnet_saliency_map.png', dpi=150, bbox_inches='tight')
plt.show()

# Print prediction info
confidence = F.softmax(output, dim=1)[0, predicted_class].item()
print(f"AlexNet prediction: class {predicted_class}")
print(f"Confidence: {confidence:.4f}")
print("Saliency map shows which pixels most influence the prediction")