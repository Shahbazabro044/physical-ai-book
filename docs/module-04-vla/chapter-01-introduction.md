---
sidebar_position: 1
title: Introduction to VLA Models
description: Understanding Vision-Language-Action models for robotics
keywords: [vla, multimodal, llm, robotics, embodied ai]
---

# Introduction to Vision-Language-Action Models

**Estimated Time**: 55 minutes | **Difficulty**: Advanced

## What are VLA Models?

Vision-Language-Action (VLA) models represent the cutting edge of embodied AI—systems that can see, understand natural language instructions, and execute physical actions in the real world.

### The Convergence

VLA models bring together three previously separate capabilities:

```mermaid
graph TD
    A[Vision Models] --> D[VLA Model]
    B[Language Models] --> D
    C[Action Models] --> D
    D --> E[See, Understand, Act]

    A --> A1[Image Understanding]
    A --> A2[Object Detection]
    B --> B1[Instruction Following]
    B --> B2[Reasoning]
    C --> C1[Motion Planning]
    C --> C2[Control]
```

## Why VLA for Robotics?

### Traditional Pipeline vs VLA

**Traditional Approach**:
```
Image → Perception → Planning → Control → Action
        (separate)  (separate)  (separate)
```

**VLA Approach**:
```
Image + Instruction → VLA Model → Action
        (end-to-end unified)
```

### Benefits

| Aspect | Traditional | VLA |
|--------|-------------|-----|
| Modularity | High (brittle) | Integrated |
| Generalization | Task-specific | Multi-task |
| Language Understanding | Limited | Native |
| Training Data | Expensive labels | Scalable |

## Key VLA Architectures

### RT-2 (Robotics Transformer 2)

Google's RT-2 treats robot actions as another language to be generated:

```mermaid
graph LR
    A[Image + Text] --> B[Vision-Language Model]
    B --> C[Action Tokens]
    C --> D[Robot Execution]
```

Key insight: **Actions are just another token type** in the vocabulary.

```python
# Conceptual RT-2 inference
def rt2_predict(image, instruction):
    # Encode image with ViT
    image_tokens = vit_encode(image)

    # Encode instruction
    text_tokens = tokenize(instruction)

    # Combine and generate
    combined = concat(image_tokens, text_tokens)

    # Generate action tokens
    action_tokens = transformer.generate(
        combined,
        max_tokens=7,  # [x, y, z, rx, ry, rz, gripper]
    )

    return decode_action(action_tokens)
```

### PaLM-E

PaLM-E integrates embodied sensing into a large language model:

- **562B parameters** combined model
- Processes images, state estimates, and text
- Generates plans and low-level actions
- Transfer across robots and tasks

### OpenVLA

Open-source VLA from Stanford/Berkeley/TRI:

```python
# OpenVLA example usage
from openvla import OpenVLA

model = OpenVLA.from_pretrained("openvla-7b")

# Predict action from observation and instruction
action = model.predict_action(
    image=camera_image,
    instruction="Pick up the red block and place it on the plate",
    proprioception=robot.get_joint_positions()
)

robot.execute(action)
```

## Architecture Deep Dive

### Vision Encoder

Modern VLAs use Vision Transformers (ViT) for image encoding:

```python
class VisionEncoder(nn.Module):
    def __init__(self, patch_size=14, dim=768):
        self.patch_embed = nn.Conv2d(
            3, dim,
            kernel_size=patch_size,
            stride=patch_size
        )
        self.transformer = TransformerEncoder(
            num_layers=12,
            dim=dim,
            heads=12
        )

    def forward(self, image):
        # [B, 3, 224, 224] -> [B, 256, 768]
        patches = self.patch_embed(image)
        patches = patches.flatten(2).transpose(1, 2)
        return self.transformer(patches)
```

### Action Head

Actions are typically discretized or predicted as continuous values:

```python
class ActionHead(nn.Module):
    def __init__(self, input_dim=768, action_dim=7):
        self.action_bins = 256  # Discretization
        self.heads = nn.ModuleList([
            nn.Linear(input_dim, self.action_bins)
            for _ in range(action_dim)
        ])

    def forward(self, features):
        # Predict action for each dimension
        actions = []
        for head in self.heads:
            logits = head(features)
            action = torch.argmax(logits, dim=-1)
            # Convert bin to continuous value
            action = (action / self.action_bins) * 2 - 1
            actions.append(action)
        return torch.stack(actions, dim=-1)
```

### Action Tokenization

RT-2 represents actions as text tokens:

```python
# Discretize continuous action to 256 bins
def action_to_tokens(action_vector):
    """
    action_vector: [7] - [x, y, z, rx, ry, rz, gripper]
    """
    tokens = []
    for value in action_vector:
        # Normalize to [0, 1]
        normalized = (value + 1) / 2
        # Discretize to bin
        bin_idx = int(normalized * 255)
        # Convert to token
        tokens.append(f"<action_{bin_idx}>")
    return tokens
```

## Training VLA Models

### Data Collection

VLA models require diverse robot demonstration data:

1. **Human teleoperation**: Operators control robots via interfaces
2. **Play data**: Unstructured exploration
3. **Simulation**: Synthetic demonstrations at scale

### Training Objective

Most VLAs use behavior cloning:

```python
def vla_loss(model, batch):
    images = batch['images']
    instructions = batch['instructions']
    target_actions = batch['actions']

    # Forward pass
    predicted_actions = model(images, instructions)

    # Action prediction loss
    loss = F.mse_loss(predicted_actions, target_actions)

    return loss
```

### Scaling Laws

VLA performance scales with:
- Model size (7B → 70B parameters)
- Dataset size (100K → 100M demonstrations)
- Dataset diversity (single robot → many robots)

## Challenges and Limitations

### Current Limitations

1. **Real-time performance**: Large models have high latency
2. **Safety**: End-to-end models are harder to verify
3. **Precision tasks**: Sub-millimeter accuracy is difficult
4. **Long-horizon reasoning**: Multi-step tasks remain challenging

### Research Directions

```mermaid
graph TD
    A[Current VLAs] --> B[Smaller/Faster Models]
    A --> C[Better Action Spaces]
    A --> D[Hierarchical Planning]
    A --> E[World Models]

    B --> F[Real-time Deployment]
    C --> F
    D --> G[Complex Tasks]
    E --> G
```

## Hands-On: Running OpenVLA

### Setup

```bash
# Clone repository
git clone https://github.com/openvla/openvla.git
cd openvla

# Install dependencies
pip install -e .

# Download model weights
python scripts/download_weights.py --model openvla-7b
```

### Inference Example

```python
import torch
from openvla import OpenVLA
from PIL import Image

# Load model
device = "cuda" if torch.cuda.is_available() else "cpu"
model = OpenVLA.from_pretrained("openvla-7b").to(device)

# Load observation
image = Image.open("robot_camera.png")

# Predict action
with torch.no_grad():
    action = model.predict_action(
        image=image,
        instruction="Move arm to the left",
        max_length=7
    )

print(f"Predicted action: {action}")
# Output: tensor([0.1, -0.3, 0.0, 0.0, 0.0, 0.0, 1.0])
#         [dx,   dy,   dz,  drx, dry, drz, gripper]
```

## Practice Exercise

**Task**: Given the OpenVLA setup above, write code to:
1. Capture an image from a simulated camera
2. Send the instruction "Pick up the blue cube"
3. Execute the predicted action on the robot

<details>
<summary>Solution Framework</summary>

```python
import time
from openvla import OpenVLA
from sim_env import SimulatedArm, Camera

# Initialize
model = OpenVLA.from_pretrained("openvla-7b")
robot = SimulatedArm()
camera = Camera()

instruction = "Pick up the blue cube"

# Control loop
while not task_complete():
    # Get observation
    image = camera.capture()

    # Predict action
    action = model.predict_action(
        image=image,
        instruction=instruction
    )

    # Execute
    robot.step(action)
    time.sleep(0.1)

print("Task completed!")
```

</details>

## Summary

In this chapter, you learned:
- ✅ What VLA models are and why they matter
- ✅ Key architectures: RT-2, PaLM-E, OpenVLA
- ✅ How vision, language, and action are unified
- ✅ Training approaches and scaling properties
- ✅ Current challenges and research directions

## Next Steps

In the next chapter, we'll implement a complete VLA-based manipulation system, from data collection to deployment.

---

**Curious about specific VLA models?** Ask the **AI chatbot** for comparisons and recommendations!
