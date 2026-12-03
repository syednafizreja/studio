"""Least-squares identification on synthetic observations.

Recovering a parameter from data that the same model generated is not an
experiment. A forward-only path does not identify the reverse thresholds.
"""

from __future__ import annotations

import math

from .parameters import NiTiParams
from .superelastic import niti_update, stress_history


def elastic_modulus(strain: list[float], stress: list[float]) -> float:
    denominator = sum(value * value for value in strain)
    if denominator <= 0.0:
        raise ValueError("strain samples must not all be zero")
    return sum(left * right for left, right in zip(strain, stress)) / denominator


def recover_sigma_ms(strain: list[float], stress: list[float], params: NiTiParams) -> float:
    """One-parameter recovery. Every parameter except sigma_Ms stays fixed.

    SciPy's least_squares minimises the exact return-map residual. It does not
    replace the constitutive update, and the observations here are synthetic.
    """

    import numpy as np
    from scipy.optimize import least_squares

    def residual(candidate: np.ndarray) -> np.ndarray:
        value = float(candidate[0])
        trial = NiTiParams(
            params.E,
            params.eps_L,
            value,
            value + params.H_f,
            params.sigma_As,
            params.sigma_Af,
        )
        predicted, _, _ = stress_history(strain, trial)
        return np.asarray(predicted, dtype=float) - np.asarray(stress, dtype=float)

    fitted = least_squares(residual, np.array([360.0]), bounds=(250.0, 500.0))
    return float(fitted.x[0])


def parameter_sensitivity(strain: list[float], params: NiTiParams, step: float = 1.0) -> dict[str, float]:
    """Root-mean-square change in stress when one threshold moves by step MPa.

    eps_L moves by 0.001. A near-zero value means that path does not see the parameter.
    """

    base, _, _ = stress_history(strain, params)
    probes = {
        "sigma_Ms": NiTiParams(params.E, params.eps_L, params.sigma_Ms + step, params.sigma_Mf, params.sigma_As, params.sigma_Af),
        "sigma_As": NiTiParams(params.E, params.eps_L, params.sigma_Ms, params.sigma_Mf, params.sigma_As + step, params.sigma_Af),
        "sigma_Af": NiTiParams(params.E, params.eps_L, params.sigma_Ms, params.sigma_Mf, params.sigma_As, params.sigma_Af + step),
        "eps_L": NiTiParams(params.E, params.eps_L + 0.001, params.sigma_Ms, params.sigma_Mf, params.sigma_As, params.sigma_Af),
    }
    scores = {}
    for name, trial in probes.items():
        predicted, _, _ = stress_history(strain, trial)
        scores[name] = math.sqrt(sum((a - b) ** 2 for a, b in zip(predicted, base)) / len(base))
    return scores


def monotonic_forward(count: int = 41) -> list[float]:
    return [0.03 * i / (count - 1) for i in range(count)]


def nested_cycle(count: int = 241) -> list[float]:
    values = []
    for i in range(count):
        phase = i / (count - 1)
        amplitude = 0.06 * (0.25 + 0.75 * phase)
        values.append(amplitude * math.sin(2.0 * math.pi * 5.0 * phase))
    return values
