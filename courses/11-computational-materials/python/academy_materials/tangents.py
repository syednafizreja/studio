"""Compare an algorithmic tangent with a central difference."""

from __future__ import annotations

from .parameters import NiTiParams
from .superelastic import niti_update


def central_difference(strain: float, z_n: float, params: NiTiParams, step: float) -> float:
    if step <= 0.0:
        raise ValueError("finite-difference step must be positive")
    ahead = niti_update(strain + step, z_n, params)[0]
    behind = niti_update(strain - step, z_n, params)[0]
    return (ahead - behind) / (2.0 * step)


def relative_tangent_error(strain: float, z_n: float, params: NiTiParams, step: float = 1e-7) -> float:
    tangent = niti_update(strain, z_n, params)[2]
    numerical = central_difference(strain, z_n, params, step)
    if numerical == 0.0:
        raise ValueError("numerical tangent is zero")
    return abs((tangent - numerical) / numerical)


def one_sided_difference(strain: float, z_n: float, params: NiTiParams, step: float, side: float) -> float:
    """Difference that stays on one side of a branch change.

    side is +1 or -1. A central difference that crosses a transformation
    threshold is not this quantity.
    """

    if step <= 0.0 or side not in (1.0, -1.0):
        raise ValueError("step must be positive and side must be +1 or -1")
    base = niti_update(strain, z_n, params)[0]
    other = niti_update(strain + side * step, z_n, params)[0]
    return (other - base) / (side * step)


def tangent_step_study(strain: float, z_n: float, params: NiTiParams, steps: tuple[float, ...] = (1e-4, 1e-5, 1e-6, 1e-7)) -> list[float]:
    """Relative central-difference errors on a smooth branch, finest step last."""

    return [relative_tangent_error(strain, z_n, params, step) for step in steps]


def max_relative_tangent_error(params: NiTiParams, step: float = 1e-7) -> float:
    """The four states used by optimize_nsga2._constitutive_metadata."""

    states = ((0.001, 0.0), (-0.001, 0.0), (0.025, 0.2), (-0.025, -0.2))
    return max(relative_tangent_error(strain, z_n, params, step) for strain, z_n in states)
