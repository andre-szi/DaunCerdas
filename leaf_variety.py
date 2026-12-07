"""Inference helpers for the optional fruit-leaf variety classifier."""

from pathlib import Path
from typing import Union

import numpy as np
import torch
from PIL import Image
from torch import nn
from torchvision import models, transforms


def load_model(checkpoint_path: Union[str, Path]):
    checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    class_names = checkpoint["class_names"]
    model = models.resnet18(weights=None)
    model.fc = nn.Linear(model.fc.in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    image_size = checkpoint["image_size"]
    preprocess = transforms.Compose(
        [
            transforms.Resize(256),
            transforms.CenterCrop(image_size),
            transforms.ToTensor(),
            transforms.Normalize(checkpoint["mean"], checkpoint["std"]),
        ]
    )
    return model, class_names, preprocess


def predict(image_bgr: np.ndarray, model, class_names, preprocess):
    image_rgb = image_bgr[:, :, ::-1].copy()
    image = Image.fromarray(image_rgb).convert("RGB")
    image_tensor = preprocess(image).unsqueeze(0)

    with torch.inference_mode():
        probabilities = torch.softmax(model(image_tensor), dim=1)[0]
    predicted_index = int(probabilities.argmax().item())
    return class_names[predicted_index], float(probabilities[predicted_index].item())
