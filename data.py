"""Compatibility entry point for model training: run ``python data.py``."""

from leaf_model.data import build_splits
from leaf_model.training import main


if __name__ == "__main__":
    main()
