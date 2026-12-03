"""Numbers the browser and the tests both have to reproduce."""

from __future__ import annotations

from pathlib import Path

from .elasticity import (
    bar_response,
    bulk_modulus_MPa,
    lame_lambda_MPa,
    matrix_is_symmetric,
    plane_stress_matrix,
    principal_stress_2d,
    shear_modulus_MPa,
    stiffness_3d,
)
from .flag import flag_commit, flag_origin
from .identification import elastic_modulus, monotonic_forward, parameter_sensitivity
from .parameters import (
    BAR_E_MPA,
    BILINEAR_H_MPA,
    ElasticParams,
    FlagParams,
    NiTiParams,
    PLASTIC_STRAIN,
    PLASTIC_YIELD_MPA,
    TENSOR_SX_MPA,
    TENSOR_SY_MPA,
    TENSOR_TXY_MPA,
    PlasticParams,
)
from .return_mapping import PlasticState, plastic_update, yield_function
from .structural_response import imposed_forces, static_displacement
from .superelastic import completion_strain, forward_tangent_MPa, newton_solve, niti_update
from .tangents import max_relative_tangent_error
from .thermodynamics import discrete_dissipation, helmholtz_free_energy, stress_from_energy
from .uncertainty import load_stored_identification, stored_interval_facts


def loop_area(strain: list[float], stress: list[float]) -> float:
    area = 0.0
    for index in range(1, len(strain)):
        area += 0.5 * (stress[index] + stress[index - 1]) * (strain[index] - strain[index - 1])
    return area


def snapshot(stored: dict[str, float] | None = None) -> dict[str, float]:
    elastic = ElasticParams()
    bar = bar_response()
    major, minor = principal_stress_2d(TENSOR_SX_MPA, TENSOR_SY_MPA, TENSOR_TXY_MPA)
    plastic_stress, plastic_state, plastic_tangent = plastic_update(PLASTIC_STRAIN, PlasticState(), PlasticParams())
    niti = NiTiParams()
    forward_stress, forward_z, forward_tangent = niti_update(0.02, 0.0, niti)
    saturated_stress, saturated_z, saturated_tangent = niti_update(0.08, 0.0, niti)
    flag = FlagParams()
    loaded = flag_commit(0.02, flag_origin(flag), flag)
    eps, _z, residual, iterations = newton_solve(500.0, 0.0, niti)
    forward = monotonic_forward()
    sensitivity = parameter_sensitivity(forward, niti)
    energy = helmholtz_free_energy(0.02, forward_z, niti)
    work = discrete_dissipation(0.0, 0.02, 0.0, forward_z, 0.0, forward_stress, niti)
    static = static_displacement()
    imposed = imposed_forces()
    values = {
        "bar_stress_MPa": bar["stress_MPa"],
        "bar_strain": bar["strain"],
        "bar_extension_m": bar["extension_m"],
        "elastic_energy_MJ_per_m3": bar["energy_MJ_per_m3"],
        "shear_modulus_MPa": shear_modulus_MPa(elastic),
        "bulk_modulus_MPa": bulk_modulus_MPa(elastic),
        "lame_lambda_MPa": lame_lambda_MPa(elastic),
        "principal_major_MPa": major,
        "principal_minor_MPa": minor,
        "stiffness_symmetric": 1.0 if matrix_is_symmetric(stiffness_3d(elastic)) else 0.0,
        "plane_stress_symmetric": 1.0 if matrix_is_symmetric(plane_stress_matrix(elastic)) else 0.0,
        "plastic_stress_MPa": plastic_stress,
        "plastic_strain_internal": plastic_state.plastic_strain,
        "plastic_tangent_MPa": plastic_tangent,
        "plastic_yield_residual_MPa": yield_function(plastic_stress, plastic_state, PlasticParams()),
        "forward_stress_MPa": forward_stress,
        "forward_z": forward_z,
        "forward_tangent_MPa": forward_tangent,
        "analytical_forward_tangent_MPa": forward_tangent_MPa(niti),
        "completion_strain": completion_strain(niti),
        "saturated_stress_MPa": saturated_stress,
        "saturated_z": saturated_z,
        "saturated_tangent_MPa": saturated_tangent,
        "energy_matches_stress": 1.0 if abs(stress_from_energy(0.02, forward_z, niti) - forward_stress) < 1e-8 else 0.0,
        "free_energy_MJ_per_m3": energy,
        "increment_dissipation_MJ_per_m3": work,
        "tangent_rel_error": max_relative_tangent_error(niti),
        "newton_strain": eps,
        "newton_iterations": float(iterations),
        "newton_residual_abs_MPa": abs(residual),
        "flag_k2_MPa": flag.k2_MPa,
        "flag_beta": flag.beta,
        "flag_gap_MPa": flag.gap_MPa,
        "flag_initial_reverse_MPa": flag.initial_reverse_MPa,
        "flag_loaded_stress_MPa": loaded.stress,
        "flag_loaded_lower_MPa": loaded.lower_stress_pos,
        "flag_eps_bear": flag.eps_bear,
        "elastic_force_N": imposed["elastic_N"],
        "bilinear_force_N": imposed["bilinear_N"],
        "superelastic_force_N": imposed["superelastic_N"],
        "static_elastic_m": static["elastic_m"],
        "static_bilinear_m": static["bilinear_m"],
        "static_superelastic_m": static["superelastic_m"],
        "static_bilinear_residual_N": static["bilinear_residual_N"],
        "recovered_modulus_MPa": elastic_modulus([0.001, 0.002], [200.0, 400.0]),
        "forward_as_sensitivity_MPa": sensitivity["sigma_As"],
        "bar_modulus_MPa": BAR_E_MPA,
        "plastic_yield_MPa": PLASTIC_YIELD_MPA,
        "bilinear_hardening_MPa": BILINEAR_H_MPA,
    }
    if stored is None:
        stored = stored_interval_facts(load_stored_identification(course_root() / "data" / "stored_identification.json"))
    values.update(stored)
    return values


def course_root() -> Path:
    return Path(__file__).resolve().parents[2]
