"""Analytical checks. CalculiX checks skip when ccx is absent.

REQUIRE_SOLVERS=1 turns that absence into a failure. A silent skip is not a pass.
"""

import math
import os
from pathlib import Path

import pytest

from academy_shell.arch import load_at, peak_load
from academy_shell.ccx import displacement_table, find_ccx, reaction_table, read_dat, run_deck
from academy_shell.decks import CALCULIX, beam_tip, write_decks
from academy_shell.geometry import cylinder_curvature, sphere_curvature
from academy_shell.mechanics import plate_ncr, zoelly_pressure
from academy_shell.network import classroom_cable, classroom_tripod
from academy_shell.snapshot import SCORDELIS_DEEP, SCORDELIS_TARGET, snapshot

ROOT = Path(__file__).resolve().parents[1]


def test_snapshot_matches_the_hand_equilibrium():
    values = snapshot()
    assert values["tripod_x_m"] == pytest.approx(1.0, abs=1e-12)
    assert values["tripod_y_m"] == pytest.approx(2.0 / 3.0, abs=1e-12)
    assert values["tripod_z_m"] == pytest.approx(1.0, abs=1e-12)
    assert values["tripod_residual_n"] == pytest.approx(0.0, abs=1e-9)
    assert values["cable_x_m"] == pytest.approx(0.5, abs=1e-12)
    assert values["cable_z_m"] == pytest.approx(-0.5, abs=1e-12)
    assert values["cable_residual_n"] == pytest.approx(0.0, abs=1e-9)
    assert classroom_tripod()["residual_n"] < 1e-9
    assert classroom_cable()["residual_n"] < 1e-9


def test_curvature_signs_and_closed_forms():
    curve = cylinder_curvature()
    assert curve["gaussian_1_per_m2"] == 0.0
    assert curve["kappa_2_1_per_m"] == pytest.approx(-0.25)
    assert curve["mean_1_per_m"] == pytest.approx(-0.125)
    sphere = sphere_curvature()
    assert sphere["gaussian_1_per_m2"] == pytest.approx(1.0 / 16.0)
    values = snapshot()
    assert values["hoop_n_per_m"] == pytest.approx(2.0e5)
    assert values["long_n_per_m"] == pytest.approx(1.0e5)
    assert values["hoop_stress_pa"] == pytest.approx(2.0e7)
    assert values["radial_membrane_m"] == pytest.approx(2.0e-4)
    assert values["edge_zone_m"] == pytest.approx(0.2)
    assert values["stiffness_ratio_m2"] == pytest.approx(1.0e-4 / 12.0)
    assert values["plate_ncr_n_per_m"] == pytest.approx(plate_ncr())
    assert values["zoelly_pa"] > 1.0e6
    assert values["scordelis_target"] == SCORDELIS_TARGET
    assert values["scordelis_deep"] == SCORDELIS_DEEP
    assert values["scordelis_deep"] != values["scordelis_target"]


def test_arch_limit_falls_when_the_crown_is_low():
    values = snapshot()
    assert values["arch_peak_n"] > values["arch_imperfect_peak_n"] > 0.0
    assert values["newton_load_n"] == pytest.approx(1000.0, abs=1e-6)
    # The sampled peak is a maximum of the equilibrium path, so a neighbour is lower.
    drop = values["arch_peak_drop_m"]
    assert load_at(drop) >= load_at(drop * 0.5)
    peak, _drop = peak_load()
    assert peak == pytest.approx(values["arch_peak_n"])


def _require_ccx():
    if find_ccx():
        return
    if os.environ.get("REQUIRE_SOLVERS") == "1":
        pytest.fail("CalculiX ccx was required and was not found")
    pytest.skip("CalculiX ccx is not installed")


def test_beam_formula_is_one_millimetre():
    assert beam_tip() == pytest.approx(-0.001)
    assert math.isfinite(plate_ncr())


def test_cantilever_matches_the_beam_and_balances():
    _require_ccx()
    watches = write_decks()
    ran = run_deck(CALCULIX / "cantilever_s8r.inp")
    assert ran.returncode == 0, ran.stdout[-1000:]
    rows = displacement_table(read_dat(CALCULIX / "cantilever_s8r.dat"))
    tip = watches["cantilever_s8r"]
    assert rows[tip][2] == pytest.approx(-0.001, rel=0.01)
    reactions = reaction_table(read_dat(CALCULIX / "cantilever_s8r.dat"))
    assert sum(force[2] for force in reactions.values()) == pytest.approx(10.0, rel=1e-6, abs=1e-4)


def test_scordelis_meshes_approach_the_published_target():
    _require_ccx()
    watches = write_decks()
    found = {}
    for n in (2, 4):
        stem = f"scordelis_n{n}"
        ran = run_deck(CALCULIX / f"{stem}.inp")
        assert ran.returncode == 0, ran.stdout[-1000:]
        assert "Job finished" in ran.stdout
        rows = displacement_table(read_dat(CALCULIX / f"{stem}.dat"))
        vertical = -rows[watches[stem]][2]
        found[n] = vertical
        assert vertical == pytest.approx(SCORDELIS_TARGET, rel=0.05)
    # The finer mesh of this pair is closer to 0.3024 than the coarser mesh.
    assert abs(found[4] - SCORDELIS_TARGET) < abs(found[2] - SCORDELIS_TARGET)


def test_small_nlgeom_stays_at_the_linear_tip():
    _require_ccx()
    watches = write_decks()
    ran = run_deck(CALCULIX / "cantilever_nlgeom.inp")
    assert ran.returncode == 0, ran.stdout[-1000:]
    rows = displacement_table(read_dat(CALCULIX / "cantilever_nlgeom.dat"))
    tip = rows[watches["cantilever_nlgeom"]][2]
    assert tip == pytest.approx(-0.001, rel=0.01)
    # This load does not move the geometric answer off the linear shell.
    linear = displacement_table(read_dat(CALCULIX / "cantilever_s8r.dat"))
    assert tip == pytest.approx(linear[watches["cantilever_s8r"]][2], rel=1e-4, abs=1e-8)


def test_sources_file_names_the_commits():
    text = (ROOT / "verification" / "SOURCES.md").read_text(encoding="utf-8")
    for token in ("063352b", "e3a724f", "d2f850e", "ShellForm", "ShellBench", "ribshell"):
        assert token in text
