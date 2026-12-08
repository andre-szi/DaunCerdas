import argparse
from pathlib import Path

import torch
from torch import nn

from .data import create_data_loaders
from .model import build_classifier
from .settings import (
    DEFAULT_DATA_DIR,
    DEFAULT_MODEL_PATH,
    IMAGE_MEAN,
    IMAGE_SIZE,
    IMAGE_STD,
)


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
    train_loader, validation_loader, class_names, data_dir = create_data_loaders(
        data_dir=args.data_dir,
        batch_size=args.batch_size,
        validation_fraction=args.validation_fraction,
        seed=args.seed,
    )
    train_count = len(train_loader.dataset)
    validation_count = len(validation_loader.dataset)
    print(
        f"Loaded {train_count + validation_count} images from {data_dir} "
        f"across {len(class_names)} classes; "
        f"{train_count} train / {validation_count} validation."
    )

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = build_classifier(len(class_names), pretrained=not args.no_pretrained).to(device)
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
    parser = argparse.ArgumentParser(description="Train the leaf-variety CNN.")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output", type=Path, default=DEFAULT_MODEL_PATH)
    parser.add_argument("--epochs", type=int, default=15)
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


def main():
    train(parse_args())
