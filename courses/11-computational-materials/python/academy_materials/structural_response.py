"""One spring. The material law is the only thing that changes.

Force in newtons is stress in MPa times area in square millimetres.
Imposed displacement divides by the spring length to give strain.
This oscillator is not the diagrid frame and it does not call OpenSees.
"""

from __future__ import annotations

from .parameters import (
    BILINEAR_H_MPA,
    NiTiParams,
    PLASTIC_YIELD_MPA,
    STRUCT_AREA_MM2,
    STRUCT_DISPLACEMENT_M,
    STRUCT_FORCE_N,
    STRUCT_LENGTH_M,
)
from .return_mapping import PlasticState, plastic_update
from .parameters import PlasticParams
from .superelastic import newton_solve, niti_update


def force_from_stress(stress_MPa: float, area_mm2: float = STRUCT_AREA_MM2) -> float:
    return stress_MPa * area_mm2


def imposed_forces(displacement_m: float = STRUCT_DISPLACEMENT_M) -> dict[str, float]:
    strain = displacement_m / STRUCT_LENGTH_M
    elastic = NiTiParams().E * strain
    plastic_stress, _, _ = plastic_update(
        strain,
        PlasticState(),
        PlasticParams(NiTiParams().E, PLASTIC_YIELD_MPA, BILINEAR_H_MPA),
    )
    super_stress, _, _ = niti_update(strain, 0.0, NiTiParams())
    return {
        "strain": strain,
        "elastic_N": force_from_stress(elastic),
        "bilinear_N": force_from_stress(plastic_stress),
        "superelastic_N": force_from_stress(super_stress),
    }


def static_displacement(target_force_N: float = STRUCT_FORCE_N) -> dict[str, float]:
    """Displacement at which the spring force equals the target. Equilibrium residual is numerical."""

    target_stress = target_force_N / STRUCT_AREA_MM2
    elastic = target_stress / NiTiParams().E * STRUCT_LENGTH_M
    plastic_params = PlasticParams(NiTiParams().E, PLASTIC_YIELD_MPA, BILINEAR_H_MPA)
    # Scalar Newton on the bilinear law. The tangent is d(force)/d(displacement).
    displacement = 0.0
    state = PlasticState()
    for _ in range(8):
        strain = displacement / STRUCT_LENGTH_M
        stress, state, tangent = plastic_update(strain, PlasticState(), plastic_params)
        residual = force_from_stress(stress) - target_force_N
        if abs(residual) < 1e-8:
            break
        stiffness = tangent * STRUCT_AREA_MM2 / STRUCT_LENGTH_M
        displacement -= residual / stiffness
    bilinear = displacement
    eps, _, residual, iterations = newton_solve(target_stress, 0.0, NiTiParams())
    return {
        "elastic_m": elastic,
        "bilinear_m": bilinear,
        "superelastic_m": eps * STRUCT_LENGTH_M,
        "superelastic_residual_MPa": residual,
        "superelastic_iterations": float(iterations),
        "bilinear_residual_N": force_from_stress(
            plastic_update(bilinear / STRUCT_LENGTH_M, PlasticState(), plastic_params)[0]
        )
        - target_force_N,
    }
