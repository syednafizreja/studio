"""Cable equilibrium, the S4 plate, and the Scordelis roof when CalculiX is present."""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
sys.path.insert(0, str(ROOT.parent / "08-structural-simulation" / "python"))

from academy_shell.formfind import free_joint
from academy_shell.plate import beam_tip_m, tip_displacement, write_plate
from solvers.calculix_run import find_ccx, run_deck

pytest.importorskip("gmsh")


def test_force_density_joint_is_in_equilibrium():
    joint = free_joint(2.0, 500.0, -200.0)
    assert joint["x_m"] == pytest.approx(1.0)
    assert joint["z_m"] == pytest.approx(-0.2)
    assert joint["z_m"] == pytest.approx(joint["closed_z_m"])
    assert joint["residual_n"] < 1e-9


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_shell_plate_approaches_the_beam_tip():
    out = ROOT / "project" / "out"
    model = write_plate(out / "plate_test.inp", 10, 2)
    ran = run_deck(out / "plate_test.inp")
    assert ran.returncode == 0
    uz = tip_displacement(model, (out / "plate_test.dat").read_text(encoding="utf-8", errors="replace"))
    assert uz == pytest.approx(-beam_tip_m(), rel=0.01)


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_scordelis_n4_is_near_the_classical_edge_value():
    out = ROOT / "project" / "out"
    dest = out / "scordelis_n4_test.inp"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "calculix" / "scordelis_n4.inp", dest)
    ran = run_deck(dest)
    assert ran.returncode == 0
    worst = 0.0
    for line in dest.with_suffix(".dat").read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split()
        if len(parts) < 4:
            continue
        try:
            uz = float(parts[3])
        except ValueError:
            continue
        worst = min(worst, uz)
    assert worst == pytest.approx(-0.3024, abs=0.005)
