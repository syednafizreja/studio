# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Teaching models for Course 07. The same relations are in js/fem.js.
# A passing check is not a design code check and not a building analysis.

"""A bar and a beam, built from shape functions, then checked against Course 05.

Units inside the products are newtons, metres, and pascals. The axial bar is
the Course 05 bar: 2 m, 500 mm^2, 40 kN, 200 GPa. The beam is the Course 05
beam: 6 m, 12 kN down at 2 m, 50 mm by 200 mm. Up is +y.
"""

import math

E_PA = 200.0e9
NU = 0.30
BAR_L_M = 2.0
BAR_A_M2 = 500.0e-6
BAR_N_N = 40_000.0
BAR_ELEMENTS = 2
BEAM_L_M = 6.0
BEAM_P_N = 12_000.0
BEAM_A_M = 2.0
UDL_N_PER_M = 4_000.0
WIDTH_M = 0.05
DEPTH_M = 0.20
MEMBER_B = (6.0, 4.0, 0.0)


def second_moment_m4(width_m=WIDTH_M, depth_m=DEPTH_M):
    """Second moment of a rectangle about its centroidal axis, in m^4."""
    if width_m <= 0.0 or depth_m <= 0.0:
        raise ValueError("Width and depth must be positive.")
    return width_m * depth_m**3 / 12.0


def flexural_rigidity(modulus_pa=E_PA):
    return modulus_pa * second_moment_m4()


def bar_extension_m(force_n=BAR_N_N, length_m=BAR_L_M, area_m2=BAR_A_M2, modulus_pa=E_PA):
    """PL/(EA) for a prismatic bar fixed at one end. Tension is positive."""
    if length_m <= 0.0 or area_m2 <= 0.0 or modulus_pa <= 0.0:
        raise ValueError("Length, area, and modulus must be positive.")
    return force_n * length_m / (modulus_pa * area_m2)


def bar_stress_pa(force_n=BAR_N_N, area_m2=BAR_A_M2):
    """N/A. Uniform stress on a prismatic bar. Not a yield check."""
    if area_m2 <= 0.0:
        raise ValueError("Area must be positive.")
    return force_n / area_m2


def bar_strain(force_n=BAR_N_N, area_m2=BAR_A_M2, modulus_pa=E_PA):
    """sigma/E for the same uniaxial bar. Linear elasticity, small strain."""
    if modulus_pa <= 0.0:
        raise ValueError("Modulus must be positive.")
    return bar_stress_pa(force_n, area_m2) / modulus_pa


def zeros(n):
    return [[0.0 for _ in range(n)] for _ in range(n)]


def matvec(matrix, vector):
    return [sum(matrix[i][j] * vector[j] for j in range(len(vector))) for i in range(len(matrix))]


def max_abs(values):
    return max(abs(value) for value in values) if values else 0.0


def solve_linear(matrix, rhs):
    """Dense Gaussian elimination with partial pivoting. Zero prescribed values stay outside."""
    n = len(rhs)
    if n == 0:
        return []
    augmented = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(augmented[row][col]))
        if abs(augmented[pivot][col]) <= 1e-18:
            raise ValueError("The reduced system is singular.")
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        scale = augmented[col][col]
        for j in range(col, n + 1):
            augmented[col][j] /= scale
        for row in range(n):
            if row == col:
                continue
            factor = augmented[row][col]
            if factor == 0.0:
                continue
            for j in range(col, n + 1):
                augmented[row][j] -= factor * augmented[col][j]
    return [augmented[i][n] for i in range(n)]


def bar_shape(xi):
    """Linear shape functions on xi in [-1, 1]. They sum to 1."""
    if xi < -1.0 or xi > 1.0:
        raise ValueError("xi is outside [-1, 1].")
    return (1.0 - xi) / 2.0, (1.0 + xi) / 2.0


def gauss_legendre(points):
    """Gauss-Legendre points and weights on [-1, 1]."""
    if points == 1:
        return [(0.0, 2.0)]
    if points == 2:
        place = 1.0 / math.sqrt(3.0)
        return [(-place, 1.0), (place, 1.0)]
    if points == 3:
        place = math.sqrt(0.6)
        return [(-place, 5.0 / 9.0), (0.0, 8.0 / 9.0), (place, 5.0 / 9.0)]
    raise ValueError("This course uses one, two, or three Gauss points.")


def integrate_gauss(func, points):
    total = 0.0
    for xi, weight in gauss_legendre(points):
        total += weight * func(xi)
    return total


def bar_stiffness(modulus_pa, area_m2, length_m):
    """k = (EA/L) [[1, -1], [-1, 1]]. Constant strain. Small displacement."""
    if length_m <= 0.0 or area_m2 <= 0.0 or modulus_pa <= 0.0:
        raise ValueError("Length, area, and modulus must be positive.")
    scale = modulus_pa * area_m2 / length_m
    return [[scale, -scale], [-scale, scale]]


def bar_stiffness_gauss(modulus_pa, area_m2, length_m, points=1):
    """The same bar stiffness by Gauss quadrature on the parent element.

    B is constant, so one point integrates it exactly. dx/dxi = L/2.
    """
    if length_m <= 0.0:
        raise ValueError("Length must be positive.")
    strain_operator = [-1.0 / length_m, 1.0 / length_m]
    jacobian = length_m / 2.0
    stiffness = zeros(2)
    for _xi, weight in gauss_legendre(points):
        factor = modulus_pa * area_m2 * weight * jacobian
        for i in range(2):
            for j in range(2):
                stiffness[i][j] += strain_operator[i] * strain_operator[j] * factor
    return stiffness


def add_element(stiffness, element, dofs):
    for local_i, global_i in enumerate(dofs):
        for local_j, global_j in enumerate(dofs):
            stiffness[global_i][global_j] += element[local_i][local_j]


def assemble_bar(lengths, modulus_pa=E_PA, area_m2=BAR_A_M2):
    """A chain of colinear bar elements. Node i connects to node i+1."""
    nodes = len(lengths) + 1
    stiffness = zeros(nodes)
    for index, length in enumerate(lengths):
        add_element(stiffness, bar_stiffness(modulus_pa, area_m2, length), [index, index + 1])
    return stiffness


def reduce_and_solve(stiffness, force, fixed):
    """Prescribed displacements are zero. Returns u, support forces on the nodes, and the free residual."""
    size = len(force)
    fixed_set = set(fixed)
    free = [index for index in range(size) if index not in fixed_set]
    reduced = [[stiffness[i][j] for j in free] for i in free]
    reduced_force = [force[i] for i in free]
    solved = solve_linear(reduced, reduced_force)
    displacement = [0.0 for _ in range(size)]
    for index, value in zip(free, solved):
        displacement[index] = value
    internal = matvec(stiffness, displacement)
    support = {index: internal[index] - force[index] for index in fixed_set}
    residual = max(abs(internal[index] - force[index]) for index in free) if free else 0.0
    return displacement, support, residual


def two_bar(force_n=BAR_N_N, length_m=BAR_L_M, elements=BAR_ELEMENTS, modulus_pa=E_PA, area_m2=BAR_A_M2):
    """Equal bars in series. Node 0 is fixed. The force pulls node n in +x."""
    if elements < 1:
        raise ValueError("Use at least one element.")
    piece = length_m / elements
    stiffness = assemble_bar([piece] * elements, modulus_pa, area_m2)
    force = [0.0 for _ in range(elements + 1)]
    force[-1] = force_n
    displacement, support, residual = reduce_and_solve(stiffness, force, [0])
    strain = (displacement[-1] - displacement[0]) / length_m
    return {
        "u": displacement,
        "reaction_n": support[0],
        "residual_n": residual,
        "strain": strain,
        "stress_pa": modulus_pa * strain,
        "k_n_per_m": modulus_pa * area_m2 / piece,
    }


def eigenvalues_2(matrix):
    trace = matrix[0][0] + matrix[1][1]
    det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    root = math.sqrt(trace * trace - 4.0 * det)
    return (trace - root) / 2.0, (trace + root) / 2.0


def hermite(xi, length_m):
    """Cubic Hermitian functions. v is upward. theta is anticlockwise. xi is in [-1, 1]."""
    if length_m <= 0.0:
        raise ValueError("Length must be positive.")
    values = [
        0.25 * (2.0 - 3.0 * xi + xi**3),
        (length_m / 8.0) * (1.0 - xi - xi**2 + xi**3),
        0.25 * (2.0 + 3.0 * xi - xi**3),
        (length_m / 8.0) * (-1.0 - xi + xi**2 + xi**3),
    ]
    map_scale = 2.0 / length_m
    curvature = [
        1.5 * xi * map_scale**2,
        (length_m / 8.0) * (-2.0 + 6.0 * xi) * map_scale**2,
        -1.5 * xi * map_scale**2,
        (length_m / 8.0) * (2.0 + 6.0 * xi) * map_scale**2,
    ]
    return values, curvature


def beam_stiffness(rigidity, length_m):
    """Euler-Bernoulli 4 by 4 stiffness. No shear deformation. Prismatic. Small slope."""
    if length_m <= 0.0 or rigidity <= 0.0:
        raise ValueError("Length and flexural rigidity must be positive.")
    length2 = length_m * length_m
    length3 = length2 * length_m
    scale = rigidity / length3
    return [
        [12.0 * scale, 6.0 * length_m * scale, -12.0 * scale, 6.0 * length_m * scale],
        [6.0 * length_m * scale, 4.0 * length2 * scale, -6.0 * length_m * scale, 2.0 * length2 * scale],
        [-12.0 * scale, -6.0 * length_m * scale, 12.0 * scale, -6.0 * length_m * scale],
        [6.0 * length_m * scale, 2.0 * length2 * scale, -6.0 * length_m * scale, 4.0 * length2 * scale],
    ]


def beam_stiffness_gauss(rigidity, length_m, points=2):
    """Integrate EI (v'')^2 by Gauss quadrature. Two points are exact for this cubic element."""
    jacobian = length_m / 2.0
    stiffness = zeros(4)
    for xi, weight in gauss_legendre(points):
        _values, curvature = hermite(xi, length_m)
        factor = rigidity * weight * jacobian
        for i in range(4):
            for j in range(4):
                stiffness[i][j] += curvature[i] * curvature[j] * factor
    return stiffness


def element_lengths_through(span_m, stations):
    """Element lengths that place a node on every named station, including the ends."""
    places = [0.0, span_m, *stations]
    ordered = sorted(set(round(place, 12) for place in places))
    if ordered[0] != 0.0 or ordered[-1] != span_m:
        raise ValueError("Stations must lie on the span.")
    return [ordered[i + 1] - ordered[i] for i in range(len(ordered) - 1)], ordered


def assemble_beam(lengths, rigidity):
    dof = 2 * (len(lengths) + 1)
    stiffness = zeros(dof)
    for index, length in enumerate(lengths):
        dofs = [2 * index, 2 * index + 1, 2 * index + 2, 2 * index + 3]
        add_element(stiffness, beam_stiffness(rigidity, length), dofs)
    return stiffness


def point_load_vector(lengths, stations, place_m, force_up_n):
    """Consistent nodal load. A downward engineer load is a negative upward force."""
    dof = 2 * (len(lengths) + 1)
    force = [0.0 for _ in range(dof)]
    cursor = 0.0
    for index, length in enumerate(lengths):
        if cursor - 1e-12 <= place_m <= cursor + length + 1e-12:
            xi = 2.0 * (place_m - cursor) / length - 1.0
            xi = min(1.0, max(-1.0, xi))
            values, _curvature = hermite(xi, length)
            dofs = [2 * index, 2 * index + 1, 2 * index + 2, 2 * index + 3]
            for local, global_index in enumerate(dofs):
                force[global_index] += force_up_n * values[local]
            return force
        cursor += length
    raise ValueError("The load is outside the beam.")


def sagging_moment(lengths, displacement, rigidity, place_m):
    """M = EI d^2 v/dx^2 with v upward, matching Course 05. Sagging is positive."""
    cursor = 0.0
    for index, length in enumerate(lengths):
        if place_m <= cursor + length + 1e-12:
            xi = 2.0 * (place_m - cursor) / length - 1.0
            xi = min(1.0, max(-1.0, xi))
            if place_m >= cursor + length - 1e-9 and index < len(lengths) - 1:
                xi = 1.0
            _values, curvature = hermite(xi, length)
            dofs = [2 * index, 2 * index + 1, 2 * index + 2, 2 * index + 3]
            second = sum(curvature[local] * displacement[global_index] for local, global_index in enumerate(dofs))
            return rigidity * second
        cursor += length
    raise ValueError("The station is outside the beam.")


def displacement_up(lengths, displacement, place_m):
    cursor = 0.0
    for index, length in enumerate(lengths):
        if place_m <= cursor + length + 1e-12:
            xi = 2.0 * (place_m - cursor) / length - 1.0
            xi = min(1.0, max(-1.0, xi))
            values, _curvature = hermite(xi, length)
            dofs = [2 * index, 2 * index + 1, 2 * index + 2, 2 * index + 3]
            return sum(values[local] * displacement[global_index] for local, global_index in enumerate(dofs))
        cursor += length
    raise ValueError("The station is outside the beam.")


def solve_beam(lengths, force, fixed_nodes_v, rigidity=None):
    """Fix vertical displacement at the named node indices. Rotations stay free unless listed separately."""
    if rigidity is None:
        rigidity = flexural_rigidity()
    stiffness = assemble_beam(lengths, rigidity)
    fixed = [2 * node for node in fixed_nodes_v]
    displacement, support, residual = reduce_and_solve(stiffness, force, fixed)
    reactions = {node: support[2 * node] for node in fixed_nodes_v}
    return displacement, reactions, residual


def classroom_beam(modulus_pa=E_PA):
    """Two elements, with a node under the 12 kN load. Euler-Bernoulli is exact for this case."""
    rigidity = flexural_rigidity(modulus_pa)
    lengths, stations = element_lengths_through(BEAM_L_M, [BEAM_A_M])
    force = point_load_vector(lengths, stations, BEAM_A_M, -BEAM_P_N)
    displacement, reactions, residual = solve_beam(lengths, force, [0, len(stations) - 1], rigidity)
    moment = sagging_moment(lengths, displacement, rigidity, BEAM_A_M)
    down = -displacement_up(lengths, displacement, BEAM_A_M)
    return {
        "lengths": lengths,
        "left_n": reactions[0],
        "right_n": reactions[len(stations) - 1],
        "moment_n_m": moment,
        "down_m": down,
        "residual_n": residual,
        "stress_pa": moment * (DEPTH_M / 2.0) / second_moment_m4(),
    }


def one_element_beam():
    """One cubic element on the full span. A point load at 2 m is not a nodal load of that mesh."""
    rigidity = flexural_rigidity()
    lengths = [BEAM_L_M]
    force = point_load_vector(lengths, [0.0, BEAM_L_M], BEAM_A_M, -BEAM_P_N)
    displacement, reactions, residual = solve_beam(lengths, force, [0, 1], rigidity)
    return {
        "down_m": -displacement_up(lengths, displacement, BEAM_A_M),
        "left_n": reactions[0],
        "right_n": reactions[1],
        "moment_n_m": sagging_moment(lengths, displacement, rigidity, BEAM_A_M),
        "residual_n": residual,
    }


def exact_point_down_m(place_m=BEAM_A_M, span_m=BEAM_L_M, load_n=BEAM_P_N, modulus_pa=E_PA):
    """Downward displacement under the point load: P a^2 b^2 / (3 E I L)."""
    rigidity = flexural_rigidity(modulus_pa)
    other = span_m - place_m
    return load_n * place_m**2 * other**2 / (3.0 * rigidity * span_m)


def exact_udl_down_m(place_m, span_m=BEAM_L_M, load_n_per_m=UDL_N_PER_M, modulus_pa=E_PA):
    """Downward displacement under a uniform load. v = w x (L^3 - 2 L x^2 + x^3) / (24 E I).

    The origin is the left pin. Sagging is downward in this return value.
    """
    if place_m < 0.0 or place_m > span_m:
        raise ValueError("x is outside the span.")
    rigidity = flexural_rigidity(modulus_pa)
    return load_n_per_m * place_m * (span_m**3 - 2.0 * span_m * place_m**2 + place_m**3) / (24.0 * rigidity)


def exact_udl_mid_down_m(span_m=BEAM_L_M, load_n_per_m=UDL_N_PER_M, modulus_pa=E_PA):
    """Midspan downward displacement. It is 5 w L^4 / (384 E I), the same formula at x = L/2."""
    return exact_udl_down_m(span_m / 2.0, span_m, load_n_per_m, modulus_pa)


def udl_force(lengths, load_n_per_m=UDL_N_PER_M):
    """Consistent nodal load for a uniform downward load. v is upward, so q is negative."""
    force = [0.0 for _ in range(2 * (len(lengths) + 1))]
    for index, length in enumerate(lengths):
        upward = -load_n_per_m
        local = [
            upward * length / 2.0,
            upward * length**2 / 12.0,
            upward * length / 2.0,
            -upward * length**2 / 12.0,
        ]
        for offset, value in enumerate(local):
            force[2 * index + offset] += value
    return force


def udl_model(elements, place_m=None, load_n_per_m=UDL_N_PER_M):
    if elements < 1:
        raise ValueError("Use at least one element.")
    length = BEAM_L_M / elements
    lengths = [length] * elements
    rigidity = flexural_rigidity()
    force = udl_force(lengths, load_n_per_m)
    displacement, reactions, residual = solve_beam(lengths, force, [0, elements], rigidity)
    station = BEAM_L_M / 2.0 if place_m is None else place_m
    return {
        "down_m": -displacement_up(lengths, displacement, station),
        "left_n": reactions[0],
        "right_n": reactions[elements],
        "residual_n": residual,
    }


def wrong_support():
    """The right-hand pin is moved to the loaded node. The load then sits on a support.

    Refinement that keeps a node at 2 m still solves this other structure.
    """
    lengths, stations = element_lengths_through(BEAM_L_M, [BEAM_A_M])
    loaded = stations.index(BEAM_A_M)
    force = point_load_vector(lengths, stations, BEAM_A_M, -BEAM_P_N)
    displacement, reactions, residual = solve_beam(lengths, force, [0, loaded])
    return {
        "down_m": -displacement_up(lengths, displacement, BEAM_L_M),
        "left_n": reactions[0],
        "load_node_n": reactions[loaded],
        "residual_n": residual,
    }


def truss_stiffness(modulus_pa, area_m2, start, end):
    """4 by 4 bar stiffness in the global plane. The bar has no bending stiffness."""
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length = math.hypot(dx, dy)
    if length <= 0.0 or area_m2 <= 0.0 or modulus_pa <= 0.0:
        raise ValueError("The bar needs a positive length, area, and modulus.")
    cosine = dx / length
    sine = dy / length
    scale = modulus_pa * area_m2 / length
    c2 = cosine * cosine
    s2 = sine * sine
    cs = cosine * sine
    rows = [
        [c2, cs, -c2, -cs],
        [cs, s2, -cs, -s2],
        [-c2, -cs, c2, cs],
        [-cs, -s2, cs, s2],
    ]
    return [[scale * value for value in row] for row in rows], cosine, sine, length


def member_direction():
    length = math.sqrt(MEMBER_B[0] ** 2 + MEMBER_B[1] ** 2 + MEMBER_B[2] ** 2)
    return length, MEMBER_B[0] / length, MEMBER_B[1] / length


def rigid_truss_residual():
    """A translated inclined bar stores no strain. This is not a loaded truss solution."""
    matrix, _cosine, _sine, _length = truss_stiffness(E_PA, BAR_A_M2, (0.0, 0.0), (MEMBER_B[0], MEMBER_B[1]))
    worst = 0.0
    for motion in ([1.0, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 1.0]):
        worst = max(worst, max_abs(matvec(matrix, motion)))
    return worst


def shear_modulus_pa(modulus_pa=E_PA, nu=NU):
    """G = E / (2(1+nu)). Isotropic linear elasticity. Not a measured shear modulus."""
    if nu <= -1.0 or nu >= 0.5:
        raise ValueError("Poisson's ratio must lie between -1 and 1/2 for this formula.")
    return modulus_pa / (2.0 * (1.0 + nu))


def plane_stress_d11(modulus_pa=E_PA, nu=NU):
    """First diagonal entry of the plane-stress elasticity matrix. This course does not code a 2D element."""
    return modulus_pa / (1.0 - nu * nu)


def patch_residual():
    """A rigid shift of the two-bar mesh produces no force. A linear field is the loaded solution."""
    result = two_bar()
    stiffness = assemble_bar([BAR_L_M / BAR_ELEMENTS] * BAR_ELEMENTS)
    rigid = max_abs(matvec(stiffness, [0.002, 0.002, 0.002]))
    return rigid, result["residual_n"]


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
    """Flat numbers shared with the JavaScript twin. A key here is a teaching result, not a building."""
    bar = two_bar()
    doubled = two_bar(modulus_pa=2.0 * E_PA)
    beam = classroom_beam()
    single = one_element_beam()
    exact_point = exact_point_down_m()
    exact_udl = exact_udl_mid_down_m()
    quarter = BEAM_L_M / 4.0
    udl1 = udl_model(1)
    udl2 = udl_model(2)
    udl4 = udl_model(4)
    quarter_exact = exact_udl_down_m(quarter)
    quarter1 = udl_model(1, quarter)
    quarter2 = udl_model(2, quarter)
    quarter4 = udl_model(4, quarter)
    wrong = wrong_support()
    reduced = [
        [2.0 * bar["k_n_per_m"], -bar["k_n_per_m"]],
        [-bar["k_n_per_m"], bar["k_n_per_m"]],
    ]
    low, high = eigenvalues_2(reduced)
    length, cosine, sine = member_direction()
    gauss_bar = bar_stiffness_gauss(E_PA, BAR_A_M2, BAR_L_M / BAR_ELEMENTS, 1)
    closed_bar = bar_stiffness(E_PA, BAR_A_M2, BAR_L_M / BAR_ELEMENTS)
    gauss_gap = max(abs(gauss_bar[i][j] - closed_bar[i][j]) for i in range(2) for j in range(2))
    beam_gap = _matrix_gap(
        beam_stiffness(flexural_rigidity(), 2.0),
        beam_stiffness_gauss(flexural_rigidity(), 2.0, 2),
    )
    rigid, loaded_residual = patch_residual()
    quadratic_one = abs(integrate_gauss(lambda xi: xi * xi, 1) - (2.0 / 3.0))
    quadratic_two = abs(integrate_gauss(lambda xi: xi * xi, 2) - (2.0 / 3.0))
    return {
        "bar_nodes": float(BAR_ELEMENTS + 1),
        "beam_free_dofs": 4.0,
        "bar_extension_m": bar_extension_m(),
        "bar_stress_pa": bar_stress_pa(),
        "bar_strain": bar_strain(),
        "bar_u1_m": bar["u"][1],
        "bar_u2_m": bar["u"][2],
        "bar_reaction_n": bar["reaction_n"],
        "bar_k_n_per_m": bar["k_n_per_m"],
        "bar_residual_n": bar["residual_n"],
        "doubled_e_extension_m": doubled["u"][2],
        "lambda_low_n_per_m": low,
        "lambda_high_n_per_m": high,
        "condition": high / low,
        "gauss_bar_gap_n_per_m": gauss_gap,
        "quadratic_one_point_error": quadratic_one,
        "quadratic_two_point_error": quadratic_two,
        "jacobian_m": (BAR_L_M / BAR_ELEMENTS) / 2.0,
        "beam_left_n": beam["left_n"],
        "beam_right_n": beam["right_n"],
        "beam_moment_n_m": beam["moment_n_m"],
        "beam_down_m": beam["down_m"],
        "beam_stress_pa": beam["stress_pa"],
        "beam_residual_n": beam["residual_n"],
        "beam_gauss_gap": beam_gap,
        "one_element_down_m": single["down_m"],
        "one_element_moment_n_m": single["moment_n_m"],
        "one_element_left_n": single["left_n"],
        "exact_point_down_m": exact_point,
        "udl_exact_down_m": exact_udl,
        "udl_1_down_m": udl1["down_m"],
        "udl_2_down_m": udl2["down_m"],
        "udl_4_down_m": udl4["down_m"],
        "udl_left_n": udl2["left_n"],
        "udl_quarter_exact_down_m": quarter_exact,
        "udl_quarter_1_down_m": quarter1["down_m"],
        "udl_quarter_2_down_m": quarter2["down_m"],
        "udl_quarter_4_down_m": quarter4["down_m"],
        "wrong_tip_down_m": wrong["down_m"] + 0.0,
        "wrong_left_n": wrong["left_n"],
        "wrong_load_node_n": wrong["load_node_n"],
        "member_length_m": length,
        "member_cosine": cosine,
        "member_sine": sine,
        "truss_rigid_n": rigid_truss_residual(),
        "patch_rigid_n": rigid,
        "patch_loaded_n": loaded_residual,
        "shear_modulus_pa": shear_modulus_pa(),
        "plane_stress_d11_pa": plane_stress_d11(),
        "shape_sum": sum(bar_shape(0.0)),
    }


def _matrix_gap(left, right):
    return max(abs(left[i][j] - right[i][j]) for i in range(len(left)) for j in range(len(left[i])))
