# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Hand values for the teaching geometry.

ROUND = 1e-9 is a programming tolerance for values that are exact in ordinary
arithmetic, such as a crown height of 1.2 and an Euler number of 1.
It is not a geometric tolerance for identifying nodes, and not a mesh-quality limit.

Passing this file does not validate a shell as a structure.
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

ROUND = 1e-9


def test_teaching_points_match_the_member():
    path = Path(__file__).resolve().parents[1] / "samples" / "teaching_points.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert g.distance(data["member"]["a"], data["member"]["b"]) == pytest.approx((52.0) ** 0.5, abs=ROUND)
    assert data["floor_point"] == [2, 4.5, 3]
    assert data["line"]["origin"] == [0, 5, 0]


def test_member_and_arch_match_hand_arithmetic():
    assert g.distance(g.NODE_A, g.NODE_B) == pytest.approx((52.0) ** 0.5, abs=ROUND)
    assert g.circular_arch_radius(8.0, 2.0) == pytest.approx(5.0, abs=ROUND)
    assert g.parabola_crown_curvature(8.0, 2.0) == pytest.approx(0.25, abs=ROUND)
    assert g.circle_curvature(5.0) == pytest.approx(0.2, abs=ROUND)


def test_shell_crown_and_meshes():
    crown = g.shell_crown_curvature()
    assert g.shell_height(0.0, 0.0) == pytest.approx(1.2, abs=ROUND)
    assert crown["k1"] == pytest.approx(-0.15, abs=ROUND)
    assert crown["k2"] == pytest.approx(-4.0 / 15.0, abs=ROUND)
    assert crown["K"] == pytest.approx(0.04, abs=ROUND)
    assert crown["H"] == pytest.approx(-5.0 / 24.0, abs=ROUND)
    coarse = g.mesh_counts(*g.surface_mesh(4, 3))
    fine = g.mesh_counts(*g.surface_mesh(8, 6))
    assert coarse["euler"] == 1
    assert fine["euler"] == 1
    assert coarse["vertices"] == 20
    assert fine["vertices"] == 63
    assert g.chord_error(2.0) == pytest.approx(0.075, abs=1e-12)
    assert g.chord_error(1.0) == pytest.approx(0.01875, abs=1e-12)


def test_triangle_definitions_and_msh_round_trip():
    right = g.triangle_metrics((0.0, 0.0), (1.0, 0.0), (0.0, 1.0))
    assert right["jacobian"] == pytest.approx(1.0, abs=ROUND)
    assert right["skew"] == pytest.approx(0.25, abs=1e-9)
    assert g.triangle_metrics((0.0, 0.0), (1.0, 0.0), (2.0, 0.0))["jacobian"] == pytest.approx(0.0, abs=ROUND)
    nodes, triangles = g.surface_mesh(4, 3)
    text = g.write_msh(nodes, triangles, "shell")
    found = g.read_msh_counts(text)
    assert found == {"nodes": 20, "triangles": 24, "physical": "shell"}


def test_scipy_linear_gap_is_half_a_metre():
    gap = g.parabola_interpolation_gap()
    assert gap["gap_m"] == pytest.approx(0.5, abs=ROUND)
    assert gap["true_m"] == pytest.approx(2.0, abs=ROUND)


def test_rotation_preserves_length_and_turns_the_axis():
    start = (4.0, 0.0, 0.0)
    turned = g.rotate_xy(start, 90.0)
    assert turned[0] == pytest.approx(0.0, abs=ROUND)
    assert turned[1] == pytest.approx(4.0, abs=ROUND)
    assert g.norm(turned) == pytest.approx(g.norm(start), abs=ROUND)
    assert g.dot(turned, start) == pytest.approx(0.0, abs=1e-9)


def test_shell_boundary_normal_and_connectivity():
    assert g.shell_height(4.0, 0.0) == pytest.approx(0.0, abs=ROUND)
    assert g.shell_height(0.0, 3.0) == pytest.approx(0.0, abs=ROUND)
    assert g.shell_height(-4.0, 3.0) == pytest.approx(0.0, abs=ROUND)
    normal = g.shell_normal(0.0, 0.0)
    assert normal[1] == pytest.approx(1.0, abs=ROUND)
    assert g.norm(normal) == pytest.approx(1.0, abs=ROUND)
    nodes, triangles = g.surface_mesh(4, 3)
    assert g.duplicate_pairs(nodes) == 0
    used = {index for triangle in triangles for index in triangle}
    assert used == set(range(len(nodes)))
    assert all(len(triangle) == 3 for triangle in triangles)


def test_curve_values_and_planar_curvature():
    point = g.bezier_quadratic(g.BEZIER, 0.5)
    assert point[1] == pytest.approx(2.0, abs=ROUND)
    spline = g.bspline_quadratic_segment(g.BEZIER, 0.5)
    assert spline[1] == pytest.approx(3.0, abs=ROUND)
    # y = 4 h x (L-x) / L^2, at the crown slope is zero and y'' = -8h/L^2.
    signed = g.planar_curvature(1.0, 0.0, 0.0, -8.0 * 2.0 / 64.0)
    assert signed == pytest.approx(-0.25, abs=ROUND)


def test_gmsh_panel_is_optional():
    import importlib.util

    if importlib.util.find_spec("gmsh") is None:
        pytest.skip("Gmsh is not installed. The structured mesh remains the checked mesh.")
    import gmsh

    gmsh.initialize()
    try:
        gmsh.model.add("course06-panel")
        factory = gmsh.model.geo
        factory.addPoint(0, 0, 0, 0.5, 1)
        factory.addPoint(2, 0, 0, 0.5, 2)
        factory.addPoint(2, 1, 0, 0.5, 3)
        factory.addPoint(0, 1, 0, 0.5, 4)
        factory.addLine(1, 2, 1)
        factory.addLine(2, 3, 2)
        factory.addLine(3, 4, 3)
        factory.addLine(4, 1, 4)
        factory.addCurveLoop([1, 2, 3, 4], 1)
        factory.addPlaneSurface([1], 1)
        gmsh.model.addPhysicalGroup(2, [1], 1, "panel")
        factory.synchronize()
        gmsh.model.mesh.generate(2)
        tags, _coords, _params = gmsh.model.mesh.getNodes()
        assert len(tags) > 0
    finally:
        gmsh.finalize()
