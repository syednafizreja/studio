"""Small scikit-learn and pymoo checks. They do not replace the beam formulae."""

import numpy as np

from academy_opt.beam import response
from academy_opt.constraints import inequality
from academy_opt.multiobjective import (
    ConstrainedSurrogateBeamProblem,
    SurrogateBeamProblem,
    run_constrained_nsga,
    run_nsga,
    split_beam_fronts,
)
from academy_opt.surrogates import ScaledPair


def test_scaled_pair_returns_finite_spread():
    rows = [response(b, d) for b in (0.10, 0.14, 0.18, 0.22) for d in (0.20, 0.36)]
    features = np.array([[row["breadth_m"], row["depth_m"]] for row in rows])
    carbon = np.array([row["carbon_kgco2e"] for row in rows])
    stress = np.array([row["stress_MPa"] for row in rows])
    model = ScaledPair(features, carbon, stress, seed=0)
    prediction = model.predict(np.array([[0.12, 0.30]]))
    assert np.isfinite(prediction["carbon_mean"][0]) and np.isfinite(prediction["stress_mean"][0])
    assert prediction["carbon_std"][0] >= 0.0 and prediction["stress_std"][0] >= 0.0


def test_nsga_short_run_is_rechecked_on_the_beam():
    rows = [response(b, d) for b in (0.10, 0.16, 0.22) for d in (0.22, 0.40)]
    features = np.array([[row["breadth_m"], row["depth_m"]] for row in rows])
    carbon = np.array([row["carbon_kgco2e"] for row in rows])
    stress = np.array([row["stress_MPa"] for row in rows])
    model = ScaledPair(features, carbon, stress, seed=1)
    front = run_nsga(model, seed=7, population=8, generations=3)
    assert front["population"] == 8
    assert len(front["designs"]) >= 1
    breadth, depth = front["designs"][0]
    truth = response(float(breadth), float(depth))
    assert truth["stress_MPa"] > 0.0
    assert front["n_ieq_constr"] == 0
    assert front["constraints_passed_to_pymoo"] is False


def test_constrained_problem_passes_the_beam_gaps():
    rows = [response(b, d) for b in (0.10, 0.16, 0.22) for d in (0.22, 0.40)]
    features = np.array([[row["breadth_m"], row["depth_m"]] for row in rows])
    carbon = np.array([row["carbon_kgco2e"] for row in rows])
    stress = np.array([row["stress_MPa"] for row in rows])
    model = ScaledPair(features, carbon, stress, seed=1)
    plain = SurrogateBeamProblem(model)
    constrained = ConstrainedSurrogateBeamProblem(model)
    assert plain.n_ieq_constr == 0
    assert constrained.n_ieq_constr == 2
    out = {}
    constrained._evaluate(np.array([0.08, 0.16]), out)
    stress_gap, deflection_gap = inequality(0.08, 0.16)
    assert out["G"][0] == stress_gap
    assert out["G"][1] == deflection_gap
    assert out["G"][0] > 0.0
    assert out["F"][0] != out["G"][0]


def test_infeasible_point_cannot_enter_the_feasible_front():
    rows = [
        {
            "beam_carbon_kgco2e": 1.0,
            "beam_stress_MPa": 10.0,
            "stress_feasible_on_beam": False,
            "deflection_feasible_on_beam": True,
        },
        {
            "beam_carbon_kgco2e": 2.0,
            "beam_stress_MPa": 20.0,
            "stress_feasible_on_beam": True,
            "deflection_feasible_on_beam": True,
        },
        {
            "beam_carbon_kgco2e": 3.0,
            "beam_stress_MPa": 15.0,
            "stress_feasible_on_beam": True,
            "deflection_feasible_on_beam": False,
        },
    ]
    split = split_beam_fronts(rows)
    assert split["infeasible_candidate_count"] == 1
    assert len(split["reevaluated_nondominated"]) == 1
    assert split["reevaluated_nondominated"][0]["beam_carbon_kgco2e"] == 1.0
    feasible = split["feasible_nondominated"]
    assert len(feasible) == 1
    assert feasible[0]["beam_carbon_kgco2e"] == 2.0
    assert all(row["stress_feasible_on_beam"] and row["deflection_feasible_on_beam"] for row in feasible)


def test_constrained_nsga_is_rechecked_before_the_feasible_front():
    rows = [response(b, d) for b in (0.10, 0.16, 0.22) for d in (0.22, 0.40, 0.50)]
    features = np.array([[row["breadth_m"], row["depth_m"]] for row in rows])
    carbon = np.array([row["carbon_kgco2e"] for row in rows])
    stress = np.array([row["stress_MPa"] for row in rows])
    model = ScaledPair(features, carbon, stress, seed=1)
    front = run_constrained_nsga(model, seed=7, population=8, generations=3)
    assert front["n_ieq_constr"] == 2
    assert front["constraints_passed_to_pymoo"] is True
    assert front["population_infeasible_count"] >= 0
    checked = []
    for design, guess, gap in zip(front["designs"], front["surrogate_objectives"], front["pymoo_G"]):
        truth = response(float(design[0]), float(design[1]))
        stress_gap, deflection_gap = inequality(float(design[0]), float(design[1]))
        assert abs(float(gap[0]) - stress_gap) <= 1e-8
        assert abs(float(gap[1]) - deflection_gap) <= 1e-8
        checked.append(
            {
                "beam_carbon_kgco2e": truth["carbon_kgco2e"],
                "beam_stress_MPa": truth["stress_MPa"],
                "surrogate_carbon_kgco2e": float(guess[0]),
                "surrogate_stress_MPa": float(guess[1]),
                "stress_feasible_on_beam": stress_gap <= 0.0,
                "deflection_feasible_on_beam": deflection_gap <= 0.0,
            }
        )
    feasible = split_beam_fronts(checked)["feasible_nondominated"]
    assert all(row["stress_feasible_on_beam"] and row["deflection_feasible_on_beam"] for row in feasible)
    for row in feasible:
        assert row["beam_stress_MPa"] > 0.0
        assert "surrogate_stress_MPa" in row
        assert "surrogate_carbon_kgco2e" in row
