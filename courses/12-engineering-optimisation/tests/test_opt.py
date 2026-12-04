"""Behaviour of the classroom beam and the optimisation checks."""

from __future__ import annotations

import math

import numpy as np
import pytest

from academy_opt.beam import (
    B_REF_M,
    D_REF_M,
    SPAN_M,
    carbon_kgco2e,
    closed_form_stress_Pa,
    mass_kg,
    peak_moment_Nm,
    peak_stress_Pa,
    response,
    second_moment_m4,
)
from academy_opt.classroom import (
    COVERAGE_ROWS,
    accepts_classroom_calibration,
    gradient_step,
    snapshot,
    split_scores,
)
from academy_opt.constraints import feasible, inequality
from academy_opt.design_space import inside, require_inside, to_unit_square
from academy_opt.objectives import objective_vector
from academy_opt.sampling import factorial_corners, latin_hypercube
from academy_opt.sensitivity import depth_sensitivity


def test_stress_matches_the_cancelled_inertia_form():
    got = peak_stress_Pa(B_REF_M, D_REF_M)
    closed = closed_form_stress_Pa(B_REF_M, D_REF_M)
    moment = peak_moment_Nm(B_REF_M, D_REF_M)
    inertia = second_moment_m4(B_REF_M, D_REF_M)
    from_section = moment * (D_REF_M / 2.0) / inertia
    assert got == pytest.approx(closed, rel=1e-12)
    assert got == pytest.approx(from_section, rel=1e-12)


def test_carbon_is_mass_times_the_stated_factor_and_not_a_life_cycle_addend():
    mass = mass_kg(B_REF_M, D_REF_M)
    assert carbon_kgco2e(B_REF_M, D_REF_M) == pytest.approx(mass * 1.55)
    assert mass == pytest.approx(7850.0 * B_REF_M * D_REF_M * SPAN_M)


def test_reference_section_is_inside_the_classroom_limits():
    item = response(B_REF_M, D_REF_M)
    assert item["stress_MPa"] < 120.0
    assert item["deflection_m"] < SPAN_M / 250.0
    assert feasible(B_REF_M, D_REF_M)


def test_a_shallow_narrow_beam_is_outside_the_stress_limit():
    assert not feasible(0.08, 0.16)
    stress_gap, _sag_gap = inequality(0.08, 0.16)
    assert stress_gap > 0.0


def test_depth_slope_agrees_with_a_central_difference():
    report = depth_sensitivity(B_REF_M, D_REF_M)
    assert report["relative_gap"] < 1e-6
    assert report["analytical_MPa_per_m"] < 0.0


def test_objectives_are_not_parallel_at_the_reference_section():
    carbon_0, stress_0 = objective_vector(B_REF_M, D_REF_M)
    step = 1e-4
    carbon_b, stress_b = objective_vector(B_REF_M + step, D_REF_M)
    carbon_d, stress_d = objective_vector(B_REF_M, D_REF_M + step)
    grad_carbon = np.array([(carbon_b - carbon_0) / step, (carbon_d - carbon_0) / step])
    grad_stress = np.array([(stress_b - stress_0) / step, (stress_d - stress_0) / step])
    cosine = float(np.dot(grad_carbon, grad_stress) / (np.linalg.norm(grad_carbon) * np.linalg.norm(grad_stress)))
    assert abs(cosine) < 0.98


def test_outside_design_is_rejected():
    assert inside(B_REF_M, D_REF_M)
    with pytest.raises(Exception):
        require_inside(0.5, 0.3)


def test_unit_square_maps_the_reference_breadth_to_one_quarter():
    breadth, _depth = to_unit_square(0.12, 0.30)
    assert breadth == pytest.approx(0.25)


def test_hypercube_stays_in_bounds_and_stratifies_breadth():
    sample = latin_hypercube(8, seed=3)
    assert sample.shape == (8, 2)
    assert np.all(sample[:, 0] >= 0.08) and np.all(sample[:, 0] <= 0.24)
    assert np.all(sample[:, 1] >= 0.16) and np.all(sample[:, 1] <= 0.55)
    strata = np.floor((sample[:, 0] - 0.08) / (0.16 / 8.0))
    assert len(set(strata.tolist())) == 8


def test_factorial_has_four_corners():
    assert len(factorial_corners()) == 4


def test_one_gradient_step_on_the_quadratic():
    assert gradient_step() == pytest.approx(0.22)


def test_grouped_split_is_weaker_than_the_sibling_split():
    scores = split_scores()
    assert scores["random_r2"] > 0.9
    assert scores["grouped_r2"] < scores["random_r2"]
    assert scores["random_test_count"] == 4
    assert scores["grouped_train_count"] == 12


def test_coverage_rows_are_not_treated_as_a_calibrated_interval():
    values = snapshot()
    assert len(COVERAGE_ROWS) == 20
    assert values["coverage"] != pytest.approx(0.95)
    assert values["false_safe_count"] >= 1
    assert accepts_classroom_calibration(values["coverage"], 0.95, 20) is False
    assert accepts_classroom_calibration(0.95, 0.95, 500) is True


def test_predictive_std_grows_outside_the_training_depths():
    values = snapshot()
    assert values["gp_std_outside_MPa"] > values["gp_std_MPa"]
    assert values["gp_std_MPa"] > 0.0


def test_snapshot_is_finite():
    for key, value in snapshot().items():
        assert math.isfinite(value), key
