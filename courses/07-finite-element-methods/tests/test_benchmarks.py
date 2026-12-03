# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Analytical benchmarks for the bar, truss, beam, triangle, and solvers.

Tolerances are stated in tests/TOLERANCES.md. A pass checks this implementation.
It does not validate an engineering application.
"""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_fem.assembly import contribute, start
from academy_fem.boundary_conditions import solve_system
from academy_fem.elements.bar1d import stiffness as bar_stiffness
from academy_fem.elements.bar1d import strain as bar_strain
from academy_fem.elements.cst2d import area_coordinates, stiffness as cst_stiffness, stress as cst_stress
from academy_fem.elements.truss2d import direction, stiffness as truss_stiffness
from academy_fem.materials import (
    BAR_A_M2,
    BAR_L_M,
    BAR_N_N,
    CANTILEVER_L_M,
    CANTILEVER_P_N,
    E_PA,
    NU,
    TRUSS_AREA_M2,
    TRUSS_P_N,
    plane_stress_matrix,
)
from academy_fem.mesh import rectangle, try_gmsh_rectangle
from academy_fem.solvers import (
    matvec,
    residual_norm,
    solve_dense_numpy,
    solve_linear,
    solve_sparse,
    symmetry_gap,
)
from academy_fem.verification import (
    cantilever,
    cantilever_continuum,
    exact_cantilever_down_m,
    exact_cantilever_rotation_rad,
    truss_model,
    two_element_end_load,
)


def _data(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def test_datasets_are_the_classroom_inputs():
    bar = _data("bar.json")
    truss = _data("truss.json")
    beam = _data("beam.json")
    patch = _data("cst_patch.json")
    assert bar["length_m"] == BAR_L_M
    assert bar["area_m2"] == BAR_A_M2
    assert bar["modulus_pa"] == E_PA
    assert bar["tip_force_n"] == BAR_N_N
    assert truss["apex_load_n"] == TRUSS_P_N
    assert beam["cantilever_length_m"] == CANTILEVER_L_M
    assert beam["cantilever_load_n"] == CANTILEVER_P_N
    assert patch["poisson"] == NU
    assert patch["axial_strain"] == pytest.approx(0.0004)


def test_bar_stiffness_deformation_reaction_strain_and_stress():
    value = E_PA * BAR_A_M2 / 1.0
    assert bar_stiffness(E_PA, BAR_A_M2, 1.0) == [
        [value, -value],
        [-value, value],
    ]
    solved = two_element_end_load()
    analytical = BAR_N_N * BAR_L_M / (E_PA * BAR_A_M2)
    assert solved["displacement"][-1] == pytest.approx(analytical, abs=1e-15)
    assert solved["reaction"][0] == pytest.approx(-BAR_N_N, abs=1e-6)
    half = BAR_L_M / 2.0
    epsilon = bar_strain(half, solved["displacement"][:2])
    assert epsilon == pytest.approx(analytical / BAR_L_M, abs=1e-15)
    assert epsilon * E_PA == pytest.approx(BAR_N_N / BAR_A_M2, rel=1e-12)


def test_bar_equilibrium_and_free_residual():
    element_length = BAR_L_M / 2.0
    stiffness, force = start(3)
    element = bar_stiffness(E_PA, BAR_A_M2, element_length)
    for index in range(2):
        contribute(stiffness, force, [index, index + 1], element)
    force[-1] += BAR_N_N
    solved = solve_system(stiffness, force, {0: 0.0})
    assert abs(sum(solved["reaction"]) + sum(force)) < 1e-6
    assert abs(solved["reaction"][1]) < 1e-6
    assert abs(solved["reaction"][2]) < 1e-6
    assert symmetry_gap(stiffness) == 0.0
    reduced = [[stiffness[i][j] for j in (1, 2)] for i in (1, 2)]
    load = [force[1], force[2]]
    assert residual_norm(reduced, [solved["displacement"][1], solved["displacement"][2]], load) < 1e-6


def test_truss_transformation_symmetry_and_rigid_body():
    cosine, sine, length = direction(0.0, 0.0, 3.0, 4.0)
    assert length == pytest.approx(5.0)
    element = truss_stiffness(0.0, 0.0, 3.0, 4.0, E_PA, TRUSS_AREA_M2)
    scale = E_PA * TRUSS_AREA_M2 / length
    assert element[0][0] == pytest.approx(scale * cosine * cosine, rel=1e-12)
    assert element[0][1] == pytest.approx(scale * cosine * sine, rel=1e-12)
    assert symmetry_gap(element) < 1e-6
    modes = (
        [1.0, 0.0, 1.0, 0.0],
        [0.0, 1.0, 0.0, 1.0],
        [0.0, 0.0, -sine, cosine],
    )
    for mode in modes:
        force = matvec(element, mode)
        assert max(abs(component) for component in force) < 1e-6


def test_truss_matches_joint_equilibrium():
    truss = truss_model()
    assert truss["reaction"][1] == pytest.approx(6_000.0, abs=1e-6)
    assert truss["reaction"][3] == pytest.approx(6_000.0, abs=1e-6)
    assert truss["reaction"][1] + truss["reaction"][3] == pytest.approx(TRUSS_P_N, abs=1e-6)
    for dof in (2, 4, 5):
        assert abs(truss["reaction"][dof]) < 1e-4


def test_cantilever_displacement_rotation_reaction_and_moment():
    tip = cantilever()
    assert tip["down_m"] == pytest.approx(exact_cantilever_down_m(), rel=1e-12, abs=1e-15)
    assert tip["rotation_rad"] == pytest.approx(exact_cantilever_rotation_rad(), rel=1e-12, abs=1e-15)
    assert tip["reaction_n"] == pytest.approx(CANTILEVER_P_N, abs=1e-6)
    # Positive rotation is anticlockwise. The support applies +P L in that
    # direction. The reported moment stores the opposite of that component.
    assert tip["reaction_moment_n_m"] == pytest.approx(-CANTILEVER_P_N * CANTILEVER_L_M, abs=1e-4)


def test_cst_partition_of_unity_and_rigid_motion():
    points = [(0.0, 0.0), (2.0, 0.0), (0.0, 1.0)]
    for x_m, y_m in ((0.0, 0.0), (2.0, 0.0), (0.0, 1.0), (0.5, 0.2)):
        weights = area_coordinates(points, x_m, y_m)
        assert sum(weights) == pytest.approx(1.0, abs=1e-12)
    assert area_coordinates(points, 0.0, 0.0)[0] == pytest.approx(1.0, abs=1e-12)
    assert area_coordinates(points, 2.0, 0.0)[1] == pytest.approx(1.0, abs=1e-12)
    translation = [0.002, -0.003, 0.002, -0.003, 0.002, -0.003]
    assert max(abs(value) for value in cst_stress(points, translation, E_PA, NU)) < 1.0
    cosine, sine, _length = direction(0.0, 0.0, 2.0, 0.0)
    rotation = []
    for x_m, y_m in points:
        rotation.extend((-0.001 * y_m, 0.001 * x_m))
    assert max(abs(value) for value in cst_stress(points, rotation, E_PA, NU)) < 1.0
    assert cosine == pytest.approx(1.0)
    assert sine == pytest.approx(0.0)


def test_plane_stress_patch_from_the_constitutive_matrix():
    elasticity = plane_stress_matrix(E_PA, NU)
    factor = E_PA / (1.0 - NU * NU)
    assert elasticity[0][0] == pytest.approx(factor, rel=1e-12)
    strain = [0.0004, -NU * 0.0004, 0.0]
    stress = matvec(elasticity, strain)
    assert stress[0] == pytest.approx(E_PA * 0.0004, rel=1e-12)
    assert stress[1] == pytest.approx(0.0, abs=1.0)
    assert stress[2] == pytest.approx(0.0, abs=1.0)
    patch = _data("cst_patch.json")
    points = [(0.0, 0.0), (patch["length_m"], 0.0), (0.0, patch["height_m"])]
    end = patch["axial_strain"] * patch["length_m"]
    field = [0.0, 0.0, end, 0.0, 0.0, -NU * patch["axial_strain"] * patch["height_m"]]
    recovered = cst_stress(points, field, patch["modulus_pa"], patch["poisson"])
    assert recovered[0] == pytest.approx(80.0e6, rel=1e-9)
    element, _operator, area = cst_stiffness(
        points, patch["thickness_m"], patch["modulus_pa"], patch["poisson"]
    )
    assert area == pytest.approx(0.5 * patch["length_m"] * patch["height_m"])
    assert symmetry_gap(element) < 1e-6


def test_cst_refinement_keeps_increasing_and_is_not_the_beam():
    coarse = cantilever_continuum(2)
    middle = cantilever_continuum(4)
    fine = cantilever_continuum(8)
    assert middle - coarse > 1e-5
    assert fine - middle > 1e-5
    assert fine < 0.5 * exact_cantilever_down_m()


def test_dense_and_sparse_solvers_agree_and_refuse_a_mechanism():
    reduced = [[2.0e8, -1.0e8], [-1.0e8, 1.0e8]]
    load = [0.0, BAR_N_N]
    educational = solve_linear(reduced, load)
    dense = solve_dense_numpy(reduced, load)
    sparse = solve_sparse(reduced, load)
    for reference in (dense, sparse):
        for left, right in zip(educational, reference):
            assert left == pytest.approx(right, rel=1e-9, abs=1e-12)
    assert residual_norm(reduced, educational, load) < 1e-6
    singular = [[1.0, -1.0], [-1.0, 1.0]]
    for solver in (solve_linear, solve_dense_numpy, solve_sparse):
        with pytest.raises(ValueError, match="No artificial spring"):
            solver(singular, [0.0, 1.0])


def test_structured_mesh_ids_and_optional_gmsh():
    patch = _data("cst_patch.json")
    mesh = rectangle(patch["length_m"], patch["height_m"], patch["columns"], patch["rows"])
    assert mesh["source"] == "structured"
    assert len(mesh["nodes"]) == (patch["columns"] + 1) * (patch["rows"] + 1)
    gmsh = pytest.importorskip("gmsh")
    assert gmsh.__name__ == "gmsh"
    generated = try_gmsh_rectangle(patch["length_m"], patch["height_m"], 0.05)
    assert generated is not None
    assert generated["source"] == "gmsh"
    assert len(generated["nodes"]) >= 3
    assert len(generated["triangles"]) >= 1
    used = {node for triangle in generated["triangles"] for node in triangle}
    assert used <= set(range(len(generated["nodes"])))
