"""The two teaching members and the numbers the JavaScript twin must match.

Monte Carlo quantiles are not in the snapshot. The browser uses another generator.
"""

from __future__ import annotations

from academy_lca.factors import teaching_factors
from academy_lca.functional_unit import ranking_reversed
from academy_lca.modules import member_modules
from academy_lca.quantities import (
    bar_mass_kg,
    concrete_mass_kg,
    concrete_volume_m3,
    steel_mass_kg,
)
from academy_lca.scenarios import (
    COATING_KG,
    COATING_SERVICE_YEARS,
    DISTANCE_KM,
    LIGHT_AREA_M2,
    LIGHT_I_M4,
    LIGHT_Y_M,
    LONG_DISTANCE_KM,
    RC_WASTE,
    STEEL_WASTE,
    STUDY_YEARS,
)
from academy_lca.structural import (
    RC_BAR_AREA_M2,
    RC_BREADTH_M,
    RC_D_EFF_M,
    RC_DEPTH_M,
    SPAN_M,
    STEEL_AREA_M2,
    STEEL_I_M4,
    STEEL_Y_M,
    rc_response,
    steel_response,
)
from academy_lca.structural_systems import prefer


def _flag(value: bool) -> float:
    return 1.0 if value else 0.0


def steel_case(area_m2: float, inertia_m4: float, y_m: float, distance_km: float) -> dict:
    response = steel_response(area_m2, inertia_m4, y_m)
    mass = steel_mass_kg(area_m2, SPAN_M)
    factors = teaching_factors()
    modules = member_modules(
        a1a3_lines=[(mass, "kg", factors["SYN-STEEL-A1A3"])],
        transport_kg=mass * (1.0 + STEEL_WASTE),
        distance_km=distance_km,
        waste_fraction_on_a1a3=STEEL_WASTE,
        coating_kg=COATING_KG,
        coating_service_years=COATING_SERVICE_YEARS,
        study_years=STUDY_YEARS,
        end_of_life_kg=mass,
        module_d_lines=[(mass, "kg", factors["SYN-D-STEEL"])],
    )
    return {"mass_kg": mass, "distance_km": distance_km, **response, **modules}


def rc_case(distance_km: float) -> dict:
    response = rc_response()
    volume = concrete_volume_m3(RC_BREADTH_M, RC_DEPTH_M, SPAN_M)
    bars = bar_mass_kg(RC_BAR_AREA_M2, SPAN_M)
    concrete = concrete_mass_kg(volume)
    factors = teaching_factors()
    modules = member_modules(
        a1a3_lines=[
            (volume, "m3", factors["SYN-CONC-A1A3"]),
            (bars, "kg", factors["SYN-BAR-A1A3"]),
        ],
        transport_kg=(concrete + bars) * (1.0 + RC_WASTE),
        distance_km=distance_km,
        waste_fraction_on_a1a3=RC_WASTE,
        coating_kg=0.0,
        coating_service_years=COATING_SERVICE_YEARS,
        study_years=STUDY_YEARS,
        end_of_life_kg=concrete + bars,
        module_d_lines=[(bars, "kg", factors["SYN-D-BAR"])],
    )
    return {
        "volume_m3": volume,
        "concrete_kg": concrete,
        "bar_kg": bars,
        "distance_km": distance_km,
        **response,
        **modules,
    }


def reference_pair(distance_km: float = DISTANCE_KM) -> tuple[dict, dict]:
    steel = steel_case(STEEL_AREA_M2, STEEL_I_M4, STEEL_Y_M, distance_km)
    concrete = rc_case(distance_km)
    return steel, concrete


def break_even_steel_factor(distance_km: float = DISTANCE_KM) -> float:
    """Steel A1-A3 factor, in kgCO2e/kg, that matches RC A-to-C at this distance.

    A1-A3 and the waste allowance scale with the factor. Transport, coating
    replacement, and the end-of-life term do not. Module D is not in the match.
    """
    mass = steel_mass_kg(STEEL_AREA_M2, SPAN_M)
    base = steel_case(STEEL_AREA_M2, STEEL_I_M4, STEEL_Y_M, distance_km)
    scaled = mass * (1.0 + STEEL_WASTE) * teaching_factors()["SYN-STEEL-A1A3"].value
    other = base["a_to_c_kgco2e"] - scaled
    rc = rc_case(distance_km)["a_to_c_kgco2e"]
    return (rc - other) / (mass * (1.0 + STEEL_WASTE))


def snapshot() -> dict[str, float]:
    """Deterministic values. The JavaScript twin recomputes every key."""
    steel, concrete = reference_pair(DISTANCE_KM)
    far_steel, far_concrete = reference_pair(LONG_DISTANCE_KM)
    light = steel_case(LIGHT_AREA_M2, LIGHT_I_M4, LIGHT_Y_M, DISTANCE_KM)
    per_kg_concrete = teaching_factors()["SYN-CONC-A1A3"].value / 2400.0
    per_kg_steel = teaching_factors()["SYN-STEEL-A1A3"].value
    chosen = prefer([steel, concrete, light])
    return {
        "span_m": SPAN_M,
        "distance_km": DISTANCE_KM,
        "long_distance_km": LONG_DISTANCE_KM,
        "study_years": STUDY_YEARS,
        "steel_mass_kg": steel["mass_kg"],
        "steel_stress_MPa": steel["stress_MPa"],
        "steel_deflection_m": steel["deflection_m"],
        "steel_feasible": _flag(steel["feasible"]),
        "rc_volume_m3": concrete["volume_m3"],
        "rc_bar_kg": concrete["bar_kg"],
        "rc_concrete_stress_MPa": concrete["concrete_stress_MPa"],
        "rc_bar_stress_MPa": concrete["bar_stress_MPa"],
        "rc_deflection_m": concrete["deflection_m"],
        "rc_feasible": _flag(concrete["feasible"]),
        "steel_a1a3": steel["A1A3"],
        "rc_a1a3": concrete["A1A3"],
        "steel_a4": steel["A4"],
        "rc_a4": concrete["A4"],
        "steel_a5": steel["A5"],
        "rc_a5": concrete["A5"],
        "steel_b4": steel["B4"],
        "rc_b4": concrete["B4"],
        "steel_c": steel["C"],
        "rc_c": concrete["C"],
        "steel_d": steel["D"],
        "rc_d": concrete["D"],
        "steel_a_to_c": steel["a_to_c_kgco2e"],
        "rc_a_to_c": concrete["a_to_c_kgco2e"],
        "steel_if_d_folded": steel["subtracting_d_would_give_kgco2e"],
        "rc_if_d_folded": concrete["subtracting_d_would_give_kgco2e"],
        "steel_a_to_c_800km": far_steel["a_to_c_kgco2e"],
        "rc_a_to_c_800km": far_concrete["a_to_c_kgco2e"],
        "concrete_per_kg": per_kg_concrete,
        "steel_per_kg": per_kg_steel,
        "ranking_reversed": _flag(
            ranking_reversed(per_kg_concrete, per_kg_steel, concrete["a_to_c_kgco2e"], steel["a_to_c_kgco2e"])
        ),
        "break_even_steel_factor": break_even_steel_factor(DISTANCE_KM),
        "replacements_coating": steel["replacements"],
        "light_stress_MPa": light["stress_MPa"],
        "light_deflection_m": light["deflection_m"],
        "light_feasible": _flag(light["feasible"]),
        "light_a1a3": light["A1A3"],
        "light_a_to_c": light["a_to_c_kgco2e"],
        "chosen_is_steel": _flag(chosen is not None and chosen["system"] == "steel"),
        "deflection_limit_m": SPAN_M / 250.0,
    }
