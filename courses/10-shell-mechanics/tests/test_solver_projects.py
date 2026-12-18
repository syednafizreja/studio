"""Cable equilibrium, the S4 plate, Scordelis, and the S8R plate buckling check."""

import os
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
sys.path.insert(0, str(ROOT.parent / "08-structural-simulation" / "python"))

from academy_shell.buckle import reference_line_load_n_per_m, solve_buckle_plate, write_buckle_plate, write_mode_vtu
from academy_shell.formfind import free_joint
from academy_shell.mechanics import plate_ncr
from academy_shell.plate import beam_tip_m, tip_displacement, write_plate, write_plate_vtu
from academy_shell.shell_vtu import normals_agree, parse_calculix_mesh
from academy_sim.strip import _blocks
from solvers.calculix_run import find_ccx, run_deck

if os.environ.get("REQUIRE_SOLVERS") == "1":
    import gmsh  # noqa: F401
else:
    pytest.importorskip("gmsh")


def test_force_density_joint_is_in_equilibrium():
    joint = free_joint(2.0, 500.0, -200.0)
    assert joint["x_m"] == pytest.approx(1.0)
    assert joint["z_m"] == pytest.approx(-0.2)
    assert joint["z_m"] == pytest.approx(joint["closed_z_m"])
    assert joint["residual_n"] < 1e-9


def _require_ccx():
    if find_ccx():
        return
    if os.environ.get("REQUIRE_SOLVERS") == "1":
        pytest.fail("CalculiX ccx was required and was not found")
    pytest.skip("CalculiX ccx is not installed")


def test_scordelis_shell_normals_agree():
    mesh = parse_calculix_mesh((ROOT / "calculix" / "scordelis_n4.inp").read_text(encoding="utf-8"))
    agree, _mean = normals_agree(mesh["nodes"], mesh["elements"])
    assert agree
    assert mesh["element_type"] == "S8R"
    assert mesh["thickness_m"] == pytest.approx(0.25)
    assert mesh["elastic"][0] == pytest.approx(432000000.0)


def test_buckle_deck_states_the_reference_load(tmp_path):
    model = write_buckle_plate(tmp_path / "plate_buckle.inp", 4)
    text = (tmp_path / "plate_buckle.inp").read_text(encoding="utf-8")
    step = text.split("*STEP", 1)[1]
    assert "*BUCKLE" in step
    assert "*CLOAD" in step
    assert "S8R" in text
    assert model["normal_z_min"] > 0.0
    assert model["thickness_m"] == pytest.approx(0.01)
    assert model["reference_force_n"] == pytest.approx(REFERENCE := reference_line_load_n_per_m() * 1.0)
    assert REFERENCE == pytest.approx(10000.0)
    assert plate_ncr() / 0.01 == pytest.approx(72304794.14717479, rel=1e-9)


def test_shell_plate_approaches_the_beam_tip():
    _require_ccx()
    out = ROOT / "project" / "out"
    model = write_plate(out / "plate_test.inp", 10, 2)
    ran = run_deck(out / "plate_test.inp")
    assert ran.returncode == 0
    dat = (out / "plate_test.dat").read_text(encoding="utf-8", errors="replace")
    uz = tip_displacement(model, dat)
    assert uz == pytest.approx(-beam_tip_m(), rel=0.01)
    rows = _blocks(dat, "displacements")
    displacements = {node: row[-1][:3] for node, row in rows.items()}
    vtu = out / "plate_test.vtu"
    write_plate_vtu(vtu, model, displacements)
    piece = ET.parse(vtu).getroot().find("./UnstructuredGrid/Piece")
    assert int(piece.attrib["NumberOfCells"]) == len(model["quads"])
    coords = [float(value) for value in piece.find("Points/DataArray").text.split()]
    right = model["groups"]["right"][0]
    tags = sorted(model["points"])
    position = tags.index(right)
    assert coords[3 * position] == pytest.approx(1.0, abs=1e-8)
    assert abs(uz) < 0.01


def test_scordelis_n4_is_near_the_classical_edge_value():
    _require_ccx()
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


def test_s8r_plate_buckling_matches_the_navier_load():
    """Linear bifurcation of a perfect plate. Not a collapse load.

    Both meshes must sit within 2 percent of N_cr. Agreement of two meshes
    is not physical validation, and a stable Newmark step is not this test.
    """
    _require_ccx()
    out = ROOT / "project" / "out"
    analytical = plate_ncr()
    critical = []
    for count in (8, 12):
        result = solve_buckle_plate(out / f"plate_buckle_test_{count}.inp", count)
        assert not result["warnings"]
        assert result["critical_line_load_n_per_m"] == pytest.approx(analytical, rel=0.02)
        assert result["critical_stress_pa"] == pytest.approx(result["factor"] * 1.0e6)
        assert abs(result["mode"]["uz"]) > abs(result["mode"]["ux"])
        assert abs(result["mode"]["uz"]) > abs(result["mode"]["uy"])
        x_coord, y_coord = result["mode"]["xy"]
        assert x_coord == pytest.approx(0.5, abs=0.2)
        assert y_coord == pytest.approx(0.5, abs=0.2)
        write_mode_vtu(out / f"plate_buckle_test_{count}.vtu", result, result["displacements"])
        critical.append(result["critical_line_load_n_per_m"])
    assert critical[0] == pytest.approx(critical[1], rel=0.02)
