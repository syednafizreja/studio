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

from academy_shell.buckle import mesh_study, reference_line_load_n_per_m, write_buckle_plate
from academy_shell.formfind import cable_net, free_joint, teaching_cable_net, write_cable_net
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
    assert model["reference_force_n"] == pytest.approx(reference_line_load_n_per_m())
    assert reference_line_load_n_per_m() == pytest.approx(10000.0)
    v_fixed = [line for line in text.splitlines() if ", 2, 2, 0" in line]
    assert len(v_fixed) == 1
    assert model["in_plane"].startswith("u fixed on x=0")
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


def test_teaching_cable_net_is_in_equilibrium(tmp_path):
    solved = teaching_cable_net()
    assert solved["not_a_shell"] is True
    assert len(solved["free"]) == 4
    assert len(solved["fixed"]) == 12
    assert len(solved["cables"]) == 33
    for node in solved["fixed"]:
        assert solved["coordinates_m"][node][2] == pytest.approx(0.0)
    for cable in solved["cables"]:
        assert cable["length_m"] > 0.0
        assert cable["tension_n"] > 0.0
        assert cable["force_density_n_per_m"] == pytest.approx(500.0)
    assert solved["residual_peak_n"] < 1e-8
    expected = {
        5: (1.0, 1.0, -0.123076923077),
        6: (2.0, 1.0, -0.107692307692),
        9: (1.0, 2.0, -0.107692307692),
        10: (2.0, 2.0, -0.123076923077),
    }
    for node, point in expected.items():
        assert solved["coordinates_m"][node] == pytest.approx(point, abs=1e-9)
    paths = write_cable_net(tmp_path, solved)
    text = paths["nodes_csv"].read_text(encoding="utf-8")
    assert "residual_z_n" in text
    assert "cable net" in paths["svg"].read_text(encoding="utf-8").lower()
    with pytest.raises(ValueError, match="positive"):
        cable_net({1: (0.0, 0.0, 0.0), 2: (1.0, 0.0, 0.0)}, [(1, 2, -1.0)], {}, {1})
    with pytest.raises(RuntimeError, match="singular"):
        cable_net({1: (0.0, 0.0, 0.0), 2: (1.0, 0.0, 0.0)}, [], {}, {2})


def test_s8r_plate_buckling_mesh_study():
    """Linear bifurcation of a perfect plate. Not a collapse load.

    Four meshes use one support set and one reference load. A finer mesh is
    not required to sit closer to N_cr. The comparison is not a failure load.
    """
    _require_ccx()
    rows = mesh_study(ROOT / "project" / "out" / "buckle_study")
    assert [row["nx"] for row in rows] == [8, 12, 16, 24]
    for row in rows:
        assert not row["warnings"]
        assert row["elements"] == row["nx"] * row["nx"]
        assert abs(row["mode_uz"]) > abs(row["mode_ux"])
        assert abs(row["mode_uz"]) > abs(row["mode_uy"])
        assert row["mode_xy"][0] == pytest.approx(0.5, abs=0.2)
        assert row["mode_xy"][1] == pytest.approx(0.5, abs=0.2)
        assert abs(row["relative_error"]) < 0.02
    # The recorded sequence may rise or fall. Both directions are kept.
