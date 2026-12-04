"""Life-cycle module arithmetic for one teaching member.

A1-A3, A4, A5, B4, and C are inside the reported A-to-C sum.
D is returned beside that sum and is not folded into it.
"""

from __future__ import annotations

import math

from academy_lca.carbon import module_d, report_split
from academy_lca.factors import Factor, teaching_factors
from academy_lca.units import product


def replacements(study_years: float, service_years: float) -> int:
    if study_years <= 0.0 or service_years <= 0.0:
        raise ValueError("study and service periods must be positive")
    return max(0, math.ceil(study_years / service_years) - 1)


def member_modules(
    *,
    a1a3_lines: list[tuple[float, str, Factor]],
    transport_kg: float,
    distance_km: float,
    waste_fraction_on_a1a3: float,
    coating_kg: float,
    coating_service_years: float,
    study_years: float,
    end_of_life_kg: float,
    module_d_lines: list[tuple[float, str, Factor]],
) -> dict[str, float]:
    factors = teaching_factors()
    a1a3 = sum(product(q, unit, factor.value, factor.unit) for q, unit, factor in a1a3_lines)
    a4 = product(transport_kg * distance_km, "kg*km", factors["SYN-TRANSPORT"].value, factors["SYN-TRANSPORT"].unit)
    if not 0.0 <= waste_fraction_on_a1a3 < 1.0:
        raise ValueError("waste fraction must sit in [0, 1)")
    a5 = waste_fraction_on_a1a3 * a1a3
    times = 0 if coating_kg <= 0.0 else replacements(study_years, coating_service_years)
    b4 = times * product(coating_kg, "kg", factors["SYN-COATING"].value, factors["SYN-COATING"].unit)
    c_stage = product(end_of_life_kg, "kg", factors["SYN-EOL"].value, factors["SYN-EOL"].unit)
    d_stage = sum(module_d(q, unit, factor) for q, unit, factor in module_d_lines)
    a_to_c = a1a3 + a4 + a5 + b4 + c_stage
    split = report_split(a_to_c, d_stage)
    return {
        "A1A3": a1a3,
        "A4": a4,
        "A5": a5,
        "B4": b4,
        "C": c_stage,
        "D": d_stage,
        "replacements": float(times),
        **split,
    }
