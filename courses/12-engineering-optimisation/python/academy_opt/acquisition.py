"""Upper confidence bound. Arithmetic only. Not a calibrated interval."""

from __future__ import annotations

from academy_opt.classroom import KAPPA, upper_confidence_bound


def ucb(mean: float, std: float, kappa: float = KAPPA) -> float:
    return upper_confidence_bound(mean, std, kappa)


def harmful_screen(mean: float, std: float, limit: float, kappa: float = KAPPA) -> dict[str, float | bool]:
    """A harmful response is screened by mu + kappa sigma <= limit.

    Maximising a benefit would rank mu + kappa sigma in the other direction.
    Neither use makes kappa = 1.96 a calibrated 95 percent bound.
    """
    bound = ucb(mean, std, kappa)
    return {
        "ucb": bound,
        "mean_calls_safe": float(mean) <= float(limit),
        "ucb_calls_safe": bound <= float(limit),
    }
