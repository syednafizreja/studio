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


SYNTHETIC_LABEL = "Synthetic teaching data, not experimental measurements."


def teaching_protocols(params: NiTiParams | None = None) -> list[dict[str, str]]:
    """Four different strain histories. The label is not a laboratory record.

    Sequence numbers keep the path order. A reader must not sort them.
    """

    import math

    params = NiTiParams() if params is None else params
    protocols = {
        "monotonic": [0.04 * i / 40 for i in range(41)],
        "unload": [0.04 * i / 40 for i in range(41)] + [0.04 * (40 - i) / 40 for i in range(1, 41)],
        "partial": [0.015 * i / 20 for i in range(21)] + [0.015 * (20 - i) / 20 for i in range(1, 21)],
        "two-amplitudes": [],
    }
    for amplitude, cycles in ((0.02, 1), (0.035, 1)):
        half = 20
        up = [amplitude * i / half for i in range(half + 1)]
        protocols["two-amplitudes"].extend(up + list(reversed(up[:-1])))
    rows: list[dict[str, str]] = []
    for name, strain in protocols.items():
        stress, fractions, _ = stress_history(strain, params)
        for index, (eps, sigma, zed) in enumerate(zip(strain, stress, fractions)):
            rows.append(
                {
                    "provenance": SYNTHETIC_LABEL,
                    "experiment_id": "teaching-1",
                    "cycle_id": name,
                    "sequence": str(index),
                    "strain": f"{eps:.10g}",
                    "stress_MPa": f"{sigma:.10g}",
                    "martensite": f"{zed:.10g}",
                    "strain_unit": "1",
                    "stress_unit": "MPa",
                    "temperature_C": "",
                }
            )
    if not any(math.isfinite(float(row["stress_MPa"])) for row in rows):
        raise RuntimeError("teaching protocols produced no finite stress")
    return rows


def validate_protocol(rows: list[dict[str, str]]) -> None:
    """Refuse a broken table. Missing stress is not replaced by zero.

    Rows are left in the order given. Path dependence makes a sort a new test.
    """

    seen: set[tuple[str, str, str]] = set()
    for row in rows:
        for key in ("experiment_id", "cycle_id", "sequence", "strain", "stress_MPa"):
            if key not in row or row[key] == "":
                raise ValueError(f"missing {key}")
        if row.get("stress_unit", "MPa") != "MPa" or row.get("strain_unit", "1") != "1":
            raise ValueError("units must be dimensionless strain and stress in MPa")
        try:
            strain = float(row["strain"])
            stress = float(row["stress_MPa"])
        except ValueError as exc:
            raise ValueError("strain and stress must be numeric") from exc
        if not (strain == strain and stress == stress and abs(strain) < 1e6 and abs(stress) < 1e9):
            raise ValueError("strain and stress must be finite")
        identity = (row["experiment_id"], row["cycle_id"], row["sequence"])
        if identity in seen:
            raise ValueError("duplicate sequence in one cycle")
        seen.add(identity)


def read_dataset(path: Path) -> list[dict[str, float]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return [{key: float(value) for key, value in row.items()} for row in csv.DictReader(handle)]
