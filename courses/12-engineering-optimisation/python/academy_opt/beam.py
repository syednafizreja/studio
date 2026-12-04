"""Simply supported rectangular steel beam.

The model is Euler-Bernoulli, linear, and static. It is a classroom
original model for Course 12. It is not a code check, not CalculiX, and
not the diagrid canopy.
"""

from __future__ import annotations

import math

G_M_PER_S2 = 9.80665
RHO_KG_PER_M3 = 7850.0
E_PA = 200.0e9
SPAN_M = 6.0
LIVE_N_PER_M = 40000.0
STEEL_A1A3_KGCO2E_PER_KG = 1.55
B_REF_M = 0.12
D_REF_M = 0.30
B_MIN_M = 0.08
B_MAX_M = 0.24
D_MIN_M = 0.16
D_MAX_M = 0.55
STRESS_LIMIT_MPA = 120.0
DEFLECTION_LIMIT_M = SPAN_M / 250.0


class BeamInputError(ValueError):
    """A breadth, depth, or load that cannot enter the beam formulae."""


def _positive(name: str, value: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as error:
        raise BeamInputError(f"{name} must be a finite positive number") from error
    if not math.isfinite(number) or number <= 0.0:
        raise BeamInputError(f"{name} must be a finite positive number")
    return number


def self_weight_N_per_m(breadth_m: float, depth_m: float) -> float:
    """Member weight as a line load. Density times g times the cross-section area."""
    breadth = _positive("breadth_m", breadth_m)
    depth = _positive("depth_m", depth_m)
    return RHO_KG_PER_M3 * G_M_PER_S2 * breadth * depth


def line_load_N_per_m(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> float:
    """Uniform line load from the classroom live load plus self-weight."""
    live = _positive("live_N_per_m", live_N_per_m)
    return live + self_weight_N_per_m(breadth_m, depth_m)


def second_moment_m4(breadth_m: float, depth_m: float) -> float:
    """Second moment of a rectangle about the strong axis, b d^3 / 12."""
    breadth = _positive("breadth_m", breadth_m)
    depth = _positive("depth_m", depth_m)
    return breadth * depth**3 / 12.0


def peak_moment_Nm(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> float:
    """Midspan moment w L^2 / 8 for a simply supported uniform load."""
    weight = line_load_N_per_m(breadth_m, depth_m, live_N_per_m)
    return weight * SPAN_M**2 / 8.0


def peak_stress_Pa(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> float:
    """Extreme-fibre bending stress M y / I, with y = d / 2."""
    breadth = _positive("breadth_m", breadth_m)
    depth = _positive("depth_m", depth_m)
    inertia = second_moment_m4(breadth, depth)
    return peak_moment_Nm(breadth, depth, live_N_per_m) * (depth / 2.0) / inertia


def peak_stress_MPa(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> float:
    return peak_stress_Pa(breadth_m, depth_m, live_N_per_m) / 1.0e6


def deflection_m(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> float:
    """Downward midspan deflection 5 w L^4 / (384 E I). Positive is downward."""
    breadth = _positive("breadth_m", breadth_m)
    depth = _positive("depth_m", depth_m)
    weight = line_load_N_per_m(breadth, depth, live_N_per_m)
    inertia = second_moment_m4(breadth, depth)
    return 5.0 * weight * SPAN_M**4 / (384.0 * E_PA * inertia)


def mass_kg(breadth_m: float, depth_m: float) -> float:
    breadth = _positive("breadth_m", breadth_m)
    depth = _positive("depth_m", depth_m)
    return RHO_KG_PER_M3 * breadth * depth * SPAN_M


def carbon_kgco2e(breadth_m: float, depth_m: float) -> float:
    """A1-A3 fossil carbon of the steel beam only.

    The factor 1.55 kgCO2e/kg is the same number as STEEL_FACTOR in the
    diagrid source file carbon_lca.py. The boundary here is one beam of
    span SPAN_M. It is not the canopy inventory and not a whole-life result.
    """
    return mass_kg(breadth_m, depth_m) * STEEL_A1A3_KGCO2E_PER_KG


def closed_form_stress_Pa(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> float:
    """sigma = 0.75 w L^2 / (b d^2), the same stress after cancelling I."""
    breadth = _positive("breadth_m", breadth_m)
    depth = _positive("depth_m", depth_m)
    weight = line_load_N_per_m(breadth, depth, live_N_per_m)
    return 0.75 * weight * SPAN_M**2 / (breadth * depth**2)


def stress_depth_slope_MPa_per_m(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> float:
    """Partial derivative of bending stress with respect to depth, in MPa per metre.

    Self-weight changes with depth. With w = q + s d and s = rho g b,
    d(sigma)/dd = 0.75 L^2 / b * (s d - 2 w) / d^3, then divided by 1e6.
    """
    breadth = _positive("breadth_m", breadth_m)
    depth = _positive("depth_m", depth_m)
    live = _positive("live_N_per_m", live_N_per_m)
    specific = RHO_KG_PER_M3 * G_M_PER_S2 * breadth
    weight = live + specific * depth
    slope_pa = 0.75 * SPAN_M**2 / breadth * (specific * depth - 2.0 * weight) / depth**3
    return slope_pa / 1.0e6


def response(
    breadth_m: float, depth_m: float, live_N_per_m: float = LIVE_N_PER_M
) -> dict[str, float]:
    """One design evaluated on the original beam model."""
    stress = peak_stress_MPa(breadth_m, depth_m, live_N_per_m)
    deflection = deflection_m(breadth_m, depth_m, live_N_per_m)
    carbon = carbon_kgco2e(breadth_m, depth_m)
    return {
        "breadth_m": float(breadth_m),
        "depth_m": float(depth_m),
        "live_N_per_m": float(live_N_per_m),
        "line_load_N_per_m": line_load_N_per_m(breadth_m, depth_m, live_N_per_m),
        "mass_kg": mass_kg(breadth_m, depth_m),
        "carbon_kgco2e": carbon,
        "stress_MPa": stress,
        "deflection_m": deflection,
        "deflection_mm": deflection * 1000.0,
        "moment_kNm": peak_moment_Nm(breadth_m, depth_m, live_N_per_m) / 1000.0,
        "stress_feasible": stress <= STRESS_LIMIT_MPA,
        "deflection_feasible": deflection <= DEFLECTION_LIMIT_M,
    }
