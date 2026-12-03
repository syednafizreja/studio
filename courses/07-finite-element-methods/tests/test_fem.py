# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""The classroom bar, truss, beam, and triangle against closed-form checks."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_fem.elements.cst2d import geometry
from academy_fem.solvers import solve_linear
from academy_fem.verification import (
    cantilever,
    checklist,
    classroom_beam,
    exact_cantilever_down_m,
    exact_cantilever_rotation_rad,
    exact_udl_down_m,
    one_element_point_beam,
    snapshot,
    truss_model,
    udl_model,
    wrong_support,
)


def test_bar_matches_the_course_05_axial_formula():
    values = snapshot()
    assert values["bar_extension_m"] == pytest.approx(0.0008)
    assert values["bar_stress_pa"] == pytest.approx(80.0e6)
    assert values["bar_strain"] == pytest.approx(0.0004)
    assert values["bar_u2_m"] == pytest.approx(0.0008)
    assert values["bar_reaction_n"] == pytest.approx(-40_000.0)
    assert values["distributed_tip_m"] == pytest.approx(0.0004)
    assert values["distributed_mid_m"] == pytest.approx(0.0003)
    assert values["three_tip_m"] == pytest.approx(0.0008)
    assert values["gauss_bar_gap_n_per_m"] == pytest.approx(0.0)


def test_truss_matches_the_joint_method():
    truss = truss_model()
    assert truss["rafter_left_n"] == pytest.approx(-7_500.0)
    assert truss["rafter_right_n"] == pytest.approx(-7_500.0)
    assert truss["chord_n"] == pytest.approx(4_500.0)
    assert truss["reaction"][1] == pytest.approx(6_000.0)
    assert truss["reaction"][3] == pytest.approx(6_000.0)
    assert truss["apex_down_m"] == pytest.approx(0.00057)


def test_cantilever_matches_the_tip_formulae():
    tip = cantilever()
    assert tip["down_m"] == pytest.approx(exact_cantilever_down_m())
    assert tip["rotation_rad"] == pytest.approx(exact_cantilever_rotation_rad())
    assert tip["down_m"] == pytest.approx(0.0048)
    assert tip["rotation_rad"] == pytest.approx(0.0036)
    assert tip["reaction_n"] == pytest.approx(12_000.0)


def test_simply_supported_beam_matches_course_05():
    beam = classroom_beam()
    assert beam["down_m"] == pytest.approx(0.0064)
    assert beam["left_n"] == pytest.approx(8_000.0)
    assert beam["right_n"] == pytest.approx(4_000.0)
    assert beam["moment_n_m"] == pytest.approx(16_000.0)
    single = one_element_point_beam()
    assert single["moment_n_m"] == pytest.approx(80_000.0 / 9.0)
    assert single["left_n"] == pytest.approx(8_000.0)
    assert single["down_m"] == pytest.approx(0.004977777777777778)


def test_udl_samples_move_toward_the_analytical_beam():
    place = 1.5
    exact = exact_udl_down_m(place)
    coarse = udl_model(1, place)
    middle = udl_model(2, place)
    fine = udl_model(4, place)
    assert abs(coarse - exact) > abs(middle - exact) > abs(fine - exact)
    assert fine == pytest.approx(exact)


def test_wrong_support_stays_wrong():
    wrong = wrong_support()
    assert wrong["tip_down_m"] == pytest.approx(0.0)
    assert wrong["left_n"] == pytest.approx(0.0)
    assert wrong["load_node_n"] == pytest.approx(12_000.0)


def test_singular_bar_is_not_given_a_spring():
    with pytest.raises(ValueError, match="singular"):
        solve_linear([[1.0, -1.0], [-1.0, 1.0]], [0.0, 1.0])


def test_patch_and_rigid_motion():
    values = snapshot()
    assert values["patch_sigma_x_pa"] == pytest.approx(80.0e6, abs=1.0)
    assert values["patch_sigma_y_pa"] == pytest.approx(0.0, abs=1e-4)
    assert values["loaded_sigma_x_pa"] == pytest.approx(80.0e6, rel=1e-9)
    assert values["loaded_sigma_y_pa"] == pytest.approx(0.0, abs=1e-4)
    assert values["rigid_stress_pa"] == pytest.approx(0.0, abs=1e-6)


def test_cst_refinement_does_not_become_the_beam_formula():
    values = snapshot()
    coarse = values["cst_tip_2_down_m"]
    middle = values["cst_tip_4_down_m"]
    fine = values["cst_tip_8_down_m"]
    assert coarse < middle < fine
    assert fine < 0.5 * exact_cantilever_down_m()


def test_clockwise_triangle_is_rejected():
    with pytest.raises(ValueError, match="anticlockwise"):
        geometry([(0.0, 0.0), (0.0, 1.0), (1.0, 0.0)])


def test_quadrature_and_shape_sums():
    values = snapshot()
    assert values["quadratic_one_point_error"] == pytest.approx(2.0 / 3.0)
    assert abs(values["quadratic_two_point_error"]) < 1e-12
    assert values["shape_sum"] == pytest.approx(1.0)
    assert values["quadratic_shape_sum"] == pytest.approx(1.0)
    assert values["beam_gauss_gap"] < 1e-6


def test_checklist_names_the_analysis_type():
    assert "analysis type" in checklist()
