"""Synthetic identification and a one-dimensional wire search.

Recovery of data made by niti_update is not an experiment.
"""

import numpy as np
import pytest

from academy_opt.niti_wire import (
    SYNTHETIC,
    calibrate_then_search,
    closed_cycle,
    cycle_bootstrap,
    holdout_amplitudes,
    jacobian_step_study,
    net_work_MPa,
    run_wire_nsga,
    singular_values,
    whole_history_offset_ensemble,
    wire_metrics,
)
from academy_materials.superelastic import stress_history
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


def test_offset_ensemble_is_not_a_cycle_bootstrap():
    params = NiTiParams()
    strain = closed_cycle(0.03, 21)
    report = whole_history_offset_ensemble(strain, params, members=4, noise_MPa=1.0, seed=11)
    alias = cycle_bootstrap(strain, params, members=4, noise_MPa=1.0, seed=11)
    assert report == alias
    assert report["synthetic_envelope"] == 1.0
    assert report["sigma_Ms_low"] <= report["sigma_Ms_high"]
    assert report["members"] == 4.0


def test_jacobian_singular_values_stay_put_as_the_step_changes():
    params = NiTiParams()
    strain = closed_cycle(0.03)
    rows = jacobian_step_study(strain, params, (0.1, 1.0, 10.0))
    conditions = [row["condition"] for row in rows]
    assert max(conditions) / min(conditions) < 1.05
    forward = singular_values(strain[:21], params)
    assert forward["smallest"] < rows[1]["smallest"]


def test_calibrated_parameters_are_the_ones_the_wire_uses():
    classroom = wire_metrics(0.5, 2.0, 0.03, NiTiParams())
    stiffer = NiTiParams(40_000.0, 0.06, 500.0, 570.0, 180.0, 110.0)
    moved = wire_metrics(0.5, 2.0, 0.03, stiffer)
    assert moved["force_N"] != pytest.approx(classroom["force_N"])
    pipeline = calibrate_then_search(seed=11)
    assert pipeline["sigma_Ms"] == pytest.approx(380.0, abs=1e-3)
    search = pipeline["search"]
    assert search["sigma_Ms"] == pytest.approx(pipeline["sigma_Ms"])
    point = search["X"][0]
    direct = wire_metrics(float(point[0]), float(point[1]), float(point[2]), pipeline["identified"])
    assert pipeline["metrics"]["force_N"] == pytest.approx(direct["force_N"])
    assert pipeline["metrics"]["energy_J"] == pytest.approx(direct["energy_J"])


def test_wire_energy_matches_an_independent_volume_sum():
    params = NiTiParams()
    length = 0.5
    area = 2.0
    metrics = wire_metrics(length, area, 0.03, params)
    strain = closed_cycle(0.03, 21)
    stress, _, _ = stress_history(strain, params)
    volume = 2.0e-6 * 0.5
    joules = net_work_MPa(strain, stress) * 1.0e6 * volume
    assert metrics["volume_m3"] == pytest.approx(volume)
    assert metrics["mass_kg"] == pytest.approx(6450.0 * volume)
    assert metrics["energy_J"] == pytest.approx(joules)
    assert metrics["force_N"] == pytest.approx(max(stress) * area)
    assert metrics["energy_J"] > 0.0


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
