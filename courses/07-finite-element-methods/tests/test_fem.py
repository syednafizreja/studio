# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem


def test_bar_matches_course_05():
    assert fem.bar_extension_m() == pytest.approx(0.0008)
    assert fem.bar_stress_pa() == pytest.approx(80.0e6)
    solved = fem.two_bar()
    assert solved["u"] == pytest.approx([0.0, 0.0004, 0.0008])
    assert solved["reaction_n"] == pytest.approx(-40000.0)
    assert solved["stress_pa"] == pytest.approx(80.0e6)
    assert solved["residual_n"] == pytest.approx(0.0, abs=1e-6)


def test_double_modulus_halves_extension_only():
    doubled = fem.two_bar(modulus_pa=2.0 * fem.E_PA)
    assert doubled["u"][-1] == pytest.approx(0.0004)
    assert doubled["stress_pa"] == pytest.approx(80.0e6)


def test_beam_matches_course_05():
    beam = fem.classroom_beam()
    assert beam["left_n"] == pytest.approx(8000.0, rel=1e-9, abs=1e-6)
    assert beam["right_n"] == pytest.approx(4000.0, rel=1e-9, abs=1e-6)
    assert beam["moment_n_m"] == pytest.approx(16000.0, rel=1e-9, abs=1e-6)
    assert beam["down_m"] == pytest.approx(0.0064, rel=1e-9, abs=1e-12)
    assert beam["stress_pa"] == pytest.approx(48.0e6, rel=1e-9, abs=1e-4)


def test_one_element_keeps_reactions_and_loses_the_moment():
    single = fem.one_element_beam()
    assert single["left_n"] == pytest.approx(8000.0, abs=1e-6)
    assert single["moment_n_m"] == pytest.approx(80000.0 / 9.0, rel=1e-9)
    assert single["down_m"] < 0.0064


def test_quarter_span_converges():
    exact = fem.exact_udl_down_m(1.5)
    errors = [abs(fem.udl_model(n, 1.5)["down_m"] - exact) for n in (1, 2, 4)]
    assert errors[0] > errors[1] > errors[2]
    assert errors[2] == pytest.approx(0.0, abs=1e-9)


def test_wrong_support_balances_and_does_not_bend():
    wrong = fem.wrong_support()
    assert wrong["down_m"] == pytest.approx(0.0, abs=1e-12)
    assert wrong["load_node_n"] == pytest.approx(12000.0, abs=1e-6)
    assert wrong["left_n"] == pytest.approx(0.0, abs=1e-6)


def test_quadrature_and_rigid_body():
    values = fem.snapshot()
    assert values["gauss_bar_gap_n_per_m"] == pytest.approx(0.0, abs=1e-6)
    assert values["quadratic_one_point_error"] == pytest.approx(2.0 / 3.0)
    assert values["quadratic_two_point_error"] == pytest.approx(0.0, abs=1e-9)
    assert values["patch_rigid_n"] == pytest.approx(0.0, abs=1e-6)
    assert values["truss_rigid_n"] == pytest.approx(0.0, abs=1e-6)
    assert "analysis type" in fem.checklist()


def test_singular_system_is_refused():
    with pytest.raises(ValueError):
        fem.solve_linear([[0.0, 0.0], [0.0, 0.0]], [1.0, 0.0])
