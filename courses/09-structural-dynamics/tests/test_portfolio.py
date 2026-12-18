"""OpenSeesPy against an independent Newmark step and the shear-building formula."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

pytest.importorskip("openseespy")

from academy_dyn.constants import MASS_KG, STIFFNESS_N_PER_M
from academy_dyn.integrate import newmark
from academy_dyn.mdof import uniform_shear_frequencies
from solvers.opensees_models import sdof_base_excitation, sdof_history, three_storey_frequencies


def _ground(time):
    return 0.5 * math.sin(2.0 * math.pi * time / 0.2) if time <= 0.2 else 0.0


def test_three_storeys_match_the_closed_form():
    got = three_storey_frequencies()["omega_rad_s"]
    closed = uniform_shear_frequencies(3)
    for left, right in zip(got, closed):
        assert left == pytest.approx(right, rel=1e-9, abs=1e-9)


def test_uniform_excitation_matches_newmark_and_states_relative_motion():
    dt = 0.002
    steps = 120
    accel = [_ground(index * dt) for index in range(steps + 1)]
    damping = 2.0 * 0.05 * math.sqrt(STIFFNESS_N_PER_M * MASS_KG)
    base = sdof_base_excitation(accel, dt, dashpot=damping)
    forced = sdof_history([-MASS_KG * value for value in accel], dt, dashpot=damping)
    independent = newmark(
        MASS_KG,
        STIFFNESS_N_PER_M,
        lambda time: -MASS_KG * _ground(time),
        dt,
        steps,
        damping=damping,
    )
    gap = max(abs(left - right) for left, right in zip(forced["displacement_m"], independent["displacement"]))
    base_gap = max(abs(left - right) for left, right in zip(base["relative_displacement_m"], forced["displacement_m"]))
    assert gap < 1e-8
    assert base_gap < 1e-8
    index = 25
    absolute = base["relative_accel_m_s2"][index] + accel[index]
    from_equation = (-damping * forced["velocity_m_s"][index] - STIFFNESS_N_PER_M * forced["displacement_m"][index]) / MASS_KG
    assert absolute == pytest.approx(from_equation, abs=1e-6)


def test_a_coarser_step_is_not_the_same_history():
    dt = 0.01
    steps = 24
    accel = [_ground(index * dt) for index in range(steps + 1)]
    coarse = sdof_history([-MASS_KG * value for value in accel], dt)
    fine = sdof_history([-MASS_KG * _ground(index * 0.002) for index in range(121)], 0.002)
    assert abs(coarse["displacement_m"][-1] - fine["displacement_m"][-1]) > 1e-6
