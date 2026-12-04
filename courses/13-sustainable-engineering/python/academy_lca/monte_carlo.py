"""Seeded uncertainty for two teaching factors. Correlation is an assumption.

NumPy's Generator draws the shocks. The browser laboratory uses a different
generator and does not claim the same quantiles.
"""

from __future__ import annotations

import numpy as np


def sample_factor(seed: int, draws: int, mu: float, sigma: float) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return mu * np.exp(sigma * rng.normal(0.0, 1.0, draws))


def quantiles(values: np.ndarray) -> dict[str, float]:
    low, mid, high = np.quantile(values, [0.05, 0.50, 0.95])
    return {"p05": float(low), "p50": float(mid), "p95": float(high), "mean": float(np.mean(values))}


def correlated_steel_and_bar(
    seed: int, draws: int, steel_kg: float, bar_kg: float, rho: float, sigma: float = 0.15
) -> dict[str, float]:
    """Both factors have median 1 and the same sigma. rho couples steel and bar.

    The product is steel_kg * 2.0 * shock_steel + bar_kg * 1.5 * shock_bar,
    using the teaching medians. Concrete is left out so the correlation is visible.
    rho is an assumption, not a measured correlation.
    """
    if not -0.999 <= rho <= 0.999:
        raise ValueError("rho must lie in [-0.999, 0.999]")
    rng = np.random.default_rng(seed)
    shared = rng.normal(0.0, 1.0, draws)
    steel_private = rng.normal(0.0, 1.0, draws)
    bar_private = rng.normal(0.0, 1.0, draws)
    steel_shock = np.exp(sigma * (rho * shared + np.sqrt(1.0 - rho**2) * steel_private))
    bar_shock = np.exp(sigma * (rho * shared + np.sqrt(1.0 - rho**2) * bar_private))
    total = steel_kg * 2.0 * steel_shock + bar_kg * 1.5 * bar_shock
    return quantiles(total)
