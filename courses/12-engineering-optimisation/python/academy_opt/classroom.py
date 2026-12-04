"""Deterministic classroom numbers shared with the JavaScript laboratories.

The page does not import this file. js/opt.js repeats these steps.
A change here has to be repeated there, and the node test compares them.
"""

from __future__ import annotations

import math

from academy_opt.beam import (
    B_MAX_M,
    B_MIN_M,
    B_REF_M,
    D_MAX_M,
    D_MIN_M,
    D_REF_M,
    DEFLECTION_LIMIT_M,
    STRESS_LIMIT_MPA,
    carbon_kgco2e,
    mass_kg,
    peak_stress_MPa,
    response,
    self_weight_N_per_m,
    stress_depth_slope_MPa_per_m,
)

FD_STEP_M = 1.0e-4
GP_LENGTH_M = 0.08
GP_NOISE = 1.0e-6
GP_QUERY_M = 0.36
GP_OUTSIDE_M = 0.08
MC_SEED = 7
MC_SAMPLES = 64
KAPPA = 1.96
DATASET_ROWS = 80
TEACHING_POPULATION = 16
TEACHING_GENERATIONS = 12

# Truth, predictive mean, predictive standard deviation, all in MPa.
# Chosen so the band mu +/- 1.96 sigma is not a 95 percent cover of these rows.
COVERAGE_ROWS = (
    (90.0, 92.0, 6.0),
    (100.0, 101.0, 4.0),
    (88.0, 90.0, 5.0),
    (110.0, 108.0, 7.0),
    (95.0, 97.0, 3.0),
    (102.0, 100.0, 8.0),
    (80.0, 84.0, 5.0),
    (115.0, 112.0, 6.0),
    (99.0, 99.5, 2.0),
    (105.0, 103.0, 4.0),
    (70.0, 86.0, 3.0),
    (130.0, 100.0, 4.0),
    (140.0, 110.0, 5.0),
    (125.0, 112.0, 4.0),
    (118.0, 116.0, 6.0),
    (92.0, 94.0, 5.0),
    (108.0, 107.0, 3.5),
    (86.0, 89.0, 4.5),
    (150.0, 121.0, 2.0),
    (97.0, 96.0, 5.5),
)


def scale_unit(value: float, low: float, high: float) -> float:
    if high <= low:
        raise ValueError("upper bound must exceed the lower bound")
    return (float(value) - float(low)) / (float(high) - float(low))


def lcg_next(state: int) -> int:
    return (1664525 * int(state) + 1013904223) & 0xFFFFFFFF


def lcg_unit(state: int) -> tuple[float, int]:
    nxt = lcg_next(state)
    return nxt / 4294967296.0, nxt


def central_difference_MPa_per_m(breadth_m: float, depth_m: float, step_m: float = FD_STEP_M) -> float:
    step = float(step_m)
    if not math.isfinite(step) or step <= 0.0:
        raise ValueError("finite-difference step must be a finite positive length")
    if depth_m <= step:
        raise ValueError("depth must stay positive on both sides of the step")
    above = peak_stress_MPa(breadth_m, depth_m + step)
    below = peak_stress_MPa(breadth_m, depth_m - step)
    return (above - below) / (2.0 * step)


def gradient_step(start: float = 0.1, rate: float = 0.2, centre: float = 0.4) -> float:
    """One gradient step on f(x) = (x - centre)^2."""
    slope = 2.0 * (float(start) - float(centre))
    return float(start) - float(rate) * slope


def kkt_bound_multiplier() -> float:
    """Multiplier for minimise (x + 1)^2 subject to -x <= 0.

    The minimum on x >= 0 is x = 0. Stationarity is 2(x + 1) - lambda = 0.
    """
    return 2.0


def factorial_count() -> int:
    return 4


def _population_variance(values: list[float]) -> tuple[float, float]:
    mean = sum(values) / len(values)
    variance = sum((item - mean) ** 2 for item in values) / len(values)
    return mean, variance


def _kernel(left: float, right: float, signal: float, length: float) -> float:
    diff = (left - right) / length
    return signal * math.exp(-0.5 * diff * diff)


def _cholesky(matrix: list[list[float]]) -> list[list[float]]:
    size = len(matrix)
    lower = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(i + 1):
            total = matrix[i][j]
            for k in range(j):
                total -= lower[i][k] * lower[j][k]
            if i == j:
                if total <= 0.0:
                    raise RuntimeError("teaching covariance is not positive definite")
                lower[i][j] = math.sqrt(total)
            else:
                lower[i][j] = total / lower[j][j]
    return lower


def _forward(lower: list[list[float]], rhs: list[float]) -> list[float]:
    solved = [0.0] * len(rhs)
    for i, value in enumerate(rhs):
        total = value
        for k in range(i):
            total -= lower[i][k] * solved[k]
        solved[i] = total / lower[i][i]
    return solved


def _back(lower: list[list[float]], rhs: list[float]) -> list[float]:
    solved = [0.0] * len(rhs)
    for i in range(len(rhs) - 1, -1, -1):
        total = rhs[i]
        for k in range(i + 1, len(rhs)):
            total -= lower[k][i] * solved[k]
        solved[i] = total / lower[i][i]
    return solved


def teaching_gp(query_m: float, breadth_m: float = B_REF_M) -> dict[str, float]:
    """One-dimensional noiseless-looking GP on depth, at fixed breadth.

    The kernel is a squared exponential with a fixed length. It is a
    classroom predictor so the browser can repeat the arithmetic. It is
    not the scikit-learn Matern model used in the project script.
    """
    depths = [0.16, 0.24, 0.32, 0.40, 0.48]
    stresses = [peak_stress_MPa(breadth_m, depth) for depth in depths]
    prior, signal = _population_variance(stresses)
    if signal <= 0.0:
        raise RuntimeError("teaching stresses must vary with depth")
    size = len(depths)
    covariance = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            covariance[i][j] = _kernel(depths[i], depths[j], signal, GP_LENGTH_M)
            if i == j:
                covariance[i][j] += GP_NOISE
    lower = _cholesky(covariance)
    alpha = _back(lower, _forward(lower, [value - prior for value in stresses]))
    column = [_kernel(depth, query_m, signal, GP_LENGTH_M) for depth in depths]
    mean = prior + sum(weight * coefficient for weight, coefficient in zip(column, alpha))
    solved = _back(lower, _forward(lower, column))
    variance = _kernel(query_m, query_m, signal, GP_LENGTH_M) - sum(
        weight * coefficient for weight, coefficient in zip(column, solved)
    )
    if variance < 0.0 and variance > -1.0e-8:
        variance = 0.0
    if variance < 0.0:
        raise RuntimeError("teaching predictive variance became negative")
    truth = peak_stress_MPa(breadth_m, query_m)
    return {
        "mean_MPa": mean,
        "std_MPa": math.sqrt(variance),
        "truth_MPa": truth,
        "abs_error_MPa": abs(truth - mean),
    }


def _r2(truth: list[float], predicted: list[float]) -> float:
    mean = sum(truth) / len(truth)
    residual = sum((left - right) ** 2 for left, right in zip(truth, predicted))
    total = sum((value - mean) ** 2 for value in truth)
    if total == 0.0:
        return 1.0 if residual == 0.0 else 0.0
    return 1.0 - residual / total


def sibling_table() -> tuple[list[int], list[float]]:
    """Four groups of four related designs. Group means dominate the response."""
    groups: list[int] = []
    values: list[float] = []
    means = (100.0, 220.0, 310.0, 430.0)
    for group, centre in enumerate(means):
        for within in range(4):
            groups.append(group)
            values.append(centre + float(within))
    return groups, values


def _predict_grouped(train: list[int], test: list[int], groups: list[int], values: list[float]) -> list[float]:
    buckets: dict[int, list[float]] = {}
    for index in train:
        buckets.setdefault(groups[index], []).append(values[index])
    fallback = sum(values[index] for index in train) / len(train)
    predicted = []
    for index in test:
        bucket = buckets.get(groups[index])
        if bucket is None:
            predicted.append(fallback)
        else:
            predicted.append(sum(bucket) / len(bucket))
    return predicted


def split_scores() -> dict[str, float]:
    """Random holdouts keep a sibling in training. The grouped holdout does not."""
    groups, values = sibling_table()
    random_test = [3, 7, 11, 15]
    random_train = [index for index in range(16) if index not in random_test]
    grouped_test = [12, 13, 14, 15]
    grouped_train = list(range(12))
    random_pred = _predict_grouped(random_train, random_test, groups, values)
    grouped_pred = _predict_grouped(grouped_train, grouped_test, groups, values)
    return {
        "random_r2": _r2([values[index] for index in random_test], random_pred),
        "grouped_r2": _r2([values[index] for index in grouped_test], grouped_pred),
        "random_test_count": float(len(random_test)),
        "grouped_test_count": float(len(grouped_test)),
        "random_train_count": float(len(random_train)),
        "grouped_train_count": float(len(grouped_train)),
    }


def coverage_report(limit_MPa: float = STRESS_LIMIT_MPA) -> dict[str, float]:
    covered = 0
    false_safe = 0
    false_conservative = 0
    for truth, mean, std in COVERAGE_ROWS:
        if abs(truth - mean) <= KAPPA * std:
            covered += 1
        called_safe = (mean + KAPPA * std) <= limit_MPa
        actually_safe = truth <= limit_MPa
        if called_safe and not actually_safe:
            false_safe += 1
        if (not called_safe) and actually_safe:
            false_conservative += 1
    count = len(COVERAGE_ROWS)
    return {
        "coverage": covered / count,
        "covered_count": float(covered),
        "row_count": float(count),
        "false_safe_count": float(false_safe),
        "false_conservative_count": float(false_conservative),
    }


def upper_confidence_bound(mean: float, std: float, kappa: float = KAPPA) -> float:
    if std < 0.0:
        raise ValueError("a standard deviation cannot be negative")
    if kappa < 0.0:
        raise ValueError("kappa cannot be negative in this course")
    return float(mean) + float(kappa) * float(std)


def pareto_count() -> int:
    """Non-dominated designs on a 3 by 3 grid. Both carbon and stress are minimised."""
    points = []
    for breadth in (0.08, 0.14, 0.22):
        for depth in (0.18, 0.32, 0.50):
            points.append((carbon_kgco2e(breadth, depth), peak_stress_MPa(breadth, depth)))
    count = 0
    for carbon, stress in points:
        dominated = False
        for other_carbon, other_stress in points:
            if other_carbon <= carbon and other_stress <= stress:
                if other_carbon < carbon or other_stress < stress:
                    dominated = True
                    break
        if not dominated:
            count += 1
    return count


def monte_carlo(seed: int = MC_SEED, samples: int = MC_SAMPLES) -> dict[str, float]:
    """Uniform live-load box at the reference section. The box is an assumption."""
    if samples < 2:
        raise ValueError("monte carlo needs at least two samples")
    state = int(seed)
    stresses = []
    for _ in range(samples):
        unit, state = lcg_unit(state)
        live = 20000.0 + 40000.0 * unit
        stresses.append(peak_stress_MPa(B_REF_M, D_REF_M, live))
    ordered = sorted(stresses)
    index = int(math.floor(0.9 * (samples - 1)))
    exceed = sum(value > STRESS_LIMIT_MPA for value in stresses)
    return {
        "mean_MPa": sum(stresses) / samples,
        "quantile90_MPa": ordered[index],
        "exceedance": exceed / samples,
        "exceedance_count": float(exceed),
        "samples": float(samples),
    }


def accepts_classroom_calibration(empirical_coverage: float, claimed: float, samples: int) -> bool:
    """A classroom gate, not a statistical proof of calibration.

    Fewer than 200 held-out rows cannot pass. A coverage gap above 0.02
    cannot pass. Passing this gate is still not a structural safety case.
    """
    if samples < 200:
        return False
    return abs(float(empirical_coverage) - float(claimed)) <= 0.02


def snapshot() -> dict[str, float]:
    """Every key is a float. The JavaScript twin returns the same keys."""
    base = response(B_REF_M, D_REF_M)
    slope = stress_depth_slope_MPa_per_m(B_REF_M, D_REF_M)
    difference = central_difference_MPa_per_m(B_REF_M, D_REF_M)
    inside = teaching_gp(GP_QUERY_M)
    outside = teaching_gp(GP_OUTSIDE_M)
    scores = split_scores()
    bands = coverage_report()
    draw = monte_carlo()
    query_ucb = upper_confidence_bound(inside["mean_MPa"], inside["std_MPa"], KAPPA)
    return {
        "stress_MPa": base["stress_MPa"],
        "carbon_kgco2e": base["carbon_kgco2e"],
        "deflection_mm": base["deflection_mm"],
        "mass_kg": base["mass_kg"],
        "self_weight_N_per_m": self_weight_N_per_m(B_REF_M, D_REF_M),
        "moment_kNm": base["moment_kNm"],
        "scaled_b": scale_unit(B_REF_M, B_MIN_M, B_MAX_M),
        "scaled_d": scale_unit(D_REF_M, D_MIN_M, D_MAX_M),
        "slope_MPa_per_m": slope,
        "finite_difference_MPa_per_m": difference,
        "slope_gap_MPa_per_m": abs(slope - difference),
        "quadratic_minimizer": 0.4,
        "gradient_step_x": gradient_step(),
        "line_search_x": 0.3,
        "kkt_multiplier": kkt_bound_multiplier(),
        "factorial_count": float(factorial_count()),
        "mc_mean_MPa": draw["mean_MPa"],
        "mc_quantile90_MPa": draw["quantile90_MPa"],
        "mc_exceedance": draw["exceedance"],
        "gp_mean_MPa": inside["mean_MPa"],
        "gp_std_MPa": inside["std_MPa"],
        "gp_abs_error_MPa": inside["abs_error_MPa"],
        "gp_std_outside_MPa": outside["std_MPa"],
        "random_r2": scores["random_r2"],
        "grouped_r2": scores["grouped_r2"],
        "random_test_count": scores["random_test_count"],
        "grouped_test_count": scores["grouped_test_count"],
        "coverage": bands["coverage"],
        "covered_count": bands["covered_count"],
        "false_safe_count": bands["false_safe_count"],
        "false_conservative_count": bands["false_conservative_count"],
        "ucb_MPa": query_ucb,
        "nondominated_count": float(pareto_count()),
        "dataset_rows": float(DATASET_ROWS),
        "teaching_population": float(TEACHING_POPULATION),
        "teaching_generations": float(TEACHING_GENERATIONS),
        "stress_limit_MPa": float(STRESS_LIMIT_MPA),
        "deflection_limit_mm": DEFLECTION_LIMIT_M * 1000.0,
    }
