import random
from pathlib import Path

from torch.utils.data import DataLoader, Subset
from torchvision.datasets import ImageFolder

from .preprocessing import evaluation_transform, training_transform
from .settings import DEFAULT_DATA_DIR


def build_splits(labels, validation_fraction, seed):
    class_indices = {}
    for index, label in enumerate(labels):
        class_indices.setdefault(label, []).append(index)

    rng = random.Random(seed)
    train_indices = []
    validation_indices = []
    for label, indices in class_indices.items():
        if len(indices) < 2:
            raise ValueError(
                f"Class {label!r} needs at least two images for a train/validation split."
            )
        rng.shuffle(indices)
        validation_count = max(1, round(len(indices) * validation_fraction))
        validation_count = min(validation_count, len(indices) - 1)
        validation_indices.extend(indices[:validation_count])
        train_indices.extend(indices[validation_count:])

    return train_indices, validation_indices


def create_data_loaders(data_dir=DEFAULT_DATA_DIR, batch_size=16, validation_fraction=0.2, seed=42):
    data_dir = Path(data_dir).resolve()
    if not data_dir.is_dir():
        raise FileNotFoundError(f"Image dataset folder not found: {data_dir}")

    train_dataset = ImageFolder(data_dir, transform=training_transform())
    validation_dataset = ImageFolder(data_dir, transform=evaluation_transform())
    if not train_dataset.samples:
        raise ValueError(f"No supported images found in class folders under {data_dir}")
    if train_dataset.classes != validation_dataset.classes:
        raise ValueError("Training and validation class folders do not match.")

    train_indices, validation_indices = build_splits(
        train_dataset.targets, validation_fraction, seed
    )
    train_loader = DataLoader(
        Subset(train_dataset, train_indices), batch_size=batch_size, shuffle=True
    )
    validation_loader = DataLoader(
        Subset(validation_dataset, validation_indices), batch_size=batch_size
    )
    return train_loader, validation_loader, train_dataset.classes, data_dir
