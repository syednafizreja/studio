"""Committed material point. A failed trial does not replace it.

niti_update receives the previous fraction by value. This wrapper is the
place that stores the result. The caller replaces the point only with the
returned object.
"""

from __future__ import annotations

from dataclasses import dataclass

from .parameters import NiTiParams
from .superelastic import niti_update


@dataclass(frozen=True)
class MaterialPoint:
    strain: float
    z: float
    stress_MPa: float
    tangent_MPa: float


def origin() -> MaterialPoint:
    return MaterialPoint(0.0, 0.0, 0.0, 0.0)


def advance(point: MaterialPoint, strain: float, params: NiTiParams) -> MaterialPoint:
    """One accepted step. The argument point is not written."""

    stress, zed, tangent = niti_update(strain, point.z, params)
    return MaterialPoint(strain, zed, stress, tangent)
