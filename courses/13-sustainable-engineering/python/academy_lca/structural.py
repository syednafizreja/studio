"""Classroom section checks. These limits are not code allowables.

The steel member is defined by area, second moment, and extreme-fibre distance.
It is not a catalogue section. The concrete member uses a cracked transformed
section with bars in one layer and no compression reinforcement. Deflection
uses that cracked inertia and ignores tension stiffening.
"""

from __future__ import annotations

import math

from academy_lca.quantities import concrete_weight_N_per_m, steel_weight_N_per_m
from academy_lca.units import finite_positive

SPAN_M = 6.0
LIVE_N_PER_M = 20000.0
E_STEEL_PA = 200.0e9
E_CONCRETE_PA = 30.0e9
STEEL_STRESS_LIMIT_MPA = 120.0
CONCRETE_STRESS_LIMIT_MPA = 15.0
BAR_STRESS_LIMIT_MPA = 220.0
DEFLECTION_LIMIT_M = SPAN_M / 250.0

STEEL_AREA_M2 = 0.0045
STEEL_I_M4 = 1.2e-4
STEEL_Y_M = 0.15

RC_BREADTH_M = 0.30
RC_DEPTH_M = 0.60
RC_D_EFF_M = 0.54
RC_BAR_AREA_M2 = 0.0018


def moment_Nm(line_N_per_m: float, span_m: float = SPAN_M) -> float:
    return finite_positive("line_N_per_m", line_N_per_m) * span_m**2 / 8.0


def steel_response(area_m2: float = STEEL_AREA_M2, inertia_m4: float = STEEL_I_M4, y_m: float = STEEL_Y_M) -> dict:
    weight = steel_weight_N_per_m(area_m2) + LIVE_N_PER_M
    moment = moment_Nm(weight)
    inertia = finite_positive("inertia_m4", inertia_m4)
    y = finite_positive("y_m", y_m)
    stress_pa = moment * y / inertia
    deflection = 5.0 * weight * SPAN_M**4 / (384.0 * E_STEEL_PA * inertia)
    stress = stress_pa / 1.0e6
    return {
        "system": "steel",
        "line_N_per_m": weight,
        "moment_Nm": moment,
        "stress_MPa": stress,
        "deflection_m": deflection,
        "stress_ok": stress <= STEEL_STRESS_LIMIT_MPA,
        "deflection_ok": deflection <= DEFLECTION_LIMIT_M,
        "feasible": stress <= STEEL_STRESS_LIMIT_MPA and deflection <= DEFLECTION_LIMIT_M,
    }


def cracked_section(breadth_m: float, d_eff_m: float, bar_area_m2: float) -> dict[str, float]:
    breadth = finite_positive("breadth_m", breadth_m)
    depth = finite_positive("d_eff_m", d_eff_m)
    bars = finite_positive("bar_area_m2", bar_area_m2)
    n = E_STEEL_PA / E_CONCRETE_PA
    rho_n = n * bars / (breadth * depth)
    k = math.sqrt(2.0 * rho_n + rho_n**2) - rho_n
    kd = k * depth
    inertia = breadth * kd**3 / 3.0 + n * bars * (depth - kd) ** 2
    return {"n": n, "k": k, "kd_m": kd, "inertia_m4": inertia}


def rc_response(
    breadth_m: float = RC_BREADTH_M,
    depth_m: float = RC_DEPTH_M,
    d_eff_m: float = RC_D_EFF_M,
    bar_area_m2: float = RC_BAR_AREA_M2,
) -> dict:
    weight = concrete_weight_N_per_m(breadth_m, depth_m, bar_area_m2) + LIVE_N_PER_M
    moment = moment_Nm(weight)
    section = cracked_section(breadth_m, d_eff_m, bar_area_m2)
    inertia = section["inertia_m4"]
    concrete_pa = moment * section["kd_m"] / inertia
    bar_pa = section["n"] * moment * (d_eff_m - section["kd_m"]) / inertia
    deflection = 5.0 * weight * SPAN_M**4 / (384.0 * E_CONCRETE_PA * inertia)
    concrete = concrete_pa / 1.0e6
    bar = bar_pa / 1.0e6
    concrete_ok = concrete <= CONCRETE_STRESS_LIMIT_MPA
    bar_ok = bar <= BAR_STRESS_LIMIT_MPA
    deflection_ok = deflection <= DEFLECTION_LIMIT_M
    return {
        "system": "reinforced concrete",
        "line_N_per_m": weight,
        "moment_Nm": moment,
        "concrete_stress_MPa": concrete,
        "bar_stress_MPa": bar,
        "deflection_m": deflection,
        "k": section["k"],
        "inertia_m4": inertia,
        "concrete_ok": concrete_ok,
        "bar_ok": bar_ok,
        "deflection_ok": deflection_ok,
        "feasible": concrete_ok and bar_ok and deflection_ok,
    }
