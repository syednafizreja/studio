"""Local depth sensitivity of bending stress."""

from __future__ import annotations

from academy_opt.classroom import FD_STEP_M, central_difference_MPa_per_m
from academy_opt.beam import stress_depth_slope_MPa_per_m


def depth_sensitivity(breadth_m: float, depth_m: float, step_m: float = FD_STEP_M) -> dict[str, float]:
    analytical = stress_depth_slope_MPa_per_m(breadth_m, depth_m)
    numerical = central_difference_MPa_per_m(breadth_m, depth_m, step_m)
    scale = max(abs(analytical), 1.0)
    return {
        "analytical_MPa_per_m": analytical,
        "central_difference_MPa_per_m": numerical,
        "absolute_gap_MPa_per_m": abs(analytical - numerical),
        "relative_gap": abs(analytical - numerical) / scale,
    }
