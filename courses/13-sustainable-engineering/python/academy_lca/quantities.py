"""Masses and volumes for the two teaching members. Not a bill from a building model."""

from __future__ import annotations

from academy_lca.units import finite_positive

G = 9.80665
RHO_STEEL = 7850.0
RHO_CONCRETE = 2400.0


def steel_mass_kg(area_m2: float, span_m: float) -> float:
    return RHO_STEEL * finite_positive("area_m2", area_m2) * finite_positive("span_m", span_m)


def steel_weight_N_per_m(area_m2: float) -> float:
    return RHO_STEEL * G * finite_positive("area_m2", area_m2)


def concrete_volume_m3(breadth_m: float, depth_m: float, span_m: float) -> float:
    return (
        finite_positive("breadth_m", breadth_m)
        * finite_positive("depth_m", depth_m)
        * finite_positive("span_m", span_m)
    )


def concrete_mass_kg(volume_m3: float) -> float:
    return RHO_CONCRETE * finite_positive("volume_m3", volume_m3)


def bar_mass_kg(area_m2: float, span_m: float) -> float:
    return steel_mass_kg(area_m2, span_m)


def concrete_weight_N_per_m(breadth_m: float, depth_m: float, bar_area_m2: float) -> float:
    return (
        RHO_CONCRETE * G * finite_positive("breadth_m", breadth_m) * finite_positive("depth_m", depth_m)
        + steel_weight_N_per_m(bar_area_m2)
    )
