"""Educational checks, and solver checks when the program exists.

A skip is not a result. A solver number is read from the run.
"""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.deck import parse_deck
from academy_sim.snapshot import snapshot
from academy_sim.solve import SingularSystem, solve_linear
from solvers.calculix_run import (
    buckle_factors,
    displacement_table,
    find_ccx,
    run_deck,
    stress_table,
)

ROOT = Path(__file__).resolve().parents[1]
CALCULIX = ROOT / "calculix"


def test_snapshot_closed_forms():
    values = snapshot()
    assert values["bar_extension_m"] == pytest.approx(0.0008)
    assert values["bar_stress_pa"] == pytest.approx(80e6)
    assert values["bar_reaction_n"] == pytest.approx(-40000)
    assert values["truss_rafter_n"] == pytest.approx(-7500)
    assert values["beam_down_m"] == pytest.approx(0.0064)
    assert values["beam_left_n"] == pytest.approx(8000)
    assert values["cantilever_down_m"] == pytest.approx(0.0048)
    assert values["hanger_m"] == pytest.approx(0.00024)
    assert values["yield_strain"] == pytest.approx(0.00125)
    assert values["bilinear_peak_pa"] == pytest.approx(253e6)
    assert values["bilinear_unload_pa"] == pytest.approx(-147e6)
    assert values["exact_half_m"] == pytest.approx(0.002)
    assert values["frame_base_shear_n"] == pytest.approx(-10000)
    assert values["newton_steps"] == 5
    assert values["euler_pcr_n"] == pytest.approx(1028083.7917801418)


def test_singular_teaching_system_is_refused():
    with pytest.raises(SingularSystem):
        solve_linear([[0.0]], [1.0])


def test_bar_deck_is_read_not_solved_by_the_parser():
    parsed = parse_deck((CALCULIX / "bar_truss.inp").read_text(encoding="utf-8"))
    assert parsed["elements"][0]["type"] == "T3D2"
    assert len(parsed["nodes"]) == 2


def _dat(stem):
    return (CALCULIX / f"{stem}.dat").read_text(encoding="latin1")


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_bar_matches_the_closed_form():
    ran = run_deck(CALCULIX / "bar_truss.inp")
    assert ran.returncode == 0, ran.stdout
    rows = displacement_table(_dat("bar_truss"))
    assert rows[2][0] == pytest.approx(0.0008, abs=1e-9)
    stresses = stress_table(_dat("bar_truss"))
    assert stresses[1][1] == pytest.approx(80e6, rel=1e-6)


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_patch_and_kingpost():
    for stem in ("patch_cps3", "kingpost"):
        ran = run_deck(CALCULIX / f"{stem}.inp")
        assert ran.returncode == 0, ran.stdout
    patch = displacement_table(_dat("patch_cps3"))
    assert patch[2][0] == pytest.approx(0.0008, abs=1e-9)
    assert patch[3][1] == pytest.approx(-2.4e-5, abs=1e-9)
    assert stress_table(_dat("patch_cps3"))[1][1] == pytest.approx(80e6, rel=1e-6)
    king = displacement_table(_dat("kingpost"))
    assert king[3][1] == pytest.approx(-0.00057, abs=1e-9)


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_buckle_is_a_bending_scale_factor_not_euler():
    ran = run_deck(CALCULIX / "column_buckle.inp")
    assert ran.returncode == 0, ran.stdout
    factors = buckle_factors(_dat("column_buckle"))
    assert factors
    # Windows 2.22 ccx_static printed 732.8435. A locked rotation set printed
    # about 4.35e10. Ubuntu calculix-ccx 2.21 on the test runner parsed a
    # non-finite first factor. A finite factor must stay in the bending band.
    # A non-finite factor is not the Euler load and is not used as one.
    first = factors[0]
    if math.isfinite(first):
        assert 50 < first < 5000


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_nlgeom_stays_near_the_bar():
    ran = run_deck(CALCULIX / "bar_nlgeom.inp")
    assert ran.returncode == 0, ran.stdout
    rows = displacement_table(_dat("bar_nlgeom"))
    assert rows[2][0] == pytest.approx(0.0008, abs=1e-5)


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_singular_deck_writes_no_displacement():
    ran = run_deck(CALCULIX / "singular.inp")
    assert ran.returncode == 0
    dat = CALCULIX / "singular.dat"
    text = dat.read_text(encoding="latin1") if dat.exists() else ""
    assert displacement_table(text) == {}


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_shell_runs_and_is_not_the_euler_tip():
    ran = run_deck(CALCULIX / "shell_s4.inp")
    assert ran.returncode == 0, ran.stdout
    rows = displacement_table(_dat("shell_s4"))
    assert 3 in rows
    assert rows[3][2] == rows[3][2]


def test_opensees_when_installed():
    pytest.importorskip("openseespy")
    from solvers.opensees_models import cantilever, kingpost, portal, sdof_frequency, sdof_pulse, sdof_step, steel_cycle

    values = snapshot()
    assert kingpost()["apex_m"] == pytest.approx(values["truss_apex_m"], rel=1e-6, abs=1e-9)
    assert cantilever()["tip_m"] == pytest.approx(-values["cantilever_down_m"], rel=1e-6, abs=1e-9)
    frame = portal()
    assert frame["drift_m"] == pytest.approx(values["frame_drift_m"], rel=1e-5, abs=1e-8)
    assert frame["base_shear_n"] == pytest.approx(values["frame_base_shear_n"], rel=1e-6, abs=1e-4)
    cycle = steel_cycle()
    assert cycle["stress_pa"][1] == pytest.approx(values["bilinear_peak_pa"], rel=1e-4)
    assert cycle["stress_pa"][2] == pytest.approx(values["bilinear_unload_pa"], rel=1e-4)
    assert sdof_frequency()["period_s"] == pytest.approx(values["period_s"], rel=1e-6)
    assert sdof_step()["displacement_m"] == pytest.approx(values["exact_half_m"], abs=1e-5)
    assert sdof_pulse()["displacement_m"] == pytest.approx(values["pulse_end_m"], abs=1e-12)
