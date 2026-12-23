"""OpenSees Tcl comparison with the independent NiTi truss. A missing binary fails."""

import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1] / "project"
sys.path.insert(0, str(PROJECT))

from run_niti_brace import run_case  # noqa: E402

COURSE11 = Path(__file__).resolve().parents[2] / "11-computational-materials" / "python"
sys.path.insert(0, str(COURSE11))

from academy_materials.brace_truss import BraceModel  # noqa: E402


def _assert_close(report: dict) -> None:
    worst = report["worst_abs"]
    assert worst["roof"] < 1e-8
    assert worst["strain"] < 1e-8
    assert worst["z"] < 1e-7
    assert worst["stress"] < 1e-4
    assert worst["tangent"] < 1e-3
    assert worst["force"] < 1e-3
    assert worst["shear"] < 1e-3


def test_classroom_truss_matches_the_python_reference(tmp_path: Path):
    report = run_case(BraceModel(), tmp_path, "classroom")
    _assert_close(report)


def test_a_wider_bay_and_a_larger_brace_still_match(tmp_path: Path):
    model = BraceModel(width_mm=5000.0, height_mm=3000.0, brace_area_mm2=150.0)
    report = run_case(model, tmp_path, "wider")
    _assert_close(report)
