"""Gmsh strip and the CalculiX plane-stress result. Theory is the reference."""

import math
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_sim.strip import element_stresses, measure, mesh, reference, solve, write_inp, write_vtu
from solvers.calculix_run import find_ccx

if os.environ.get("REQUIRE_SOLVERS") == "1":
    import gmsh  # noqa: F401
else:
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


def _require_ccx():
    if find_ccx():
        return
    if os.environ.get("REQUIRE_SOLVERS") == "1":
        pytest.fail("CalculiX ccx was required and was not found")
    pytest.skip("CalculiX ccx is not installed")


def test_commands_stay_distinct(tmp_path):
    script = ROOT / "project" / "run_project.py"
    checked = subprocess.run(
        [sys.executable, "-I", str(script), "--check"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert checked.returncode == 0, checked.stderr
    assert "0.0005" in checked.stdout
    assert "quads" not in checked.stdout
    out = ROOT / "project" / "out"
    held = []
    for name in ("strip_8.dat", "strip_8.json", "strip_8.inp"):
        path = out / name
        if path.exists():
            held.append((path, path.read_bytes()))
            path.unlink()
    try:
        missing = subprocess.run(
            [sys.executable, "-I", str(script), "--convert"],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            check=False,
        )
        assert missing.returncode == 2
        assert "--solve" in missing.stdout
        unsolved = subprocess.run(
            [sys.executable, "-I", str(script), "--solve"],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            check=False,
        )
        assert unsolved.returncode == 2
        assert "--mesh" in unsolved.stdout
    finally:
        for path, payload in held:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload)


def test_vtu_refuses_a_missing_element():
    sample = mesh(2, 1)
    model = write_inp(sample, ROOT / "project" / "out" / "strip_partial.inp")
    with pytest.raises(RuntimeError, match="element 1"):
        write_vtu(ROOT / "project" / "out" / "strip_partial.vtu", model, {}, {})


def test_calculix_matches_the_uniform_tension():
    _require_ccx()
    values = reference()
    out = ROOT / "project" / "out"
    for count in (4, 8):
        model = write_inp(mesh(count, count // 2), out / f"strip_test_{count}.inp")
        solved = solve(out / f"strip_test_{count}.inp")
        got = measure(model, solved["dat"])
        stresses = element_stresses(solved["dat"])
        vtu = out / f"strip_test_{count}.vtu"
        write_vtu(vtu, model, got["displacements"], stresses)
        _assert_vtu(vtu, model, got, stresses, values)
        assert got["extension_m"] == pytest.approx(values["extension_m"], abs=1e-8)
        assert got["contraction_m"] == pytest.approx(values["contraction_m"], abs=1e-8)
        assert got["reaction_n"] == pytest.approx(-values["resultant_n"], abs=1e-2)
        assert got["stress_xx_pa"] == pytest.approx(values["stress_xx_pa"], rel=1e-6)
        assert got["stress_yy_pa"] == pytest.approx(0.0, abs=10.0)


def _assert_vtu(path, model, got, stresses, values):
    tree = ET.parse(path)
    piece = tree.getroot().find("./UnstructuredGrid/Piece")
    assert int(piece.attrib["NumberOfPoints"]) == len(model["points"])
    assert int(piece.attrib["NumberOfCells"]) == len(model["quads"])
    names = [array.attrib["Name"] for array in piece.find("PointData")]
    assert names == ["displacement_m", "displacement_magnitude_m"]
    cell_names = [array.attrib["Name"] for array in piece.find("CellData")]
    assert cell_names == ["stress_xx_pa", "stress_yy_pa", "stress_xy_pa", "von_mises_from_averaged_components_pa"]
    coords = [float(value) for value in piece.find("Points/DataArray").text.split()]
    assert len(coords) == 3 * len(model["points"])
    connectivity = [int(value) for value in piece.find("Cells/DataArray[@Name='connectivity']").text.split()]
    assert len(connectivity) == 4 * len(model["quads"])
    assert min(connectivity) == 0
    assert max(connectivity) == len(model["points"]) - 1
    displacement = [float(value) for value in piece.find("PointData/DataArray[@Name='displacement_m']").text.split()]
    magnitude = [float(value) for value in piece.find("PointData/DataArray[@Name='displacement_magnitude_m']").text.split()]
    assert all(math.isfinite(value) for value in displacement + magnitude + coords)
    tags = sorted(model["points"])
    for position, tag in enumerate(tags):
        ux, uy, uz = got["displacements"][tag][:3]
        assert magnitude[position] == pytest.approx(math.hypot(ux, uy, uz), rel=1e-6, abs=1e-12)
        assert coords[3 * position] == pytest.approx(model["points"][tag][0], abs=1e-8)
    stress = [float(value) for value in piece.find("CellData/DataArray[@Name='stress_xx_pa']").text.split()]
    mises = [float(value) for value in piece.find("CellData/DataArray[@Name='von_mises_from_averaged_components_pa']").text.split()]
    for element, value in enumerate(stress, start=1):
        assert value == pytest.approx(stresses[element]["stress_xx_pa"], rel=1e-6, abs=1.0)
        assert value == pytest.approx(values["stress_xx_pa"], rel=1e-6)
        assert mises[element - 1] == pytest.approx(stresses[element]["von_mises_from_averaged_components_pa"], rel=1e-6, abs=1.0)
    if os.environ.get("REQUIRE_SOLVERS") == "1":
        import meshio
    else:
        meshio = pytest.importorskip("meshio")
    field = meshio.read(path)
    assert field.point_data["displacement_m"].shape == (len(model["points"]), 3)
    assert field.cell_data["von_mises_from_averaged_components_pa"][0].shape[0] == len(model["quads"])
