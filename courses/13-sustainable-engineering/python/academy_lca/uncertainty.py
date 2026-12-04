"""Data-quality labels. A label is not a pedigree score from a database."""

from __future__ import annotations

QUALITIES = ("measured", "epd", "generic", "synthetic")


def require_known(label: str) -> str:
    if label not in QUALITIES:
        raise ValueError(f"unknown data-quality label: {label}")
    return label
