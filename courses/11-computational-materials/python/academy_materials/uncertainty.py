"""Residual bootstrap for a teaching elastic fit, and a reading of the stored JSON.

The stored intervals come from data/diff_id_uncertainty.json at commit 1f648409.
They are percentiles of 20 smooth-approximation fits to synthetic residual
resamples. They are not recalculated here. A point estimate can fall outside
its stored percentile interval. The true eps_L also falls outside.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

from .identification import elastic_modulus


def bootstrap_modulus(
    strain: list[float],
    stress: list[float],
    modulus: float,
    *,
    members: int = 200,
    seed: int = 7,
) -> tuple[float, float, float]:
    """Return the noisy point estimate and the 2.5 and 97.5 percentiles."""

    prediction = [modulus * value for value in strain]
    residuals = [left - right for left, right in zip(stress, prediction)]
    point = elastic_modulus(strain, stress)
    rng = random.Random(seed)
    samples = []
    for _ in range(members):
        drawn = [prediction[i] + rng.choice(residuals) for i in range(len(strain))]
        samples.append(elastic_modulus(strain, drawn))
    samples.sort()
    low_index = int(0.025 * (members - 1))
    high_index = int(0.975 * (members - 1))
    return point, samples[low_index], samples[high_index]


def load_stored_identification(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def stored_interval_facts(payload: dict) -> dict[str, float]:
    recovered = payload["recovered_parameters"]
    truth = payload["true_parameters"]
    intervals = payload["confidence_intervals_95"]
    misses_recovered = 0
    misses_true = 0
    for name, (low, high) in intervals.items():
        if not low <= recovered[name] <= high:
            misses_recovered += 1
        if not low <= truth[name] <= high:
            misses_true += 1
    errors = payload["relative_recovery_error_pct"]
    return {
        "max_error_pct": max(errors.values()),
        "within_8_pct": 1.0 if payload["meta"]["all_parameters_within_8_percent"] else 0.0,
        "ci_misses_recovered": float(misses_recovered),
        "ci_misses_true": float(misses_true),
        "bootstrap_members": float(payload["meta"]["bootstrap_members"]),
        "noise_fraction": float(payload["meta"]["sensor_noise_fraction"]),
    }
