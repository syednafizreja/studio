"""Identify two NiTi thresholds and size a one-dimensional wire.

The forward model is Course 11 niti_update. Observations in this module are
synthetic teaching data made by that same model. Recovering them is not a
coupon calibration. The wire is not a damper and not a certified design.

pymoo minimises both objectives. An inequality is feasible when it is <= 0.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

COURSE11 = Path(__file__).resolve().parents[3] / "11-computational-materials" / "python"
if str(COURSE11) not in sys.path:
    sys.path.insert(0, str(COURSE11))

from academy_materials.parameters import NiTiParams  # noqa: E402
from academy_materials.superelastic import stress_history  # noqa: E402

DENSITY_KG_PER_M3 = 6450.0
SYNTHETIC = "Synthetic teaching data, not experimental measurements."


def closed_cycle(amplitude: float, samples: int = 41) -> list[float]:
    if amplitude <= 0.0 or samples < 5:
        raise ValueError("amplitude and sample count must be positive")
    half = samples // 2
    rising = [amplitude * i / half for i in range(half + 1)]
    return rising + list(reversed(rising[:-1]))


def net_work_MPa(strain: list[float], stress: list[float]) -> float:
    """Trapezoidal integral of stress d(strain). Units are MPa, or MJ/m^3."""

    total = 0.0
    for index in range(1, len(strain)):
        total += 0.5 * (stress[index] + stress[index - 1]) * (strain[index] - strain[index - 1])
    return total


def _with_thresholds(base: NiTiParams, sigma_ms: float, sigma_af: float) -> NiTiParams:
    return NiTiParams(
        base.E,
        base.eps_L,
        sigma_ms,
        sigma_ms + base.H_f,
        sigma_af + base.H_r,
        sigma_af,
    )


def _paired(strain: list[float], stress: list[float]) -> None:
    if len(strain) == 0 or len(strain) != len(stress):
        raise ValueError("strain and stress must be non-empty and the same length")
    for value in list(strain) + list(stress):
        if not math.isfinite(float(value)):
            raise ValueError("strain and stress must be finite")


def fit_two_thresholds(strain: list[float], stress: list[float], base: NiTiParams) -> dict[str, float]:
    """Bounded least squares for sigma_Ms and sigma_Af.

    H_f and H_r stay at the base values, so sigma_Mf and sigma_As move with
    the two free thresholds. E and eps_L stay fixed. A monotonic path does
    not see sigma_Af. The strain list must include unloading.
    """

    from scipy.optimize import least_squares

    _paired(strain, stress)
    scale = max(abs(value) for value in stress)
    if scale <= 0.0:
        raise ValueError("stress scale is zero")
    observed = np.asarray(stress, dtype=float)

    def residual(candidate: np.ndarray) -> np.ndarray:
        trial = _with_thresholds(base, float(candidate[0]), float(candidate[1]))
        predicted, _, _ = stress_history(strain, trial)
        return (np.asarray(predicted, dtype=float) - observed) / scale

    fitted = least_squares(
        residual,
        np.array([base.sigma_Ms, base.sigma_Af], dtype=float),
        bounds=(np.array([200.0, 40.0]), np.array([600.0, 300.0])),
    )
    if not fitted.success or not all(math.isfinite(float(value)) for value in fitted.x):
        raise RuntimeError(fitted.message)
    sigma_ms = float(fitted.x[0])
    sigma_af = float(fitted.x[1])
    if not 200.0 <= sigma_ms <= 600.0 or not 40.0 <= sigma_af <= 300.0:
        raise RuntimeError("fitted thresholds left the stated bounds")
    trial = _with_thresholds(base, sigma_ms, sigma_af)
    if trial.H_f <= 0.0 or trial.H_r <= 0.0 or not trial.sigma_Ms > trial.sigma_As:
        raise RuntimeError("fitted thresholds broke the signed-martensite order")
    predicted, _, _ = stress_history(strain, trial)
    error = np.asarray(predicted, dtype=float) - observed
    return {
        "sigma_Ms": sigma_ms,
        "sigma_Af": sigma_af,
        "rmse_MPa": float(np.sqrt(np.mean(error**2))),
        "mae_MPa": float(np.mean(np.abs(error))),
        "max_abs_MPa": float(np.max(np.abs(error))),
        "cost": float(fitted.cost),
        "nfev": float(fitted.nfev),
        "provenance": 1.0,
    }


def prediction_errors(strain: list[float], stress: list[float], params: NiTiParams) -> dict[str, float]:
    predicted, _, _ = stress_history(strain, params)
    error = np.asarray(predicted, dtype=float) - np.asarray(stress, dtype=float)
    return {
        "rmse_MPa": float(np.sqrt(np.mean(error**2))),
        "mae_MPa": float(np.mean(np.abs(error))),
        "max_abs_MPa": float(np.max(np.abs(error))),
    }


def holdout_amplitudes(base: NiTiParams | None = None) -> dict[str, float]:
    """Fit 0.03 and score 0.045. Both histories are synthetic and noiseless.

    The training RMSE is not the holdout RMSE.
    """

    base = NiTiParams() if base is None else base
    train = closed_cycle(0.03)
    exam = closed_cycle(0.045)
    train_stress, _, _ = stress_history(train, base)
    exam_stress, _, _ = stress_history(exam, base)
    start = NiTiParams(base.E, base.eps_L, 340.0, 340.0 + base.H_f, 80.0 + base.H_r, 80.0)
    fitted = fit_two_thresholds(train, train_stress, start)
    model = _with_thresholds(base, fitted["sigma_Ms"], fitted["sigma_Af"])
    held = prediction_errors(exam, exam_stress, model)
    return {
        "sigma_Ms": fitted["sigma_Ms"],
        "sigma_Af": fitted["sigma_Af"],
        "train_rmse_MPa": fitted["rmse_MPa"],
        "holdout_rmse_MPa": held["rmse_MPa"],
        "holdout_max_abs_MPa": held["max_abs_MPa"],
        "synthetic": 1.0,
    }


def threshold_jacobian(strain: list[float], params: NiTiParams, step_MPa: float = 1.0) -> np.ndarray:
    """Columns are d(stress)/d(sigma_Ms) and d(stress)/d(sigma_Af), per MPa.

    The strain order is the order supplied. Two finite singular values on a
    closed cycle do not identify E, eps_L, or the two hardening slopes.
    """

    if step_MPa <= 0.0:
        raise ValueError("Jacobian step must be positive")
    _paired(strain, [0.0] * len(strain))
    base, _, _ = stress_history(strain, params)
    columns = []
    for delta_ms, delta_af in ((step_MPa, 0.0), (0.0, step_MPa)):
        trial = _with_thresholds(params, params.sigma_Ms + delta_ms, params.sigma_Af + delta_af)
        predicted, _, _ = stress_history(strain, trial)
        columns.append((np.asarray(predicted, dtype=float) - np.asarray(base, dtype=float)) / step_MPa)
    return np.column_stack(columns)


def singular_values(strain: list[float], params: NiTiParams, step_MPa: float = 1.0) -> dict[str, float]:
    """Singular values of the two-column stress Jacobian.

    A tiny second value means the two thresholds are not separated by this path.
    """

    matrix = threshold_jacobian(strain, params, step_MPa)
    values = np.linalg.svd(matrix, compute_uv=False)
    largest = float(values[0])
    smallest = float(values[-1])
    return {
        "largest": largest,
        "smallest": smallest,
        "condition": largest / smallest if smallest > 0.0 else float("inf"),
    }


def jacobian_step_study(strain: list[float], params: NiTiParams, steps: tuple[float, ...] = (0.1, 1.0, 10.0)) -> list[dict[str, float]]:
    """Singular values at several threshold steps. A stable pair is not global identifiability."""

    return [singular_values(strain, params, step) for step in steps]


def whole_history_offset_ensemble(strain: list[float], params: NiTiParams, members: int = 12, noise_MPa: float = 2.0, seed: int = 11) -> dict[str, float]:
    """Refit after adding one offset to every stress in a synthetic history.

    The offset is a common-mode measurement bias, not a draw of a new cycle.
    Every point moves by the same amount, so the ensemble shows how a level
    shift moves the two thresholds. It is not a bootstrap of repeated tests,
    not a population distribution, and not a confidence interval.
    """

    import random

    clean, _, _ = stress_history(strain, params)
    rng = random.Random(seed)
    found_ms = []
    found_af = []
    for _ in range(members):
        shift = rng.uniform(-noise_MPa, noise_MPa)
        noisy = [value + shift for value in clean]
        fitted = fit_two_thresholds(strain, noisy, params)
        found_ms.append(fitted["sigma_Ms"])
        found_af.append(fitted["sigma_Af"])
    return {
        "members": float(members),
        "sigma_Ms_low": min(found_ms),
        "sigma_Ms_high": max(found_ms),
        "sigma_Af_low": min(found_af),
        "sigma_Af_high": max(found_af),
        "synthetic_envelope": 1.0,
        "kind": 1.0,
    }


def cycle_bootstrap(strain: list[float], params: NiTiParams, members: int = 12, noise_MPa: float = 2.0, seed: int = 11) -> dict[str, float]:
    """Deprecated name for whole_history_offset_ensemble. Not a cycle bootstrap."""

    return whole_history_offset_ensemble(strain, params, members, noise_MPa, seed)


def stress_envelope(strain: list[float], params: NiTiParams, ms_shifts: tuple[float, ...] = (-20.0, 0.0, 20.0)) -> dict[str, list[float]]:
    """Three deterministic threshold shifts. Not a probability interval."""

    curves = []
    for shift in ms_shifts:
        trial = _with_thresholds(params, params.sigma_Ms + shift, params.sigma_Af)
        predicted, _, _ = stress_history(strain, trial)
        curves.append(predicted)
    stacked = np.asarray(curves, dtype=float)
    return {"low": stacked.min(axis=0).tolist(), "high": stacked.max(axis=0).tolist()}


def wire_metrics(length_m: float, area_mm2: float, amplitude: float, params: NiTiParams) -> dict[str, float]:
    if length_m <= 0.0 or area_mm2 <= 0.0 or amplitude <= 0.0:
        raise ValueError("length, area, and amplitude must be positive")
    strain = closed_cycle(amplitude, 21)
    stress, fractions, _ = stress_history(strain, params)
    if any(abs(value) > 1.0 + 1e-9 for value in fractions):
        raise RuntimeError("martensite fraction left [-1, 1]")
    area_m2 = area_mm2 * 1.0e-6
    volume = area_m2 * length_m
    work = net_work_MPa(strain, stress)
    peak = max(stress)
    # work is MPa, which is MJ/m^3. Times volume in m^3 gives MJ, times 1e6 gives J.
    return {
        "volume_m3": volume,
        "mass_kg": DENSITY_KG_PER_M3 * volume,
        "energy_J": work * 1.0e6 * volume,
        "force_N": peak * area_mm2,
        "peak_stress_MPa": peak,
        "work_MPa": work,
    }


def run_wire_nsga(seed: int = 11, population: int = 12, generations: int = 8, force_min_N: float = 400.0, params: NiTiParams | None = None) -> dict[str, object]:
    """Minimise mass and maximise cycle energy of one axial wire.

    The second objective is stored as minus energy so pymoo minimises it.
    g_force = force_min - force. Feasible means g_force <= 0.
    params is the constitutive object used for every candidate. The default
    is the classroom NiTiParams. A calibrated object must be passed in.
    Passing it does not make the search a robust design.
    """

    from pymoo.algorithms.moo.nsga2 import NSGA2
    from pymoo.core.problem import ElementwiseProblem
    from pymoo.optimize import minimize

    params = NiTiParams() if params is None else params

    class Wire(ElementwiseProblem):
        def __init__(self) -> None:
            super().__init__(
                n_var=3,
                n_obj=2,
                n_ieq_constr=1,
                xl=np.array([0.20, 0.5, 0.015]),
                xu=np.array([1.00, 4.0, 0.045]),
            )

        def _evaluate(self, x, out, *args, **kwargs):
            metrics = wire_metrics(float(x[0]), float(x[1]), float(x[2]), params)
            out["F"] = [metrics["mass_kg"], -metrics["energy_J"]]
            out["G"] = [force_min_N - metrics["force_N"]]

    algorithm = NSGA2(pop_size=population)
    result = minimize(Wire(), algorithm, ("n_gen", generations), seed=seed, verbose=False)
    design = np.asarray(result.X, dtype=float)
    front = np.asarray(result.F, dtype=float)
    gaps = None if result.G is None else np.asarray(result.G, dtype=float)
    if design.ndim == 1:
        design = design.reshape(1, -1)
        front = front.reshape(1, -1)
        if gaps is not None:
            gaps = gaps.reshape(1, -1)
    return {
        "X": design,
        "F": front,
        "G": gaps,
        "seed": seed,
        "population": population,
        "generations": generations,
        "force_min_N": force_min_N,
        "provenance": SYNTHETIC,
        "sigma_Ms": params.sigma_Ms,
        "sigma_Af": params.sigma_Af,
    }


def calibrate_then_search(seed: int = 11) -> dict[str, object]:
    """Fit the two thresholds on a synthetic 0.03 cycle and search with that object.

    The training path is generated by the classroom model. The search does
    not rebuild NiTiParams() after the fit.
    """

    classroom = NiTiParams()
    train = closed_cycle(0.03)
    observed, _, _ = stress_history(train, classroom)
    start = NiTiParams(classroom.E, classroom.eps_L, 340.0, 340.0 + classroom.H_f, 80.0 + classroom.H_r, 80.0)
    fitted = fit_two_thresholds(train, observed, start)
    identified = _with_thresholds(classroom, fitted["sigma_Ms"], fitted["sigma_Af"])
    search = run_wire_nsga(seed=seed, params=identified)
    point = search["X"][0]
    metrics = wire_metrics(float(point[0]), float(point[1]), float(point[2]), identified)
    return {
        "identified": identified,
        "sigma_Ms": fitted["sigma_Ms"],
        "sigma_Af": fitted["sigma_Af"],
        "train_rmse_MPa": fitted["rmse_MPa"],
        "search": search,
        "metrics": metrics,
        "provenance": SYNTHETIC,
        "seed": seed,
    }
