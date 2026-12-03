"""Synthetic stress-strain rows. These rows are generated, not measured."""

from __future__ import annotations

import csv
from pathlib import Path

from .parameters import NiTiParams
from .superelastic import stress_history


def synthetic_rows(seed: int = 11) -> list[dict[str, float]]:
    import random

    params = NiTiParams()
    strain = []
    for i in range(121):
        phase = i / 120.0
        strain.append(0.04 * math_sin(phase))
    stress, fractions, _ = stress_history(strain, params)
    rng = random.Random(seed)
    rows = []
    for eps, sigma, zed in zip(strain, stress, fractions):
        noise = rng.uniform(-2.0, 2.0)
        rows.append(
            {
                "strain": eps,
                "stress_MPa": sigma,
                "observed_MPa": sigma + noise,
                "martensite": zed,
            }
        )
    return rows


def math_sin(phase: float) -> float:
    import math

    return math.sin(2.0 * math.pi * phase)


def write_dataset(path: Path, rows: list[dict[str, float]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        writer = csv.DictWriter(handle, fieldnames=["strain", "stress_MPa", "observed_MPa", "martensite"])
        writer.writeheader()
        for row in rows:
            writer.writerow({key: f"{row[key]:.10g}" for key in writer.fieldnames})


def read_dataset(path: Path) -> list[dict[str, float]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return [{key: float(value) for key, value in row.items()} for row in csv.DictReader(handle)]
