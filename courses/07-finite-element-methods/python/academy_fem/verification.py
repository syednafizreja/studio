# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Classroom models and the checks that lock them. A passing check is not a code approval."""

import math

from academy_fem.assembly import contribute, start
from academy_fem.boundary_conditions import solve_system
from academy_fem.elements.bar1d import stiffness as bar_stiffness
from academy_fem.elements.bar1d import stiffness_gauss as bar_stiffness_gauss
from academy_fem.elements.bar1d import uniform_load as bar_uniform_load
from academy_fem.elements.beam2d import displacement_at, point_load, sagging_moment
from academy_fem.elements.beam2d import stiffness as beam_stiffness
from academy_fem.elements.beam2d import stiffness_gauss as beam_stiffness_gauss
from academy_fem.elements.beam2d import uniform_load as beam_uniform_load
from academy_fem.elements.cst2d import stiffness as cst_stiffness
from academy_fem.elements.cst2d import stress as cst_stress
from academy_fem.elements.truss2d import stiffness as truss_stiffness
from academy_fem.materials import (
    BAR_A_M2,
    BAR_L_M,
    BAR_N_N,
    BAR_Q_N_PER_M,
    BEAM_A_M,
    BEAM_L_M,
    BEAM_P_N,
    CANTILEVER_L_M,
    CANTILEVER_P_N,
    DEPTH_M,
    E_PA,
    NU,
    STRIP_HEIGHT_M,
    STRIP_THICKNESS_M,
    TRUSS_AREA_M2,
    TRUSS_HEIGHT_M,
    TRUSS_P_N,
    TRUSS_SPAN_M,
    UDL_N_PER_M,
    WIDTH_M,
    flexural_rigidity,
    plane_strain_matrix,
    plane_stress_matrix,
    second_moment_m4,
)
from academy_fem.mesh import rectangle
from academy_fem.postprocess import continuum_response, truss_response
from academy_fem.shape_functions import bar_shape, integrate_gauss, quadratic_shape


def bar_extension_m(force_n=BAR_N_N, length_m=BAR_L_M, area_m2=BAR_A_M2, modulus_pa=E_PA):
    return force_n * length_m / (modulus_pa * area_m2)


def distributed_displacement_m(x_m, force_per_m=BAR_Q_N_PER_M, length_m=BAR_L_M, area_m2=BAR_A_M2, modulus_pa=E_PA):
    """Fixed at 0, free at L, uniform axial load. u(x) = q (L x - x^2 / 2) / (EA)."""
    return force_per_m * (length_m * x_m - 0.5 * x_m * x_m) / (modulus_pa * area_m2)


def assemble_bar(elements, modulus_pa, area_m2, length_m, force_per_m=0.0, tip_force_n=0.0):
    element_length = length_m / elements
    stiffness, force = start(elements + 1)
    for index in range(elements):
        contribute(
            stiffness,
            force,
            [index, index + 1],
            bar_stiffness(modulus_pa, area_m2, element_length),
            bar_uniform_load(force_per_m, element_length),
        )
    force[-1] += tip_force_n
    solved = solve_system(stiffness, force, {0: 0.0})
    return solved


def two_element_end_load():
    return assemble_bar(2, E_PA, BAR_A_M2, BAR_L_M, tip_force_n=BAR_N_N)


def two_element_distributed():
    return assemble_bar(2, E_PA, BAR_A_M2, BAR_L_M, force_per_m=BAR_Q_N_PER_M)


def three_element_end_load():
    return assemble_bar(3, E_PA, BAR_A_M2, BAR_L_M, tip_force_n=BAR_N_N)


def prescribed_end(imposed_m=0.0001):
    """No applied load. The left node is moved. Kff uf = Ff - Kfc uc with Ff = 0."""
    element = bar_stiffness(E_PA, BAR_A_M2, 1.0)
    stiffness, force = start(3)
    contribute(stiffness, force, [0, 1], element)
    contribute(stiffness, force, [1, 2], element)
    return solve_system(stiffness, force, {0: imposed_m})


def truss_model():
    """Course 05 king-post. A pin, B roller, 12 kN down at the apex. Tension positive."""
    nodes = [(0.0, 0.0), (TRUSS_SPAN_M, 0.0), (TRUSS_SPAN_M / 2.0, TRUSS_HEIGHT_M)]
    members = [(0, 2), (1, 2), (0, 1)]
    stiffness, force = start(6)
    stored = []
    for node_i, node_j in members:
        element = truss_stiffness(*nodes[node_i], *nodes[node_j], E_PA, TRUSS_AREA_M2)
        dofs = [2 * node_i, 2 * node_i + 1, 2 * node_j, 2 * node_j + 1]
        contribute(stiffness, force, dofs, element)
        stored.append(
            {
                "nodes": (node_i, node_j),
                "xy": (nodes[node_i], nodes[node_j]),
                "modulus_pa": E_PA,
                "area_m2": TRUSS_AREA_M2,
            }
        )
    force[5] = -TRUSS_P_N
    solved = solve_system(stiffness, force, {0: 0.0, 1: 0.0, 3: 0.0})
    forces = truss_response(stored, solved["displacement"])
    return {
        "displacement": solved["displacement"],
        "reaction": solved["reaction"],
        "rafter_left_n": forces[0],
        "rafter_right_n": forces[1],
        "chord_n": forces[2],
        "apex_down_m": -solved["displacement"][5],
    }


def _beam_nodes(spans):
    positions = [0.0]
    for span in spans:
        positions.append(positions[-1] + span)
    return positions


def solve_beam(spans, prescribed, applied=None, uniform=0.0):
    """Horizontal Euler-Bernoulli beam. applied maps a node to an upward point force."""
    positions = _beam_nodes(spans)
    dof_count = 2 * len(positions)
    stiffness, force = start(dof_count)
    inertia = second_moment_m4()
    for index, span in enumerate(spans):
        dofs = [2 * index, 2 * index + 1, 2 * index + 2, 2 * index + 3]
        element_force = beam_uniform_load(uniform, span) if uniform else None
        contribute(stiffness, force, dofs, beam_stiffness(E_PA, inertia, span), element_force)
    if applied:
        for node, value in applied.items():
            force[2 * node] += value
    solved = solve_system(stiffness, force, prescribed)
    solved["positions"] = positions
    solved["spans"] = spans
    return solved


def sample_beam(solved, x_m):
    positions = solved["positions"]
    spans = solved["spans"]
    for index, span in enumerate(spans):
        left = positions[index]
        right = positions[index + 1]
        if x_m <= right + 1e-12:
            xi = 2.0 * (x_m - left) / span - 1.0
            nodal = solved["displacement"][2 * index : 2 * index + 4]
            return displacement_at(xi, span, nodal)
    raise ValueError("x is outside the beam.")


def moment_at(solved, x_m):
    positions = solved["positions"]
    spans = solved["spans"]
    inertia = second_moment_m4()
    for index, span in enumerate(spans):
        right = positions[index + 1]
        if x_m <= right + 1e-12:
            xi = 2.0 * (x_m - positions[index]) / span - 1.0
            nodal = solved["displacement"][2 * index : 2 * index + 4]
            return sagging_moment(xi, span, E_PA, inertia, nodal)
    raise ValueError("x is outside the beam.")


def classroom_beam():
    solved = solve_beam([BEAM_A_M, BEAM_L_M - BEAM_A_M], {0: 0.0, 4: 0.0}, {1: -BEAM_P_N})
    return {
        "down_m": -sample_beam(solved, BEAM_A_M),
        "left_n": solved["reaction"][0],
        "right_n": solved["reaction"][4],
        "moment_n_m": moment_at(solved, BEAM_A_M),
        "rotation_rad": solved["displacement"][3],
    }


def one_element_point_beam():
    element_force = point_load(BEAM_L_M, BEAM_A_M, -BEAM_P_N)
    # Rebuild with the interior load. solve_beam has no interior point, so assemble directly.
    inertia = second_moment_m4()
    stiffness, force = start(4)
    contribute(stiffness, force, [0, 1, 2, 3], beam_stiffness(E_PA, inertia, BEAM_L_M), element_force)
    solved = solve_system(stiffness, force, {0: 0.0, 2: 0.0})
    solved["positions"] = [0.0, BEAM_L_M]
    solved["spans"] = [BEAM_L_M]
    return {
        "down_m": -sample_beam(solved, BEAM_A_M),
        "left_n": solved["reaction"][0],
        "moment_n_m": moment_at(solved, BEAM_A_M),
    }


def cantilever():
    inertia = second_moment_m4()
    stiffness, force = start(4)
    contribute(
        stiffness,
        force,
        [0, 1, 2, 3],
        beam_stiffness(E_PA, inertia, CANTILEVER_L_M),
        [0.0, 0.0, -CANTILEVER_P_N, 0.0],
    )
    solved = solve_system(stiffness, force, {0: 0.0, 1: 0.0})
    return {
        "down_m": -solved["displacement"][2],
        "rotation_rad": -solved["displacement"][3],
        "reaction_n": solved["reaction"][0],
        "reaction_moment_n_m": -solved["reaction"][1],
    }


def exact_cantilever_down_m():
    return CANTILEVER_P_N * CANTILEVER_L_M**3 / (3.0 * flexural_rigidity())


def exact_cantilever_rotation_rad():
    return CANTILEVER_P_N * CANTILEVER_L_M**2 / (2.0 * flexural_rigidity())


def exact_udl_down_m(x_m, intensity=UDL_N_PER_M, span_m=BEAM_L_M):
    rigidity = flexural_rigidity()
    return intensity * x_m * (span_m**3 - 2.0 * span_m * x_m**2 + x_m**3) / (24.0 * rigidity)


def udl_model(elements, place_m):
    span = BEAM_L_M / elements
    spans = [span] * elements
    prescribed = {0: 0.0, 2 * elements: 0.0}
    solved = solve_beam(spans, prescribed, uniform=-UDL_N_PER_M)
    return -sample_beam(solved, place_m)


def wrong_support():
    """Pins at x = 0 and at the loaded node x = 2 m. The tip is free. The load sits on a support."""
    solved = solve_beam([BEAM_A_M, BEAM_L_M - BEAM_A_M], {0: 0.0, 2: 0.0}, {1: -BEAM_P_N})
    return {
        "tip_down_m": -solved["displacement"][4],
        "left_n": solved["reaction"][0],
        "load_node_n": solved["reaction"][2],
    }


def gauss_quadratic_error(points):
    exact = 2.0 / 3.0
    estimate = integrate_gauss(lambda xi: xi * xi, points)
    return exact - estimate


def matrix_gap(left, right):
    gap = 0.0
    for row in range(len(left)):
        for col in range(len(left[row])):
            gap = max(gap, abs(left[row][col] - right[row][col]))
    return gap


def eigenvalues_2(matrix):
    trace = matrix[0][0] + matrix[1][1]
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    root = math.sqrt(max(0.0, trace * trace - 4.0 * determinant))
    return (trace - root) / 2.0, (trace + root) / 2.0


def _continuum(mesh, prescribed, force=None):
    dof_count = 2 * len(mesh["nodes"])
    stiffness, load = start(dof_count)
    for triangle in mesh["triangles"]:
        points = [mesh["nodes"][node] for node in triangle]
        element, _operator, _area = cst_stiffness(points, STRIP_THICKNESS_M, E_PA, NU, "stress")
        dofs = []
        for node in triangle:
            dofs.extend((2 * node, 2 * node + 1))
        contribute(stiffness, load, dofs, element)
    if force:
        for dof, value in force.items():
            load[dof] += value
    return solve_system(stiffness, load, prescribed)


def patch_strip():
    """Uniaxial plane stress on two triangles. The linear field is in the element space."""
    mesh = rectangle(BAR_L_M, STRIP_HEIGHT_M, 1, 1)
    strain_x = BAR_N_N / (E_PA * BAR_A_M2)
    prescribed = {}
    for index, (x_coord, y_coord) in enumerate(mesh["nodes"]):
        prescribed[2 * index] = strain_x * x_coord
        prescribed[2 * index + 1] = -NU * strain_x * y_coord
    solved = _continuum(mesh, prescribed)
    stresses = continuum_response(mesh, solved["displacement"], E_PA, NU, "stress")
    return stresses


def loaded_strip():
    """Same rectangle, left end fixed in x, bottom-left fixed in y, 40 kN shared by the two right nodes."""
    mesh = rectangle(BAR_L_M, STRIP_HEIGHT_M, 1, 1)
    across = 2
    prescribed = {1: 0.0}
    for row in range(2):
        prescribed[2 * (row * across)] = 0.0
    right_bottom = 1
    right_top = across + 1
    force = {2 * right_bottom: BAR_N_N / 2.0, 2 * right_top: BAR_N_N / 2.0}
    solved = _continuum(mesh, prescribed, force)
    return continuum_response(mesh, solved["displacement"], E_PA, NU, "stress")


def rigid_triangle():
    points = [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)]
    displacement = [0.001, -0.002, 0.001, -0.002, 0.001, -0.002]
    return cst_stress(points, displacement, E_PA, NU, "stress")


def cantilever_continuum(columns, rows=2):
    """Plane-stress strip of the beam cross-section, built-in at the left, tip load shared by the right edge.

    The Euler-Bernoulli tip is a different theory. This value is the CST answer for this mesh.
    """
    length = CANTILEVER_L_M
    height = DEPTH_M
    mesh = rectangle(length, height, columns, rows)
    across = columns + 1
    prescribed = {}
    for row in range(rows + 1):
        node = row * across
        prescribed[2 * node] = 0.0
        prescribed[2 * node + 1] = 0.0
    share = CANTILEVER_P_N / (rows + 1)
    force = {}
    for row in range(rows + 1):
        node = row * across + columns
        force[2 * node + 1] = -share
    # The beam thickness is the out-of-plane width. Override the strip thickness for this model.
    dof_count = 2 * len(mesh["nodes"])
    stiffness, load = start(dof_count)
    for triangle in mesh["triangles"]:
        points = [mesh["nodes"][node] for node in triangle]
        element, _operator, _area = cst_stiffness(points, WIDTH_M, E_PA, NU, "stress")
        dofs = []
        for node in triangle:
            dofs.extend((2 * node, 2 * node + 1))
        contribute(stiffness, load, dofs, element)
    for dof, value in force.items():
        load[dof] += value
    solved = solve_system(stiffness, load, prescribed)
    tip = []
    for row in range(rows + 1):
        node = row * across + columns
        tip.append(solved["displacement"][2 * node + 1])
    centre = tip[len(tip) // 2]
    return -centre


def checklist():
    return (
        "geometry",
        "material",
        "loads",
        "boundary conditions",
        "analysis type",
        "output",
    )


def snapshot():
    end_load = two_element_end_load()
    distributed = two_element_distributed()
    three = three_element_end_load()
    truss = truss_model()
    beam = classroom_beam()
    single = one_element_point_beam()
    tip = cantilever()
    wrong = wrong_support()
    patch = patch_strip()
    loaded = loaded_strip()
    rigid = rigid_triangle()
    reduced = [[2.0e8, -1.0e8], [-1.0e8, 1.0e8]]
    low, high = eigenvalues_2(reduced)
    closed = bar_stiffness(E_PA, BAR_A_M2, 1.0)
    gauss = bar_stiffness_gauss(E_PA, BAR_A_M2, 1.0, 1)
    beam_closed = beam_stiffness(E_PA, second_moment_m4(), 2.0)
    beam_gauss = beam_stiffness_gauss(E_PA, second_moment_m4(), 2.0, 2)
    quarter = 1.5
    mesh = rectangle(BAR_L_M, STRIP_HEIGHT_M, 2, 1)
    stress_d = plane_stress_matrix()
    strain_d = plane_strain_matrix()
    return {
        "bar_nodes": 3.0,
        "bar_extension_m": bar_extension_m(),
        "bar_stress_pa": BAR_N_N / BAR_A_M2,
        "bar_strain": BAR_N_N / (E_PA * BAR_A_M2),
        "bar_u1_m": end_load["displacement"][1],
        "bar_u2_m": end_load["displacement"][2],
        "bar_reaction_n": end_load["reaction"][0],
        "distributed_mid_m": distributed["displacement"][1],
        "distributed_tip_m": distributed["displacement"][2],
        "three_u1_m": three["displacement"][1],
        "three_tip_m": three["displacement"][3],
        "ke_n_per_m": closed[0][0],
        "gauss_bar_gap_n_per_m": matrix_gap(closed, gauss),
        "lambda_low_n_per_m": low,
        "lambda_high_n_per_m": high,
        "condition": high / low,
        "shape_sum": sum(bar_shape(0.3, 1.0)),
        "quadratic_shape_sum": sum(quadratic_shape(0.4, 2.0)),
        "quadratic_one_point_error": gauss_quadratic_error(1),
        "quadratic_two_point_error": gauss_quadratic_error(2),
        "truss_rafter_n": truss["rafter_left_n"],
        "truss_chord_n": truss["chord_n"],
        "truss_ay_n": truss["reaction"][1],
        "truss_by_n": truss["reaction"][3],
        "truss_apex_down_m": truss["apex_down_m"],
        "cantilever_down_m": tip["down_m"],
        "cantilever_rotation_rad": tip["rotation_rad"],
        "cantilever_reaction_n": tip["reaction_n"],
        "beam_down_m": beam["down_m"],
        "beam_left_n": beam["left_n"],
        "beam_right_n": beam["right_n"],
        "beam_moment_n_m": beam["moment_n_m"],
        "beam_gauss_gap": matrix_gap(beam_closed, beam_gauss),
        "one_element_down_m": single["down_m"],
        "one_element_moment_n_m": single["moment_n_m"],
        "one_element_left_n": single["left_n"],
        "udl_quarter_exact_down_m": exact_udl_down_m(quarter),
        "udl_quarter_1_down_m": udl_model(1, quarter),
        "udl_quarter_2_down_m": udl_model(2, quarter),
        "udl_quarter_4_down_m": udl_model(4, quarter),
        "wrong_tip_down_m": wrong["tip_down_m"],
        "wrong_left_n": wrong["left_n"],
        "wrong_load_node_n": wrong["load_node_n"],
        "plane_stress_d11_pa": stress_d[0][0],
        "plane_strain_d11_pa": strain_d[0][0],
        "patch_sigma_x_pa": patch[0][0],
        "patch_sigma_y_pa": patch[0][1],
        "loaded_sigma_x_pa": loaded[0][0],
        "loaded_sigma_y_pa": loaded[0][1],
        "rigid_stress_pa": abs(rigid[0]) + abs(rigid[1]) + abs(rigid[2]),
        "cst_tip_2_down_m": cantilever_continuum(2, 2),
        "cst_tip_4_down_m": cantilever_continuum(4, 2),
        "cst_tip_8_down_m": cantilever_continuum(8, 2),
        "mesh_nodes": float(len(mesh["nodes"])),
        "mesh_triangles": float(len(mesh["triangles"])),
        "jacobian_m": 0.5,
    }


