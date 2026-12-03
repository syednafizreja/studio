"""One-dimensional isotropic-hardening return map. Not the NiTi update."""

from __future__ import annotations

from dataclasses import dataclass

from .parameters import PlasticParams


@dataclass(frozen=True)
class PlasticState:
    plastic_strain: float = 0.0
    accumulated: float = 0.0


def plastic_update(
    strain: float,
    state: PlasticState,
    params: PlasticParams,
) -> tuple[float, PlasticState, float]:
    """Return stress in MPa, the new state, and the algorithmic tangent in MPa.

    The yield function is |sigma| - (yield + H * accumulated). H = 0 is perfect
    plasticity and the consistent tangent is then zero. The trial stress uses the
    previous plastic strain. The corrector runs only when the trial yield is positive.
    """

    if params.young_modulus_MPa <= 0.0:
        raise ValueError("Young's modulus must be positive")
    if params.hardening_MPa < 0.0:
        raise ValueError("hardening modulus must be non-negative")
    if state.accumulated < -1e-15:
        raise ValueError("accumulated plastic strain must be non-negative")

    modulus = params.young_modulus_MPa
    trial = modulus * (strain - state.plastic_strain)
    signed = 1.0 if trial >= 0.0 else -1.0
    yield_stress = params.yield_stress_MPa + params.hardening_MPa * state.accumulated
    residual = abs(trial) - yield_stress
    if residual <= 0.0:
        return trial, state, modulus

    increment = residual / (modulus + params.hardening_MPa)
    new_state = PlasticState(
        plastic_strain=state.plastic_strain + signed * increment,
        accumulated=state.accumulated + increment,
    )
    stress = trial - signed * modulus * increment
    if params.hardening_MPa == 0.0:
        tangent = 0.0
    else:
        tangent = modulus * params.hardening_MPa / (modulus + params.hardening_MPa)
    return stress, new_state, tangent


def yield_function(stress: float, state: PlasticState, params: PlasticParams) -> float:
    return abs(stress) - (params.yield_stress_MPa + params.hardening_MPa * state.accumulated)
