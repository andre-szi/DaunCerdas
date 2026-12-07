"""Train a leaf-variety classifier from class folders in the local data directory."""

import argparse
import random
from pathlib import Path

import torch
from torch import nn
from torch.utils.data import DataLoader, Subset
from torchvision import models, transforms
from torchvision.datasets import ImageFolder


DATA_DIR = Path(__file__).parent / "data"
MODEL_PATH = Path(__file__).parent / "models" / "leaf_variety_resnet18.pth"
IMAGE_SIZE = 224
IMAGE_MEAN = (0.485, 0.456, 0.406)
IMAGE_STD = (0.229, 0.224, 0.225)


def build_splits(labels, validation_fraction, seed):
    class_indices = {}
    for index, label in enumerate(labels):
        class_indices.setdefault(label, []).append(index)

    rng = random.Random(seed)
    train_indices = []
    validation_indices = []
    for label, indices in class_indices.items():
        if len(indices) < 2:
            raise ValueError(f"Class {label!r} needs at least two images for a train/validation split.")
        rng.shuffle(indices)
        validation_count = max(1, round(len(indices) * validation_fraction))
        validation_count = min(validation_count, len(indices) - 1)
        validation_indices.extend(indices[:validation_count])
        train_indices.extend(indices[validation_count:])

    return train_indices, validation_indices


def evaluate(model, loader, loss_fn, device):
    model.eval()
    loss_total = 0.0
    correct = 0
    sample_count = 0

    with torch.inference_mode():
        for images, labels in loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            loss_total += loss_fn(outputs, labels).item() * labels.size(0)
            correct += (outputs.argmax(dim=1) == labels).sum().item()
            sample_count += labels.size(0)

    return loss_total / sample_count, correct / sample_count


def train(args):
    data_dir = args.data_dir.resolve()
    if not data_dir.is_dir():
        raise FileNotFoundError(f"Image dataset folder not found: {data_dir}")

    train_transform = transforms.Compose(
        [
            transforms.RandomResizedCrop(IMAGE_SIZE),
            transforms.RandomHorizontalFlip(),
            transforms.ToTensor(),
            transforms.Normalize(IMAGE_MEAN, IMAGE_STD),
        ]
    )
    validation_transform = transforms.Compose(
        [
            transforms.Resize(256),
            transforms.CenterCrop(IMAGE_SIZE),
            transforms.ToTensor(),
            transforms.Normalize(IMAGE_MEAN, IMAGE_STD),
        ]
    )
    train_dataset = ImageFolder(data_dir, transform=train_transform)
    validation_dataset = ImageFolder(data_dir, transform=validation_transform)
    class_names = train_dataset.classes
    if not train_dataset.samples:
        raise ValueError(f"No supported images found in class folders under {data_dir}")
    if train_dataset.classes != validation_dataset.classes:
        raise ValueError("Training and validation class folders do not match.")

    train_indices, validation_indices = build_splits(
        train_dataset.targets, args.validation_fraction, args.seed
    )
    print(
        f"Loaded {len(train_dataset)} images from {data_dir} across {len(class_names)} classes; "
        f"{len(train_indices)} train / {len(validation_indices)} validation."
    )
    train_loader = DataLoader(
        Subset(train_dataset, train_indices), batch_size=args.batch_size, shuffle=True
    )
    validation_loader = DataLoader(
        Subset(validation_dataset, validation_indices), batch_size=args.batch_size
    )

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    weights = models.ResNet18_Weights.DEFAULT if not args.no_pretrained else None
    model = models.resnet18(weights=weights)
    model.fc = nn.Linear(model.fc.in_features, len(class_names))
    model = model.to(device)

    loss_fn = nn.CrossEntropyLoss()
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.learning_rate)
    best_accuracy = -1.0

    for epoch in range(1, args.epochs + 1):
        model.train()
        loss_total = 0.0
        correct = 0
        sample_count = 0

        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = loss_fn(outputs, labels)
            loss.backward()
            optimizer.step()

            loss_total += loss.item() * labels.size(0)
            correct += (outputs.argmax(dim=1) == labels).sum().item()
            sample_count += labels.size(0)

        train_loss = loss_total / sample_count
        train_accuracy = correct / sample_count
        validation_loss, validation_accuracy = evaluate(
            model, validation_loader, loss_fn, device
        )
        print(
            f"Epoch {epoch}/{args.epochs} | "
            f"train loss {train_loss:.4f}, accuracy {train_accuracy:.1%} | "
            f"validation loss {validation_loss:.4f}, accuracy {validation_accuracy:.1%}"
        )

        if validation_accuracy > best_accuracy:
            best_accuracy = validation_accuracy
            args.output.parent.mkdir(parents=True, exist_ok=True)
            torch.save(
                {
                    "model_state_dict": model.state_dict(),
                    "class_names": class_names,
                    "image_size": IMAGE_SIZE,
                    "mean": IMAGE_MEAN,
                    "std": IMAGE_STD,
                    "validation_accuracy": best_accuracy,
                    "data_dir": str(data_dir),
                },
                args.output,
            )

    print(f"Best validation accuracy: {best_accuracy:.1%}")
    print(f"Saved model to {args.output}")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DATA_DIR)
    parser.add_argument("--output", type=Path, default=MODEL_PATH)
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--learning-rate", type=float, default=1e-4)
    parser.add_argument("--validation-fraction", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--no-pretrained",
        action="store_true",
        help="Train ResNet-18 from scratch instead of downloading pretrained weights.",
    )
    args = parser.parse_args()
    if args.epochs < 1 or args.batch_size < 1:
        parser.error("--epochs and --batch-size must be positive.")
    if not 0 < args.validation_fraction < 1:
        parser.error("--validation-fraction must be between 0 and 1.")
    return args


if __name__ == "__main__":
    train(parse_args())
