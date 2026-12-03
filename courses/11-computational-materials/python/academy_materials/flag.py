"""Committed-step reading of OpenSees SelfCentering for zero slip.

Each call commits, which is what a strain driver does after a converged step.
An uncommitted trial inside an OpenSees Newton iteration is not reproduced.
This is not a call to OpenSees, and it is not niti_update.

The branch order follows SelfCenteringMaterial::setTrialStrain in OpenSees
(written by JAE, 2007): the central elastic band, then bearing, then the
upper and lower activation lines. Bearing uses epsBear and rBear.
"""

from __future__ import annotations

from dataclasses import dataclass

from .parameters import FlagParams


@dataclass(frozen=True)
class FlagState:
    activ_pos: float
    activ_neg: float
    upper_strain_pos: float
    lower_strain_pos: float
    upper_stress_pos: float
    lower_stress_pos: float
    upper_strain_neg: float
    lower_strain_neg: float
    upper_stress_neg: float
    lower_stress_neg: float
    strain: float
    stress: float
    tangent: float


def flag_origin(params: FlagParams) -> FlagState:
    act_def = params.sig_act_MPa / params.k1_MPa
    lower_strain = (1.0 - params.beta) * act_def
    lower_stress = (1.0 - params.beta) * params.sig_act_MPa
    return FlagState(
        activ_pos=0.0,
        activ_neg=0.0,
        upper_strain_pos=act_def,
        lower_strain_pos=lower_strain,
        upper_stress_pos=params.sig_act_MPa,
        lower_stress_pos=lower_stress,
        upper_strain_neg=-act_def,
        lower_strain_neg=-lower_strain,
        upper_stress_neg=-params.sig_act_MPa,
        lower_stress_neg=-lower_stress,
        strain=0.0,
        stress=0.0,
        tangent=params.k1_MPa,
    )


def _bear_force(params: FlagParams) -> float:
    act_def = params.sig_act_MPa / params.k1_MPa
    return params.sig_act_MPa + (params.eps_bear - act_def) * params.k2_MPa


def flag_commit(strain: float, state: FlagState, params: FlagParams) -> FlagState:
    if params.eps_slip != 0.0:
        raise ValueError("this reading is only the zero-slip flag")
    k1 = params.k1_MPa
    k2 = params.k2_MPa
    act = params.sig_act_MPa
    beta = params.beta
    band = (1.0 - beta) * act / k1
    bear = _bear_force(params)

    if abs(strain) <= band:
        return FlagState(
            state.activ_pos,
            state.activ_neg,
            state.upper_strain_pos,
            state.lower_strain_pos,
            state.upper_stress_pos,
            state.lower_stress_pos,
            state.upper_strain_neg,
            state.lower_strain_neg,
            state.upper_stress_neg,
            state.lower_stress_neg,
            strain,
            k1 * strain,
            k1,
        )

    if strain >= 0.0:
        if params.eps_bear != 0.0 and strain > params.eps_bear:
            stress = bear + (strain - params.eps_bear) * params.r_bear * k1
            return _copy(state, strain, stress, params.r_bear * k1)
        if state.lower_strain_pos <= strain <= state.upper_strain_pos:
            stress = (strain - state.activ_pos) * k1
            return _copy(state, strain, stress, k1)
        if strain > state.upper_strain_pos:
            upper_stress = state.upper_stress_pos + (strain - state.upper_strain_pos) * k2
            lower_strain = strain - beta * act / k1
            lower_stress = upper_stress - beta * act
            activ = strain - upper_stress / k1
            return FlagState(
                activ,
                state.activ_neg,
                strain,
                lower_strain,
                upper_stress,
                lower_stress,
                state.upper_strain_neg,
                state.lower_strain_neg,
                state.upper_stress_neg,
                state.lower_stress_neg,
                strain,
                upper_stress,
                k2,
            )
        lower_stress = state.lower_stress_pos + (strain - state.lower_strain_pos) * k2
        upper_strain = strain + beta * act / k1
        upper_stress = lower_stress + beta * act
        activ = strain - lower_stress / k1
        return FlagState(
            activ,
            state.activ_neg,
            upper_strain,
            strain,
            upper_stress,
            lower_stress,
            state.upper_strain_neg,
            state.lower_strain_neg,
            state.upper_stress_neg,
            state.lower_stress_neg,
            strain,
            lower_stress,
            k2,
        )

    if params.eps_bear != 0.0 and strain < -params.eps_bear:
        stress = -bear + (strain + params.eps_bear) * params.r_bear * k1
        return _copy(state, strain, stress, params.r_bear * k1)
    if state.upper_strain_neg <= strain <= state.lower_strain_neg:
        stress = (strain - state.activ_neg) * k1
        return _copy(state, strain, stress, k1)
    if strain < state.upper_strain_neg:
        upper_stress = state.upper_stress_neg + (strain - state.upper_strain_neg) * k2
        lower_strain = strain + beta * act / k1
        lower_stress = upper_stress + beta * act
        activ = strain - upper_stress / k1
        return FlagState(
            state.activ_pos,
            activ,
            state.upper_strain_pos,
            state.lower_strain_pos,
            state.upper_stress_pos,
            state.lower_stress_pos,
            strain,
            lower_strain,
            upper_stress,
            lower_stress,
            strain,
            upper_stress,
            k2,
        )
    lower_stress = state.lower_stress_neg + (strain - state.lower_strain_neg) * k2
    upper_strain = strain - beta * act / k1
    upper_stress = lower_stress - beta * act
    activ = strain - lower_stress / k1
    return FlagState(
        state.activ_pos,
        activ,
        state.upper_strain_pos,
        state.lower_strain_pos,
        state.upper_stress_pos,
        state.lower_stress_pos,
        upper_strain,
        strain,
        upper_stress,
        lower_stress,
        strain,
        lower_stress,
        k2,
    )


def _copy(state: FlagState, strain: float, stress: float, tangent: float) -> FlagState:
    return FlagState(
        state.activ_pos,
        state.activ_neg,
        state.upper_strain_pos,
        state.lower_strain_pos,
        state.upper_stress_pos,
        state.lower_stress_pos,
        state.upper_strain_neg,
        state.lower_strain_neg,
        state.upper_stress_neg,
        state.lower_stress_neg,
        strain,
        stress,
        tangent,
    )


def flag_history(strain: list[float], params: FlagParams) -> list[float]:
    state = flag_origin(params)
    stresses = []
    for value in strain:
        state = flag_commit(float(value), state, params)
        stresses.append(state.stress)
    return stresses
