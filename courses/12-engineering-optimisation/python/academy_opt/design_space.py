"""Bounds and scaling for the classroom beam."""

from __future__ import annotations

from academy_opt.beam import B_MAX_M, B_MIN_M, D_MAX_M, D_MIN_M, BeamInputError
from academy_opt.classroom import scale_unit


def bounds() -> dict[str, tuple[float, float]]:
    return {"breadth_m": (B_MIN_M, B_MAX_M), "depth_m": (D_MIN_M, D_MAX_M)}


def inside(breadth_m: float, depth_m: float) -> bool:
    low_b, high_b = bounds()["breadth_m"]
    low_d, high_d = bounds()["depth_m"]
    return low_b <= float(breadth_m) <= high_b and low_d <= float(depth_m) <= high_d


def require_inside(breadth_m: float, depth_m: float) -> tuple[float, float]:
    if not inside(breadth_m, depth_m):
        raise BeamInputError(
            f"design ({breadth_m}, {depth_m}) is outside the classroom bounds "
            f"breadth {B_MIN_M} to {B_MAX_M} m and depth {D_MIN_M} to {D_MAX_M} m"
        )
    return float(breadth_m), float(depth_m)


def to_unit_square(breadth_m: float, depth_m: float) -> tuple[float, float]:
    return (
        scale_unit(breadth_m, B_MIN_M, B_MAX_M),
        scale_unit(depth_m, D_MIN_M, D_MAX_M),
    )


def from_unit_square(breadth_unit: float, depth_unit: float) -> tuple[float, float]:
    breadth = B_MIN_M + float(breadth_unit) * (B_MAX_M - B_MIN_M)
    depth = D_MIN_M + float(depth_unit) * (D_MAX_M - D_MIN_M)
    return breadth, depth
