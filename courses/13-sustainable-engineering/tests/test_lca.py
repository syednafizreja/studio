"""The teaching inventory refuses an infeasible winner and a silent Module D credit."""

from __future__ import annotations

import math

import pytest

from academy_lca.carbon import inventory, line, module_d
from academy_lca.classroom import break_even_steel_factor, reference_pair, snapshot, steel_case
from academy_lca.end_of_life import subtraction_differs
from academy_lca.epd import kg_factor_from_tonne_factor
from academy_lca.errors import UnitError
from academy_lca.factors import research_quotes, teaching_factors
from academy_lca.monte_carlo import correlated_steel_and_bar
from academy_lca.replacement import replacements
from academy_lca.scenarios import LIGHT_AREA_M2, LIGHT_I_M4, LIGHT_Y_M
from academy_lca.structural_systems import prefer
from academy_lca.units import product


def test_reference_members_pass_and_the_light_section_does_not():
    values = snapshot()
    assert values["steel_feasible"] == 1.0
    assert values["rc_feasible"] == 1.0
    assert values["light_feasible"] == 0.0
    assert values["light_a_to_c"] < values["steel_a_to_c"]
    assert values["chosen_is_steel"] == 1.0
    assert values["steel_stress_MPa"] <= 120.0
    assert values["steel_deflection_m"] <= values["deflection_limit_m"]
    assert values["rc_concrete_stress_MPa"] <= 15.0
    assert values["rc_bar_stress_MPa"] <= 220.0


def test_infeasible_point_cannot_enter_the_feasible_front():
    steel, concrete = reference_pair()
    light = steel_case(LIGHT_AREA_M2, LIGHT_I_M4, LIGHT_Y_M, 80.0)
    chosen = prefer([steel, concrete, light])
    assert light["feasible"] is False
    assert chosen["system"] == "steel"
    assert chosen is not light
    only_feasible = [row for row in (steel, concrete, light) if row["feasible"]]
    assert light not in only_feasible
    assert min(only_feasible, key=lambda row: row["a_to_c_kgco2e"])["system"] == "steel"


def test_module_d_is_not_inside_the_reported_sum():
    factors = teaching_factors()
    with pytest.raises(ValueError):
        line(10.0, "kg", factors["SYN-D-STEEL"])
    with pytest.raises(ValueError):
        inventory([(10.0, "kg", factors["SYN-D-STEEL"])])
    credit = module_d(10.0, "kg", factors["SYN-D-STEEL"])
    assert credit == pytest.approx(-4.0)
    values = snapshot()
    assert values["steel_d"] < 0.0
    assert subtraction_differs(values["steel_a_to_c"], values["steel_d"])
    assert values["steel_if_d_folded"] == pytest.approx(values["steel_a_to_c"] + values["steel_d"])
    assert values["steel_a_to_c"] != values["steel_if_d_folded"]


def test_negative_quantity_and_unit_mismatch_are_refused():
    with pytest.raises(UnitError):
        product(-1.0, "kg", 2.0, "kgCO2e/kg")
    with pytest.raises(UnitError):
        product(1.0, "kg", 2.0, "kgCO2e/m3")


def test_synthetic_factors_are_labelled_and_research_numbers_stay_out():
    factors = teaching_factors()
    assert all(row.synthetic for row in factors.values())
    assert all(row.factor_id.startswith("SYN-") for row in factors.values())
    quotes = research_quotes()
    assert quotes
    assert all(row["used_in_capstone"] is False for row in quotes)
    assert factors["SYN-STEEL-A1A3"].value != 1.55


def test_per_kilogram_ranking_is_not_the_member_ranking():
    values = snapshot()
    assert values["concrete_per_kg"] < values["steel_per_kg"]
    assert values["steel_a_to_c"] < values["rc_a_to_c"]
    assert values["ranking_reversed"] == 1.0
    assert values["steel_a_to_c_800km"] < values["rc_a_to_c_800km"]


def test_break_even_factor_matches_the_concrete_member():
    values = snapshot()
    factor = break_even_steel_factor(80.0)
    assert factor == pytest.approx(values["break_even_steel_factor"])
    mass = values["steel_mass_kg"]
    other = values["steel_a_to_c"] - mass * 1.02 * 2.0
    matched = other + mass * 1.02 * factor
    assert matched == pytest.approx(values["rc_a_to_c"])
    assert factor > 2.0


def test_replacement_count_and_seed():
    assert replacements(50, 25) == 1
    assert replacements(50, 10) == 4
    first = correlated_steel_and_bar(13, 2000, 211.95, 84.78, 0.6)
    second = correlated_steel_and_bar(13, 2000, 211.95, 84.78, 0.6)
    wider = correlated_steel_and_bar(13, 2000, 211.95, 84.78, 0.9)
    narrow = correlated_steel_and_bar(13, 2000, 211.95, 84.78, 0.0)
    assert first == second
    assert wider["p95"] - wider["p05"] > narrow["p95"] - narrow["p05"]
    with pytest.raises(ValueError):
        correlated_steel_and_bar(1, 10, 1.0, 1.0, 2.0)


def test_declared_unit_conversion():
    assert kg_factor_from_tonne_factor(2000.0) == pytest.approx(2.0)


def test_hand_stress_matches_the_section_function():
    from academy_lca.structural import steel_response

    weight = 7850.0 * 9.80665 * 0.0045 + 20000.0
    moment = weight * 6.0**2 / 8.0
    stress = moment * 0.15 / 1.2e-4 / 1.0e6
    assert stress == pytest.approx(steel_response()["stress_MPa"])
    assert math.isfinite(stress)
