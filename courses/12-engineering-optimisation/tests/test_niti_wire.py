"""Synthetic identification and a one-dimensional wire search.

Recovery of data made by niti_update is not an experiment.
"""

import numpy as np
import pytest

from academy_opt.niti_wire import (
    SYNTHETIC,
    closed_cycle,
    cycle_bootstrap,
    holdout_amplitudes,
    run_wire_nsga,
    singular_values,
    wire_metrics,
)
from academy_materials.parameters import NiTiParams


def test_holdout_is_not_the_training_score_and_recovers_the_thresholds():
    report = holdout_amplitudes()
    assert report["synthetic"] == 1.0
    assert report["sigma_Ms"] == pytest.approx(380.0, abs=1e-3)
    assert report["sigma_Af"] == pytest.approx(110.0, abs=1e-2)
    assert report["train_rmse_MPa"] < 1e-6
    assert report["holdout_rmse_MPa"] < 1e-4


def test_a_closed_cycle_separates_the_two_thresholds():
    params = NiTiParams()
    closed = singular_values(closed_cycle(0.03), params)
    forward = singular_values(closed_cycle(0.03)[:21], params)
    assert closed["smallest"] > 0.0
    assert closed["condition"] < 1.0e6
    assert forward["smallest"] < closed["smallest"]


def test_bootstrap_is_a_synthetic_envelope():
    params = NiTiParams()
    report = cycle_bootstrap(closed_cycle(0.03, 21), params, members=4, noise_MPa=1.0, seed=11)
    assert report["synthetic_envelope"] == 1.0
    assert report["sigma_Ms_low"] <= report["sigma_Ms_high"]
    assert report["members"] == 4.0


def test_wire_search_is_reproducible_and_uses_the_constraint_sign():
    first = run_wire_nsga(seed=11)
    second = run_wire_nsga(seed=11)
    assert first["provenance"] == SYNTHETIC
    assert np.allclose(first["F"], second["F"])
    gaps = first["G"]
    design = first["X"]
    params = NiTiParams()
    for row, point in zip(gaps, design):
        metrics = wire_metrics(float(point[0]), float(point[1]), float(point[2]), params)
        assert row[0] == pytest.approx(400.0 - metrics["force_N"], rel=1e-6, abs=1e-6)
    front = first["F"]
    for left in range(len(front)):
        for right in range(len(front)):
            if left == right:
                continue
            dominates = np.all(front[left] <= front[right]) and np.any(front[left] < front[right])
            assert not dominates
