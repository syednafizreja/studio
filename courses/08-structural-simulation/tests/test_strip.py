"""Gmsh strip and the CalculiX plane-stress result. Theory is the reference."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.strip import measure, mesh, reference, solve, write_inp, write_vtu
from solvers.calculix_run import find_ccx

pytest.importorskip("gmsh")


def test_reference_and_physical_groups():
    values = reference()
    assert values["extension_m"] == pytest.approx(0.0005)
    assert values["contraction_m"] == pytest.approx(0.00003)
    assert values["resultant_n"] == pytest.approx(200000.0)
    sample = mesh(4, 2)
    assert len(sample["quads"]) == 8
    for name in ("domain", "left", "right", "bottom", "top"):
        assert sample["groups"][name]


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_matches_the_uniform_tension():
    values = reference()
    out = Path(__file__).resolve().parents[1] / "project" / "out"
    for count in (4, 8):
        model = write_inp(mesh(count, count // 2), out / f"strip_test_{count}.inp")
        solved = solve(out / f"strip_test_{count}.inp")
        got = measure(model, solved["dat"])
        vtu = out / f"strip_test_{count}.vtu"
        write_vtu(vtu, model, got["displacements"])
        text = vtu.read_text(encoding="utf-8")
        assert "displacement_m" in text
        assert got["extension_m"] == pytest.approx(values["extension_m"], abs=1e-8)
        assert got["contraction_m"] == pytest.approx(values["contraction_m"], abs=1e-8)
        assert got["reaction_n"] == pytest.approx(-values["resultant_n"], abs=1e-2)
        assert got["stress_xx_pa"] == pytest.approx(values["stress_xx_pa"], rel=1e-6)
        assert got["stress_yy_pa"] == pytest.approx(0.0, abs=10.0)
