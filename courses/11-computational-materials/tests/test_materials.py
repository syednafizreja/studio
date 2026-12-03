"""Verification of the educational constitutive package.

A passing test is not a material validation and not a diagrid result.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pytest

from academy_materials.elasticity import (
    bar_response,
    infinitesimal_strain,
    matrix_is_symmetric,
    plane_strain_matrix,
    plane_stress_matrix,
    stiffness_3d,
    volumetric_strain,
)
from academy_materials.flag import flag_commit, flag_history, flag_origin
from academy_materials.identification import (
    elastic_modulus,
    monotonic_forward,
    nested_cycle,
    parameter_sensitivity,
    recover_sigma_ms,
)
from academy_materials.internal_variables import same_strain_two_histories
from academy_materials.parameters import (
    ElasticParams,
    FlagParams,
    NiTiParams,
    PlasticParams,
    steel_area_ratio,
    steel_stiffness_ratio,
)
from academy_materials.return_mapping import PlasticState, plastic_update, yield_function
from academy_materials.snapshot import loop_area, snapshot
from academy_materials.structural_response import imposed_forces, static_displacement
from academy_materials.superelastic import niti_update, stress_history
from academy_materials.tangents import max_relative_tangent_error, relative_tangent_error
from academy_materials.thermodynamics import cycle_dissipation, discrete_dissipation, stress_from_energy
from academy_materials.uncertainty import bootstrap_modulus, load_stored_identification, stored_interval_facts

ROOT = Path(__file__).resolve().parents[1]
STORED = ROOT / "data" / "stored_identification.json"
# Absolute dissipation gate used in docs/VALIDATION.md at commit 1f648409.
DISSIPATION_GATE = 1e-9
# Relative tangent gate in the same dossier. The step is 1e-7 strain.
TANGENT_GATE = 1e-7


def test_bar_and_elastic_matrix():
    bar = bar_response()
    assert bar["stress_MPa"] == 50.0
    assert bar["strain"] == 0.00025
    assert bar["extension_m"] == 0.0005
    assert bar["energy_MJ_per_m3"] == pytest.approx(0.00625)
    params = ElasticParams()
    assert matrix_is_symmetric(stiffness_3d(params))
    assert matrix_is_symmetric(plane_stress_matrix(params))
    assert matrix_is_symmetric(plane_strain_matrix(params))
    strain = infinitesimal_strain([[0.01, 0.2], [0.0, -0.004]])
    assert strain[0][1] == pytest.approx(0.1)
    assert volumetric_strain(strain) == pytest.approx(0.006)


def test_plastic_return_is_consistent():
    params = PlasticParams()
    stress, state, tangent = plastic_update(0.002, PlasticState(), params)
    assert stress == pytest.approx(250.0 + 10_000.0 * state.accumulated)
    assert abs(yield_function(stress, state, params)) < 1e-9
    assert tangent == pytest.approx(200_000.0 * 10_000.0 / 210_000.0)
    elastic, _, elastic_tangent = plastic_update(0.001, PlasticState(), params)
    assert elastic == pytest.approx(200.0)
    assert elastic_tangent == 200_000.0
    perfect, perfect_state, perfect_tangent = plastic_update(0.002, PlasticState(), PlasticParams(hardening_MPa=0.0))
    assert perfect == pytest.approx(250.0)
    assert perfect_tangent == 0.0
    assert perfect_state.accumulated > 0.0


def test_histories_at_one_strain_differ():
    gaps = same_strain_two_histories(PlasticParams(), NiTiParams())
    assert abs(gaps["plastic_gap_MPa"]) > 1.0
    assert abs(gaps["martensite_gap_MPa"]) > 1.0


def test_niti_branches_and_bounds():
    params = NiTiParams()
    stress, zed, tangent = niti_update(0.001, 0.0, params)
    assert zed == 0.0
    assert stress == pytest.approx(40.0)
    assert tangent == params.E
    forward, z_forward, t_forward = niti_update(0.02, 0.0, params)
    assert 0.0 < z_forward < 1.0
    assert t_forward == pytest.approx((params.E * params.H_f) / (params.E * params.eps_L + params.H_f))
    assert forward == pytest.approx(params.E * (0.02 - params.eps_L * z_forward))
    saturated, z_sat, t_sat = niti_update(0.08, 0.0, params)
    assert z_sat == 1.0
    assert t_sat == params.E
    assert saturated == pytest.approx(params.E * (0.08 - params.eps_L))
    with pytest.raises(ValueError):
        niti_update(0.0, 1.1, params)
    # Stress is continuous at the forward threshold. The tangent is not the check.
    at_threshold, z_threshold, _ = niti_update(params.sigma_Ms / params.E, 0.0, params)
    assert at_threshold == pytest.approx(params.sigma_Ms)
    assert z_threshold == 0.0


def test_reverse_transformation_reduces_the_fraction():
    params = NiTiParams()
    _, z_loaded, _ = niti_update(0.02, 0.0, params)
    unloaded, z_back, tangent = niti_update(0.012, z_loaded, params)
    assert abs(z_back) < abs(z_loaded)
    assert tangent == pytest.approx((params.E * params.H_r) / (params.E * params.eps_L + params.H_r))
    assert unloaded == pytest.approx(params.E * (0.012 - params.eps_L * z_back))


def test_tangent_matches_central_differences_away_from_corners():
    error = max_relative_tangent_error(NiTiParams())
    assert error < TANGENT_GATE
    assert error == pytest.approx(1.8504164817172542e-10)
    # The corner itself is not a place where one central difference certifies the tangent.
    corner = NiTiParams().sigma_Ms / NiTiParams().E
    with pytest.raises(ValueError):
        relative_tangent_error(corner, 0.0, NiTiParams(), step=0.0)


def test_dissipation_depends_on_the_step():
    params = NiTiParams()
    stress, zed, _ = niti_update(0.02, 0.0, params)
    coarse = discrete_dissipation(0.0, 0.02, 0.0, zed, 0.0, stress, params)
    assert coarse < -0.1
    strain = (0.05 * np.sin(np.linspace(0.0, 10.0 * np.pi, 5001))).tolist()
    fine = cycle_dissipation(strain, params)
    assert fine >= -DISSIPATION_GATE
    assert fine == pytest.approx(-1.700029006457271e-15)
    assert stress_from_energy(0.02, zed, params) == pytest.approx(stress)


def test_cycle_area_is_the_net_work():
    params = NiTiParams()
    strain = [0.03 * math.sin(2.0 * math.pi * i / 240.0) for i in range(241)]
    stress, fractions, _ = stress_history(strain, params)
    assert max(abs(value) for value in fractions) <= 1.0
    area = loop_area(strain, stress)
    assert area > 1.0
    assert abs(fractions[-1]) < 0.05


def test_flag_is_not_the_return_map_on_unloading():
    params = FlagParams()
    niti = NiTiParams()
    loaded = flag_commit(0.02, flag_origin(params), params)
    assert loaded.stress == pytest.approx(niti_update(0.02, 0.0, niti)[0])
    assert loaded.lower_stress_pos == pytest.approx(loaded.stress - params.gap_MPa)
    assert params.initial_reverse_MPa == pytest.approx(110.0)
    assert params.gap_MPa == pytest.approx(270.0)
    assert params.eps_bear == 0.071
    z_loaded = niti_update(0.02, 0.0, niti)[1]
    # Below bearing, these defaults make the stresses agree. sigma_As is still not a flag argument.
    agree = flag_commit(0.012, loaded, params)
    assert agree.stress == pytest.approx(niti_update(0.012, z_loaded, niti)[0])
    past_bearing = flag_commit(0.072, flag_origin(params), params)
    niti_past, z_past, _ = niti_update(0.072, 0.0, niti)
    assert z_past == 1.0
    assert past_bearing.stress - niti_past == pytest.approx(9.7165991902836, abs=1e-9)
    recentered = flag_history([0.02, 0.0], params)
    assert recentered[-1] == pytest.approx(0.0)


def test_identification_is_synthetic_and_partial():
    assert elastic_modulus([0.001, 0.002], [200.0, 400.0]) == pytest.approx(200_000.0)
    params = NiTiParams()
    strain = monotonic_forward()
    stress, _, _ = stress_history(strain, params)
    assert recover_sigma_ms(strain, stress, params) == pytest.approx(params.sigma_Ms, abs=1e-6)
    forward = parameter_sensitivity(strain, params)
    assert forward["sigma_As"] == 0.0
    assert forward["sigma_Af"] == 0.0
    nested = parameter_sensitivity(nested_cycle(81), params)
    assert nested["sigma_As"] > 0.0
    point, low, high = bootstrap_modulus(
        [0.0002, 0.0004, 0.0006, 0.0008],
        [40.4, 79.2, 120.6, 159.1],
        200_000.0,
        members=200,
        seed=7,
    )
    assert low < 200_000.0 < high
    assert low < point < high


def test_stored_intervals_are_not_calibrated_coverage():
    facts = stored_interval_facts(load_stored_identification(STORED))
    assert facts["within_8_pct"] == 1.0
    assert facts["max_error_pct"] == pytest.approx(7.28201693560222)
    assert facts["ci_misses_recovered"] == 2.0
    assert facts["ci_misses_true"] == 3.0
    assert facts["bootstrap_members"] == 20.0
    assert facts["noise_fraction"] == 0.03


def test_structural_comparison_is_one_spring():
    imposed = imposed_forces()
    assert imposed["elastic_N"] > imposed["superelastic_N"] > imposed["bilinear_N"] > 0.0
    static = static_displacement()
    assert static["superelastic_m"] == pytest.approx(0.0725)
    assert abs(static["bilinear_residual_N"]) < 1e-6
    assert static["superelastic_iterations"] <= 5.0
    assert steel_area_ratio() == pytest.approx(380.0 / 355.0)
    assert steel_stiffness_ratio() == pytest.approx(5.0 * 380.0 / 355.0)


def test_snapshot_exposes_the_classroom_numbers():
    values = snapshot()
    assert values["newton_iterations"] == 4.0
    assert values["newton_residual_abs_MPa"] < 1e-12
    assert values["energy_matches_stress"] == 1.0
    assert values["increment_dissipation_MJ_per_m3"] < 0.0
    assert values["flag_loaded_stress_MPa"] == pytest.approx(values["forward_stress_MPa"])
