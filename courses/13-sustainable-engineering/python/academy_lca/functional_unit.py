"""Declared unit versus the functional unit of one teaching member."""

from __future__ import annotations

from academy_lca.units import finite_positive

FUNCTIONAL_UNIT = (
    "one simply supported member, span 6 m, live load 20 kN/m plus self-weight, "
    "classroom stress and deflection checks, reference study period 50 years"
)


def per_kilogram(kgco2e_per_kg: float) -> float:
    return finite_positive("kgco2e_per_kg", kgco2e_per_kg)


def member_impact(mass_kg: float, kgco2e_per_kg: float) -> float:
    return finite_positive("mass_kg", mass_kg) * per_kilogram(kgco2e_per_kg)


def ranking_reversed(per_kg_left: float, per_kg_right: float, member_left: float, member_right: float) -> bool:
    """True when the lower per-kilogram option is not the lower member option."""
    per_kg_left_lower = per_kg_left < per_kg_right
    member_left_lower = member_left < member_right
    return per_kg_left_lower != member_left_lower
