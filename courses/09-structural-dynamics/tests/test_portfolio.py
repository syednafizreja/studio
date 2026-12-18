"""OpenSeesPy against an independent Newmark step and the shear-building formula."""

import csv
import math
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

if os.environ.get("REQUIRE_SOLVERS") == "1":
    import openseespy  # noqa: F401
else:
    pytest.importorskip("openseespy")

from academy_dyn.constants import MASS_KG, STIFFNESS_N_PER_M, STOREY_MASS_KG, STOREY_STIFFNESS_N_PER_M, ZETA
from academy_dyn.history import HEADER, write_history_csv, write_history_plots
from academy_dyn.integrate import newmark, newmark_system
from academy_dyn.mdof import modal_damping_ratios, uniform_shear_frequencies, uniform_shear_matrices, uniform_shear_shape
from solvers.opensees_models import (
    sdof_base_excitation,
    sdof_history,
    three_storey_base_excitation,
    three_storey_frequencies,
    three_storey_modes,
)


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


def _dashpot():
    return 2.0 * ZETA * math.sqrt(STOREY_STIFFNESS_N_PER_M * STOREY_MASS_KG)


def _force_at(time, mass):
    scale = -_ground(time)
    return [scale * mass[row][row] for row in range(3)]


def test_storey_dashpots_are_not_five_percent_in_every_mode():
    """c = 2 zeta sqrt(k m) sizes each dashpot from one oscillator.

    C is then proportional to K, so zeta_mode = zeta_ref * omega_mode / sqrt(k/m).
    The three ratios are not all 0.05.
    """
    reference = 0.05
    scale = math.sqrt(STOREY_STIFFNESS_N_PER_M / STOREY_MASS_KG)
    mass, damping, stiff = uniform_shear_matrices(3, dashpot=_dashpot())
    report = modal_damping_ratios(mass, damping, stiff)
    assert report["symmetric"] is True
    assert min(report["damping_eigenvalues"]) >= -1e-8
    expected = tuple(reference * omega / scale for omega in uniform_shear_frequencies(3))
    for got, target in zip(report["zeta"], expected):
        assert got == pytest.approx(target, rel=1e-8, abs=1e-10)
    assert report["zeta"][0] < reference < report["zeta"][2]
    assert abs(report["zeta"][1] - reference) > 0.005


def test_coincident_dashpots_do_not_warn():
    script = r"""
import math, sys
sys.path.insert(0, sys.argv[1])
from academy_dyn.constants import ZETA, STOREY_MASS_KG, STOREY_STIFFNESS_N_PER_M
from solvers.opensees_models import sdof_base_excitation, three_storey_base_excitation
c = 2.0 * ZETA * math.sqrt(STOREY_STIFFNESS_N_PER_M * STOREY_MASS_KG)
three_storey_base_excitation([0.0, 0.1, 0.0], 0.01, dashpot=c)
sdof_base_excitation([0.0, 0.1, 0.0], 0.01, dashpot=c)
"""
    completed = subprocess.run(
        [sys.executable, "-c", script, str(Path(__file__).resolve().parents[1] / "python")],
        capture_output=True,
        text=True,
        check=False,
    )
    blob = completed.stdout + completed.stderr
    assert completed.returncode == 0, blob[-500:]
    assert "ZeroLength" not in blob
    assert "set handler" not in blob


def test_repeated_analyses_do_not_reuse_a_handler():
    """Two solves in one process. wipe() starts each model. The handler is set once."""
    script = r"""
import math, sys
sys.path.insert(0, sys.argv[1])
from academy_dyn.constants import ZETA, STOREY_MASS_KG, STOREY_STIFFNESS_N_PER_M
from solvers.opensees_models import (
    sdof_base_excitation,
    sdof_history,
    three_storey_base_excitation,
    three_storey_frequencies,
)
c = 2.0 * ZETA * math.sqrt(STOREY_STIFFNESS_N_PER_M * STOREY_MASS_KG)
accel = [0.0, 0.1, 0.05, 0.0]

def near(left, right):
    if isinstance(left, (list, tuple)):
        assert len(left) == len(right)
        for item, other in zip(left, right):
            near(item, other)
        return
    assert abs(left - right) < 1e-12

building = three_storey_base_excitation(accel, 0.01, dashpot=c)
again = three_storey_base_excitation(accel, 0.01, dashpot=c)
near(building["relative_displacement_m"], again["relative_displacement_m"])
first = sdof_base_excitation(accel, 0.01, dashpot=c)
second = sdof_base_excitation(accel, 0.01, dashpot=c)
near(first["relative_displacement_m"], second["relative_displacement_m"])
forced = sdof_history([-1000.0, -500.0, 0.0], 0.01, dashpot=c)
forced_again = sdof_history([-1000.0, -500.0, 0.0], 0.01, dashpot=c)
near(forced["displacement_m"], forced_again["displacement_m"])
near(three_storey_frequencies()["omega_rad_s"], three_storey_frequencies()["omega_rad_s"])
print("repeated_ok")
"""
    completed = subprocess.run(
        [sys.executable, "-c", script, str(Path(__file__).resolve().parents[1] / "python")],
        capture_output=True,
        text=True,
        check=False,
    )
    blob = completed.stdout + completed.stderr
    assert completed.returncode == 0, blob[-800:]
    assert "repeated_ok" in completed.stdout
    assert "ZeroLength" not in blob
    assert "set handler" not in blob


def test_shear_matrices_match_the_three_storey_building():
    mass, damping, stiff = uniform_shear_matrices(3, dashpot=0.0)
    assert stiff[0][0] == pytest.approx(2.0 * STOREY_STIFFNESS_N_PER_M)
    assert stiff[2][2] == pytest.approx(STOREY_STIFFNESS_N_PER_M)
    assert stiff[0][1] == pytest.approx(-STOREY_STIFFNESS_N_PER_M)
    assert stiff[1][0] == pytest.approx(-STOREY_STIFFNESS_N_PER_M)
    assert mass[1][1] == pytest.approx(STOREY_MASS_KG)
    assert damping[0][0] == 0.0


def test_modes_follow_the_closed_form_order():
    analytical = [uniform_shear_shape(3, mode) for mode in (1, 2, 3)]
    for (omega, shape), expect, reference in zip(three_storey_modes(), uniform_shear_frequencies(3), analytical):
        assert omega == pytest.approx(expect, rel=1e-8, abs=1e-8)
        pivot = max(range(3), key=lambda index: abs(reference[index]))
        scale = reference[pivot] / shape[pivot]
        for left, right in zip(reference, shape):
            assert left == pytest.approx(scale * right, rel=1e-6, abs=1e-8)


def test_three_storey_transient_matches_matrix_newmark(tmp_path):
    import numpy as np

    dt = 0.002
    steps = 200
    accel = [_ground(index * dt) for index in range(steps + 1)]
    mass, damping, stiff = uniform_shear_matrices(3, dashpot=_dashpot())
    building = three_storey_base_excitation(accel, dt, dashpot=_dashpot())
    independent = newmark_system(mass, damping, stiff, lambda time: _force_at(time, mass), dt, steps)
    gap = max(
        abs(building["relative_displacement_m"][floor][index] - independent["displacement"][index][floor])
        for floor in range(3)
        for index in range(steps + 1)
    )
    assert gap < 1.0e-6
    index = 25
    displacement = np.array([building["relative_displacement_m"][floor][index] for floor in range(3)])
    velocity = np.array([building["relative_velocity_m_s"][floor][index] for floor in range(3)])
    relative = np.array([building["relative_acceleration_m_s2"][floor][index] for floor in range(3)])
    residual = (
        np.asarray(mass) @ relative
        + np.asarray(damping) @ velocity
        + np.asarray(stiff) @ displacement
        + np.asarray(mass) @ np.ones(3) * accel[index]
    )
    assert np.max(np.abs(residual)) < 1.0e-6
    absolute = relative + accel[index]
    from_equation = np.linalg.solve(np.asarray(mass), -(np.asarray(damping) @ velocity + np.asarray(stiff) @ displacement))
    assert absolute == pytest.approx(from_equation, abs=1.0e-6)
    peak = max(abs(value) for floor in building["relative_displacement_m"] for value in floor)
    assert 1.0e-6 < peak < 0.05
    assert all(math.isfinite(value) for floor in building["relative_velocity_m_s"] for value in floor)
    path = write_history_csv(tmp_path / "three_storey.csv", building, accel, dt)
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    assert rows[0] == HEADER
    assert "m_s2" in rows[0][1]
    assert len(rows) == len(accel) + 1
    assert float(rows[index + 1][2]) == pytest.approx(building["relative_displacement_m"][0][index])
    plots = write_history_plots(tmp_path, building, accel, dt, three_storey_modes())
    assert len(plots) == 4
    for plot in plots:
        assert plot.read_bytes().startswith(b"\x89PNG")


def test_two_time_steps_are_not_interchangeable():
    """Average acceleration is unconditionally stable here. The coarse step is still a different history."""
    mass, damping, stiff = uniform_shear_matrices(3, dashpot=_dashpot())
    fine_dt = 0.002
    fine_steps = 200
    fine_accel = [_ground(index * fine_dt) for index in range(fine_steps + 1)]
    coarse_dt = 0.01
    coarse_steps = 40
    coarse_accel = [_ground(index * coarse_dt) for index in range(coarse_steps + 1)]
    fine = three_storey_base_excitation(fine_accel, fine_dt, dashpot=_dashpot())
    coarse = three_storey_base_excitation(coarse_accel, coarse_dt, dashpot=_dashpot())
    fine_ref = newmark_system(mass, damping, stiff, lambda time: _force_at(time, mass), fine_dt, fine_steps)
    coarse_ref = newmark_system(mass, damping, stiff, lambda time: _force_at(time, mass), coarse_dt, coarse_steps)
    fine_gap = abs(fine["relative_displacement_m"][2][-1] - fine_ref["displacement"][-1][2])
    coarse_gap = abs(coarse["relative_displacement_m"][2][-1] - coarse_ref["displacement"][-1][2])
    assert fine_gap < 1.0e-6
    assert coarse_gap < 1.0e-6
    assert abs(fine["relative_displacement_m"][2][-1] - coarse["relative_displacement_m"][2][-1]) > 1.0e-6


def test_a_coarser_step_is_not_the_same_history():
    dt = 0.01
    steps = 24
    accel = [_ground(index * dt) for index in range(steps + 1)]
    coarse = sdof_history([-MASS_KG * value for value in accel], dt)
    fine = sdof_history([-MASS_KG * _ground(index * 0.002) for index in range(121)], 0.002)
    assert abs(coarse["displacement_m"][-1] - fine["displacement_m"][-1]) > 1e-6
