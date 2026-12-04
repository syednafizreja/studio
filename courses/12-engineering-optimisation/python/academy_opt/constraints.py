"""Classroom inequality constraints. g <= 0 is feasible. Not a code check."""

from __future__ import annotations

from academy_opt.beam import DEFLECTION_LIMIT_M, STRESS_LIMIT_MPA, deflection_m, peak_stress_MPa


def inequality(breadth_m: float, depth_m: float, live_N_per_m: float | None = None) -> tuple[float, float]:
    if live_N_per_m is None:
        stress = peak_stress_MPa(breadth_m, depth_m)
        sag = deflection_m(breadth_m, depth_m)
    else:
        stress = peak_stress_MPa(breadth_m, depth_m, live_N_per_m)
        sag = deflection_m(breadth_m, depth_m, live_N_per_m)
    return stress - STRESS_LIMIT_MPA, sag - DEFLECTION_LIMIT_M


def feasible(breadth_m: float, depth_m: float, live_N_per_m: float | None = None) -> bool:
    stress_gap, sag_gap = inequality(breadth_m, depth_m, live_N_per_m)
    return stress_gap <= 0.0 and sag_gap <= 0.0
