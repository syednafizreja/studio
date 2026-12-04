"""A4 as mass times distance times a per kilogram-kilometre factor."""

from __future__ import annotations

from academy_lca.factors import Factor, teaching_factors
from academy_lca.units import finite_non_negative, product


def a4(mass_kg: float, distance_km: float, factor: Factor | None = None) -> float:
    used = factor or teaching_factors()["SYN-TRANSPORT"]
    hauled = finite_non_negative("mass_kg", mass_kg) * finite_non_negative("distance_km", distance_km)
    return product(hauled, "kg*km", used.value, used.unit)
