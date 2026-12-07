from torchvision import transforms

from .settings import IMAGE_MEAN, IMAGE_SIZE, IMAGE_STD


def training_transform():
    return transforms.Compose(
        [
            transforms.RandomResizedCrop(IMAGE_SIZE),
            transforms.RandomHorizontalFlip(),
            transforms.ToTensor(),
            transforms.Normalize(IMAGE_MEAN, IMAGE_STD),
        ]
    )


def evaluation_transform(image_size=IMAGE_SIZE, mean=IMAGE_MEAN, std=IMAGE_STD):
    return transforms.Compose(
        [
            transforms.Resize(256),
            transforms.CenterCrop(image_size),
            transforms.ToTensor(),
            transforms.Normalize(mean, std),
        ]
    )
