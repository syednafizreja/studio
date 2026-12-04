"""Seeded live-load propagation through the reference beam."""

from __future__ import annotations

from academy_opt.classroom import MC_SAMPLES, MC_SEED, monte_carlo


def propagate(seed: int = MC_SEED, samples: int = MC_SAMPLES) -> dict[str, float]:
    return monte_carlo(seed=seed, samples=samples)
