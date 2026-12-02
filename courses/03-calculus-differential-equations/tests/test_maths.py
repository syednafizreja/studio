# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Checks against hand results. A returned float is not a pass by itself."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

# Roundoff tolerance. Central differences of a quadratic, Simpson on a quadratic,
# and the initial conditions of a closed form are identities. 1e-12 is far
# larger than honest roundoff on these values and far smaller than a modelling
# allowance. It does not mean "about right".
ROUND = 1e-12

# Newton residual on x^2 - 2 after six steps from 1. Quadratic convergence
# from that start puts the residual well below 1e-12. A residual of 1e-6
# would still be a wrong root for this exercise.
NEWTON = 1e-12

# RK4 over one undamped period with 200 steps. Global error is O(h^4).
# 1e-8 m on a 0.02 m motion is 0.5 micrometres on this toy. That bound is
# a programming check. It is not the error of calling a building one mass.
RK4_METRES = 1e-8


def test_motion_derivative_matches_the_hand_value():
    assert maths.motion(2.0) == pytest.approx(10.0, abs=ROUND)
    assert maths.motion_velocity(2.0) == pytest.approx(7.0, abs=ROUND)
    assert maths.motion_acceleration() == pytest.approx(2.0, abs=ROUND)
    # Forward difference of t^2 + 3t exceeds the derivative by exactly h.
    assert maths.forward_difference(maths.motion, 2.0, 0.1) == pytest.approx(7.1, abs=ROUND)


def test_central_difference_of_a_quadratic_is_exact():
    # The central difference kills the h^2 term. For a quadratic the result
    # is the derivative for every h that does not overflow. The tolerance is
    # roundoff only.
    got = maths.central_difference(maths.motion, 1.0, 1e-3)
    assert got == pytest.approx(maths.motion_velocity(1.0), abs=ROUND)


def test_simpson_integrates_a_quadratic_exactly():
    # Simpson's rule is exact for polynomials of degree three or less.
    # integral of t^2 from 0 to 1 is 1/3. Two panels must hit that value.
    got = maths.simpson(lambda t: t * t, 0.0, 1.0, 2)
    assert got == pytest.approx(1.0 / 3.0, abs=ROUND)
    # Two trapezoidal panels on the same integral are not exact. The hand
    # value is 0.375. Recording 1/3 for that sum would be a false pass.
    trap = maths.trapezoid(lambda t: t * t, 0.0, 1.0, 2)
    assert trap == pytest.approx(0.375, abs=ROUND)
    assert abs(trap - 1.0 / 3.0) > 1e-3


def test_trapezoid_error_falls_when_the_panel_is_halved():
    # Global trapezoidal error on a smooth integral is O(h^2). Halving h
    # should cut the error by about four. The factor 3 leaves room for the
    # leading-term regime without accepting a method that does not converge.
    coarse = maths.trapezoid(lambda t: t * t, 0.0, 1.0, 20)
    fine = maths.trapezoid(lambda t: t * t, 0.0, 1.0, 40)
    exact = 1.0 / 3.0
    assert abs(exact - fine) < abs(exact - coarse) / 3.0


def test_newton_square_root_and_cubic_spring():
    roots = maths.newton(maths.square_residual, maths.square_slope, 1.0, 6)
    assert abs(maths.square_residual(roots[-1])) < NEWTON
    assert roots[-1] == pytest.approx(math.sqrt(2.0), abs=1e-10)
    cubic = maths.newton(maths.cubic_residual, maths.cubic_slope, 0.05, 8)
    assert abs(maths.cubic_residual(cubic[-1])) < NEWTON
    # The linear guess 10/200 = 0.05 is not the root, because the cubic term
    # is several newtons there. A solver that returns the start has failed.
    assert abs(cubic[-1] - 0.05) > 1e-3
    assert 0.0 < cubic[-1] < 0.05


def test_work_loads_and_section_match_the_integrals():
    assert maths.spring_work(0.02) == pytest.approx(0.04, abs=1e-12)
    assert maths.uniform_resultant_kN() == pytest.approx(48.0, abs=ROUND)
    assert maths.uniform_centroid_m() == pytest.approx(2.0, abs=ROUND)
    assert maths.triangular_resultant_kN() == pytest.approx(24.0, abs=ROUND)
    assert maths.triangular_centroid_m() == pytest.approx(8.0 / 3.0, abs=ROUND)
    assert maths.second_moment() == pytest.approx(4.0 / 3750.0, rel=1e-12)
    # Hand cantilever: 1000 * 8 / (3 * 2e6) = 1/750 m.
    assert maths.tip_displacement() == pytest.approx(1.0 / 750.0, rel=1e-12)
    assert maths.tip_partial_length() == pytest.approx(0.002, rel=1e-12)


def test_partial_length_agrees_with_a_central_difference():
    # The analytical partial is the definition. The central difference is a
    # check that the formula was coded. At h = 1e-4 the truncation is O(h^2)
    # and is far below a relative tolerance of 1e-6 on a 0.002 m/m slope.
    h = 1e-4
    plus = maths.tip_displacement(length_m=2.0 + h)
    minus = maths.tip_displacement(length_m=2.0 - h)
    approx = (plus - minus) / (2.0 * h)
    assert approx == pytest.approx(maths.tip_partial_length(), rel=1e-6)


def test_oscillator_closed_form_meets_the_initial_conditions():
    # These are identities of the closed form. A tolerance of 1e-12 m, or
    # 1e-12 m/s, means the constants A and B were fitted. It is not a
    # time-step tolerance.
    x, v, a = maths.free_response(0.0)
    assert x == pytest.approx(maths.X0_M, abs=1e-15)
    assert v == pytest.approx(0.0, abs=1e-12)
    assert a == pytest.approx(-maths.STIFFNESS_N_PER_M * maths.X0_M / maths.MASS_KG, abs=1e-12)
    assert maths.natural_frequency() == pytest.approx(10.0, abs=1e-12)
    assert maths.damping_ratio() == pytest.approx(0.1, abs=1e-12)
    # omega_d = 10 * sqrt(0.99) = sqrt(99).
    assert maths.damped_frequency() == pytest.approx(math.sqrt(99.0), rel=1e-12)


def test_undamped_quarter_period_is_the_zero_crossing():
    wn = maths.natural_frequency()
    t = math.pi / (2.0 * wn)
    x, v, _a = maths.free_response(t, damping=0.0)
    assert x == pytest.approx(0.0, abs=1e-12)
    assert v == pytest.approx(-wn * maths.X0_M, abs=1e-12)


def test_resonance_magnification_is_one_over_two_zeta():
    # At omega = omega_n the elastic term vanishes. X = F0 / (c omega_n)
    # = 2 / 40 = 0.05 m. Dividing by F0/k = 0.01 m gives 5, which is
    # 1 / (2 zeta) for zeta = 0.1. The tolerance is roundoff on that identity.
    assert maths.steady_amplitude(2.0, 10.0) == pytest.approx(0.05, abs=1e-12)
    assert maths.magnification(2.0, 10.0) == pytest.approx(5.0, abs=1e-9)


def test_rk4_beats_euler_and_tightens_when_the_step_is_halved():
    rk_coarse = maths.undamped_period_error(maths.rk4_step, 100)
    rk_fine = maths.undamped_period_error(maths.rk4_step, 200)
    euler = maths.undamped_period_error(maths.euler_step, 200)
    assert rk_fine < RK4_METRES
    # Order 4 predicts a factor near 16. A factor of 8 still shows convergence
    # and rejects a method whose error does not fall.
    assert rk_fine < rk_coarse / 8.0
    # Euler must be the worse method at the same step count. Returning an
    # array is not enough.
    assert euler > rk_fine * 10.0
    assert maths.euler_energy_ratio(50) > 1.0


def test_scalar_euler_is_not_marked_correct_just_for_running():
    exact = maths.scalar_exact(0.5)
    got = maths.scalar_euler(maths.X0_M, 2.0, 0.1, 5)
    assert exact == pytest.approx(maths.X0_M * math.exp(-1.0), abs=1e-15)
    assert abs(got - exact) > 1e-4
    finer = maths.scalar_euler(maths.X0_M, 2.0, 0.05, 10)
    assert abs(finer - exact) < abs(got - exact)


def test_dimensions_are_exact():
    assert maths.force_dimensions_ok() is True


def test_cover_cost_minimum():
    t = maths.cover_optimum()
    assert t == pytest.approx(1.5, abs=1e-12)
    assert maths.cover_cost(t) == pytest.approx(24.0, abs=1e-12)
    assert maths.cover_cost_derivative(t) == pytest.approx(0.0, abs=1e-12)
    assert maths.cover_cost_second(t) > 0.0
