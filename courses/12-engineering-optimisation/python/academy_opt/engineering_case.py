"""Surrogate-assisted beam study. The original model is the analytical beam.

The script does not start CalculiX or OpenSees. A beam element would be a
different model, and it is not the diagrid campaign.
"""

from __future__ import annotations

from importlib.metadata import version
import json
from pathlib import Path
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from academy_opt.acquisition import harmful_screen
from academy_opt.beam import (
    STRESS_LIMIT_MPA,
    carbon_kgco2e,
    peak_stress_MPa,
    response,
)
from academy_opt.classroom import KAPPA
from academy_opt.multiobjective import nondominated, run_nsga
from academy_opt.sampling import latin_hypercube
from academy_opt.surrogates import ScaledPair, matern_regressor
from academy_opt.validation import grouped_holdout_metrics, random_holdout_r2
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "beam_doe.csv"
RESULTS = ROOT / "project" / "results.json"
PLOT = ROOT / "project" / "carbon_stress.png"
REPORT = ROOT / "project" / "REPORT.md"
SEEDS = (7, 19, 42)
SAMPLE_COUNT = 32
SAMPLE_SEED = 12


def _groups(depth: np.ndarray) -> np.ndarray:
    labels = pd.qcut(depth, q=4, labels=False, duplicates="drop")
    groups = np.asarray(labels, dtype=int)
    if len(np.unique(groups)) != 4:
        raise RuntimeError("depth values did not form four quartile groups")
    return groups


def _fold_predictor(features: np.ndarray, target: np.ndarray):
    def predict(train_index, test_index):
        scaler = StandardScaler().fit(features[train_index])
        model = matern_regressor(0)
        model.fit(scaler.transform(features[train_index]), target[train_index])
        mean = model.predict(scaler.transform(features[test_index]), return_std=False)
        return mean

    return predict


def _oof_stress(features: np.ndarray, stress: np.ndarray, groups: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    mean = np.full(stress.shape, np.nan)
    std = np.full(stress.shape, np.nan)
    from sklearn.model_selection import GroupKFold

    for train_index, test_index in GroupKFold(n_splits=4).split(features, groups=groups):
        scaler = StandardScaler().fit(features[train_index])
        model = matern_regressor(0)
        model.fit(scaler.transform(features[train_index]), stress[train_index])
        fold_mean, fold_std = model.predict(scaler.transform(features[test_index]), return_std=True)
        mean[test_index] = fold_mean
        std[test_index] = fold_std
    return mean, std


def build_dataset() -> pd.DataFrame:
    designs = latin_hypercube(SAMPLE_COUNT, SAMPLE_SEED)
    rows = []
    for index, (breadth, depth) in enumerate(designs):
        item = response(float(breadth), float(depth))
        item["design_id"] = index
        rows.append(item)
    frame = pd.DataFrame(rows)
    DATA.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(DATA, index=False)
    return frame


def run_case() -> dict:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", category=UserWarning)
        return _run_case(caught)


def _run_case(caught: list) -> dict:
    frame = build_dataset()
    features = frame.loc[:, ["breadth_m", "depth_m"]].to_numpy(dtype=float)
    carbon = frame["carbon_kgco2e"].to_numpy(dtype=float)
    stress = frame["stress_MPa"].to_numpy(dtype=float)
    groups = _groups(features[:, 1])
    predict_stress = _fold_predictor(features, stress)
    grouped = grouped_holdout_metrics(features, stress, groups, predict_stress)
    random_r2 = random_holdout_r2(features, stress, predict_stress, seed=0)
    oof_mean, oof_std = _oof_stress(features, stress, groups)
    covered = np.abs(stress - oof_mean) <= KAPPA * oof_std
    called_safe = (oof_mean + KAPPA * oof_std) <= STRESS_LIMIT_MPA
    actually_unsafe = stress > STRESS_LIMIT_MPA
    false_safe = int(np.count_nonzero(called_safe & actually_unsafe))
    model = ScaledPair(features, carbon, stress, seed=0)
    fronts = []
    verified_rows = []
    for seed in SEEDS:
        front = run_nsga(model, seed=seed)
        checked = []
        for design, guess in zip(front["designs"], front["surrogate_objectives"]):
            truth = response(design[0], design[1])
            checked.append(
                {
                    "breadth_m": truth["breadth_m"],
                    "depth_m": truth["depth_m"],
                    "surrogate_carbon_kgco2e": guess[0],
                    "surrogate_stress_MPa": guess[1],
                    "beam_carbon_kgco2e": truth["carbon_kgco2e"],
                    "beam_stress_MPa": truth["stress_MPa"],
                    "carbon_abs_error": abs(truth["carbon_kgco2e"] - guess[0]),
                    "stress_abs_error_MPa": abs(truth["stress_MPa"] - guess[1]),
                    "stress_feasible_on_beam": bool(truth["stress_feasible"]),
                    "deflection_feasible_on_beam": bool(truth["deflection_feasible"]),
                }
            )
        objectives = [(row["beam_carbon_kgco2e"], row["beam_stress_MPa"]) for row in checked]
        keep = nondominated(objectives)
        verified = [checked[index] for index in keep]
        verified_rows.extend({"seed": seed, **row} for row in verified)
        fronts.append(
            {
                "seed": seed,
                "population": front["population"],
                "generations": front["generations"],
                "surrogate_front_count": len(front["designs"]),
                "verified_front_count": len(verified),
                "verified": verified,
                "min_beam_carbon_kgco2e": min(row["beam_carbon_kgco2e"] for row in verified),
                "min_beam_stress_MPa": min(row["beam_stress_MPa"] for row in verified),
                "max_stress_abs_error_MPa": max(row["stress_abs_error_MPa"] for row in verified),
            }
        )
    screen = harmful_screen(float(np.mean(oof_mean)), float(np.mean(oof_std)), STRESS_LIMIT_MPA, KAPPA)
    payload = {
        "model": {
            "name": "simply supported rectangular steel beam",
            "theory": "Euler-Bernoulli linear statics",
            "span_m": 6.0,
            "live_N_per_m": 40000.0,
            "carbon_boundary": "A1-A3 fossil carbon of the beam steel only",
            "carbon_factor_kgco2e_per_kg": 1.55,
            "functional_unit": "one beam of span 6 m",
            "stress_limit_MPa": STRESS_LIMIT_MPA,
            "deflection_limit": "L/250",
            "not": "not CalculiX, not OpenSees, not the diagrid canopy, not a whole-life carbon result",
        },
        "sampling": {
            "method": "scipy.stats.qmc.LatinHypercube",
            "count": SAMPLE_COUNT,
            "seed": SAMPLE_SEED,
            "group": "4-fold GroupKFold on depth quartiles",
            "fold_sizes": grouped["fold_sizes"],
            "group_counts": [int(np.count_nonzero(groups == label)) for label in range(4)],
        },
        "validation": {
            "target": "stress_MPa",
            "grouped_r2": grouped["r2"],
            "grouped_rmse_MPa": grouped["rmse"],
            "grouped_mae_MPa": grouped["mae"],
            "random_kfold_r2": random_r2,
            "held_out_count": grouped["held_out_count"],
            "empirical_coverage_1_96": float(np.mean(covered)),
            "false_safe_count": false_safe,
            "kappa": KAPPA,
            "note": "Scores are out-of-fold. They are not training scores. Coverage is not a calibrated probability.",
            "convergence_warnings": sum(1 for item in caught if item.category.__name__ == "ConvergenceWarning"),
            "fitted_carbon_kernel": str(model.carbon.kernel_),
            "fitted_stress_kernel": str(model.stress.kernel_),
        },
        "software": {
            "numpy": version("numpy"),
            "scipy": version("scipy"),
            "scikit-learn": version("scikit-learn"),
            "pymoo": version("pymoo"),
            "pandas": version("pandas"),
            "nsga": {
                "algorithm": "pymoo.algorithms.moo.nsga2.NSGA2",
                "population": 16,
                "generations": 12,
                "seeds": list(SEEDS),
                "eliminate_duplicates": True,
                "crossover": "not set in this call; pymoo's own default is used",
                "mutation": "not set in this call; pymoo's own default is used",
                "objectives": "surrogate mean carbon and surrogate mean stress",
                "kernel": "ConstantKernel * Matern(nu=2.5) + WhiteKernel",
                "normalize_y": True,
                "n_restarts_optimizer": 2,
                "noise_level": "fixed at 1e-5 on the normalised target",
            },
        },
        "screen_on_mean_of_oof": {
            "ucb": screen["ucb"],
            "mean_calls_safe": screen["mean_calls_safe"],
            "ucb_calls_safe": screen["ucb_calls_safe"],
        },
        "fronts": fronts,
        "calculix": {
            "status": "not launched",
            "reason": "The candidate check is the analytical beam. This script does not start CalculiX or OpenSees.",
        },
    }
    _write_plot(frame, verified_rows)
    _write_report(payload)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def _write_plot(frame: pd.DataFrame, verified: list[dict]) -> None:
    PLOT.parent.mkdir(parents=True, exist_ok=True)
    figure, axis = plt.subplots(figsize=(6.4, 4.2))
    axis.scatter(frame["carbon_kgco2e"], frame["stress_MPa"], c="#9aa3ab", s=28, label="Latin hypercube beam")
    if verified:
        axis.scatter(
            [row["beam_carbon_kgco2e"] for row in verified],
            [row["beam_stress_MPa"] for row in verified],
            c="#22d3ee",
            s=36,
            label="Verified non-dominated candidates",
        )
    axis.axhline(STRESS_LIMIT_MPA, color="#c6b59a", lw=1, label="Classroom stress limit")
    axis.set_xlabel("A1-A3 beam carbon (kgCO2e)")
    axis.set_ylabel("Peak bending stress (MPa)")
    axis.legend(frameon=False, fontsize=8)
    figure.tight_layout()
    figure.savefig(PLOT, dpi=120)
    plt.close(figure)


def _write_report(payload: dict) -> None:
    validation = payload["validation"]
    sampling = payload["sampling"]
    lines = [
        "# Classroom beam study",
        "",
        "Educational text CC BY 4.0. This file does not run on the Academy page.",
        "",
        "The original model is a simply supported rectangular steel beam, span 6 m, classroom live load 40 kN/m plus self-weight. Carbon is A1-A3 fossil steel at 1.55 kgCO2e/kg for that beam only. The functional unit is one beam. This is not a whole-life result and not the diagrid inventory.",
        "",
        f"The design of experiments has {sampling['count']} Latin hypercube rows, seed {sampling['seed']}. Grouped validation uses depth quartiles. Fold sizes are {sampling['fold_sizes']}. The held-out count for stress is {validation['held_out_count']}.",
        "",
        f"Grouped out-of-fold R2 for stress is {validation['grouped_r2']:.6f}. Random 4-fold R2 is {validation['random_kfold_r2']:.6f}. These are not training scores. Empirical coverage of mu +/- 1.96 sigma on the grouped holdout is {validation['empirical_coverage_1_96']:.6f}. False-safe count at the 120 MPa classroom limit is {validation['false_safe_count']}. A zero count would still not be a proof of zero risk. This coverage is not treated as a calibrated 95 percent interval. Convergence warnings during the fits: {validation['convergence_warnings']}. A warning means a hyperparameter sat near a bound or the optimiser stopped early. It is not deleted from this report.",
        "",
        "NSGA-II minimises the surrogate means of carbon and stress. Population 16, 12 generations, seeds 7, 19 and 42. Crossover and mutation are whatever pymoo uses when the call does not set them. The pymoo problem has no inequality constraints. Feasibility is read from the analytical beam after the search. Each listed candidate is evaluated again on that beam. A non-dominated set from one seed is not the global Pareto front. The Gaussian process uses normalize_y because carbon and stress are not order-1. The returned standard deviation is in the original unit. The white-noise level is fixed at 1e-5 on the normalised target. That nugget is not a measured error.",
        "",
        "The plot is project/carbon_stress.png. Grey points are the Latin hypercube beam evaluations. Cyan points are candidates that remained non-dominated after the beam re-evaluation.",
        "",
        "This script does not start CalculiX or OpenSees. The analytical beam is the original model for this classroom. A B31 element would be a different model.",
        "",
        "The browser pictures do not run this script, scikit-learn, or pymoo.",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    payload = run_case()
    print(
        f"designs {payload['sampling']['count']} grouped_r2 {payload['validation']['grouped_r2']:.4f} "
        f"seeds {len(payload['fronts'])}"
    )


if __name__ == "__main__":
    main()
