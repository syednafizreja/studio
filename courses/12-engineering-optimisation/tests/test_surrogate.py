"""Small scikit-learn and pymoo checks. They do not replace the beam formulae."""

import numpy as np

from academy_opt.beam import response
from academy_opt.multiobjective import run_nsga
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
