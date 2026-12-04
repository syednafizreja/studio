"""A sample frequency is not a reliability proof."""

from __future__ import annotations

from academy_opt.classroom import monte_carlo


def exceedance(seed: int = 7, samples: int = 64, limit_MPa: float | None = None) -> dict[str, float]:
    draw = monte_carlo(seed=seed, samples=samples)
    if limit_MPa is None:
        return draw
    # The stored exceedance uses the classroom limit. A different limit is a new draw.
    from academy_opt.beam import B_REF_M, D_REF_M, peak_stress_MPa
    from academy_opt.classroom import lcg_unit

    state = int(seed)
    exceed = 0
    for _ in range(samples):
        unit, state = lcg_unit(state)
        live = 20000.0 + 40000.0 * unit
        if peak_stress_MPa(B_REF_M, D_REF_M, live) > float(limit_MPa):
            exceed += 1
    return {
        "exceedance": exceed / samples,
        "exceedance_count": float(exceed),
        "samples": float(samples),
        "mean_MPa": draw["mean_MPa"],
        "quantile90_MPa": draw["quantile90_MPa"],
    }


def chance_gap(exceedance_rate: float, alpha: float) -> float:
    """Positive when the estimated failure rate exceeds alpha.

    The estimate is P_hat[g > 0]. A requirement P[g <= 0] >= 1 - alpha
    is missed when the estimate exceeds alpha. A small sample can miss it
    by luck, or appear to pass by luck.
    """
    if not 0.0 <= float(alpha) <= 1.0:
        raise ValueError("alpha must lie between 0 and 1")
    return float(exceedance_rate) - float(alpha)
