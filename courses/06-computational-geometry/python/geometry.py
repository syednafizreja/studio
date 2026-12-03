# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Teaching geometry for Course 06. The same relations are in js/geometry.js.
# A passing check is not a mesh-convergence proof and not a structural analysis.

"""Coordinates, curves, surfaces, and a surface mesh for the lessons.

Lengths are metres. The Academy axis convention is used: x to the right,
y upward, z toward the viewer. A plotted surface is not a form-found shell.
"""

import math

NODE_A = (0.0, 0.0, 0.0)
NODE_B = (6.0, 4.0, 0.0)
FLOOR_POINT = (2.0, 4.5, 3.0)
FLOOR_NORMAL = (0.0, 1.0, 0.0)
LINE_ORIGIN = (0.0, 5.0, 0.0)
LINE_DIRECTION = (1.0, -1.0, 0.0)
CIRCLE_RADIUS_M = 5.0
ARCH_SPAN_M = 8.0
ARCH_RISE_M = 2.0
BEZIER = ((0.0, 0.0), (2.0, 4.0), (4.0, 0.0))
CYLINDER_RADIUS_M = 3.0
SPHERE_RADIUS_M = 2.0
SHELL_RISE_M = 1.2
SHELL_HALF_X_M = 4.0
SHELL_HALF_Z_M = 3.0
GRID_LX_M = 6.0
GRID_LZ_M = 4.0
GRID_RISE_M = 1.5
COARSE_NU = 4
COARSE_NV = 3
FINE_NU = 8
FINE_NV = 6


def _xyz(point):
    if len(point) == 2:
        return (float(point[0]), float(point[1]), 0.0)
    if len(point) != 3:
        raise ValueError("A point needs two or three coordinates.")
    values = tuple(float(part) for part in point)
    if not all(math.isfinite(part) for part in values):
        raise ValueError("A coordinate must be finite.")
    return values


def add(left, right):
    a, b = _xyz(left), _xyz(right)
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(left, right):
    a, b = _xyz(left), _xyz(right)
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def scale(factor, vector):
    if not math.isfinite(factor):
        raise ValueError("A scale factor must be finite.")
    item = _xyz(vector)
    return (factor * item[0], factor * item[1], factor * item[2])


def dot(left, right):
    a, b = _xyz(left), _xyz(right)
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(left, right):
    a, b = _xyz(left), _xyz(right)
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def norm(vector):
    return math.sqrt(dot(vector, vector))


def unit(vector):
    length = norm(vector)
    if length == 0.0:
        raise ValueError("A zero vector has no direction.")
    return scale(1.0 / length, vector)


def distance(start, end):
    return norm(sub(end, start))


def require_positive(name, value):
    if not math.isfinite(value) or value <= 0.0:
        raise ValueError(f"{name} must be a positive finite number.")
    return float(value)


def rotate_xy(point, degrees):
    item = _xyz(point)
    radians = math.radians(degrees)
    cosine, sine = math.cos(radians), math.sin(radians)
    return (
        cosine * item[0] - sine * item[1],
        sine * item[0] + cosine * item[1],
        item[2],
    )


def reflect_x_axis(point):
    item = _xyz(point)
    return (item[0], -item[1], item[2])


def member_frame(start=NODE_A, end=NODE_B):
    """Right-handed frame. Local x follows the member. Local z is global +z."""
    local_x = unit(sub(end, start))
    local_z = (0.0, 0.0, 1.0)
    if abs(dot(local_x, local_z)) > 1.0e-9:
        raise ValueError("This frame assumes the member lies in a plane of constant z.")
    local_y = cross(local_z, local_x)
    return local_x, local_y, local_z


def point_plane_distance(point, plane_point, normal):
    return abs(dot(sub(point, plane_point), unit(normal)))


def line_plane_intersection(origin, direction, plane_point, normal):
    denom = dot(direction, normal)
    if abs(denom) < 1.0e-12:
        raise ValueError("The line is parallel to the plane, or the direction is zero.")
    parameter = dot(sub(plane_point, origin), normal) / denom
    return parameter, add(origin, scale(parameter, direction))


def circle_point(radius, radians):
    require_positive("Radius", radius)
    return (radius * math.cos(radians), radius * math.sin(radians), 0.0)


def circle_curvature(radius):
    return 1.0 / require_positive("Radius", radius)


def planar_curvature(x_prime, y_prime, x_second, y_second):
    speed_squared = x_prime * x_prime + y_prime * y_prime
    if speed_squared == 0.0:
        raise ValueError("A stationary parameter has no tangent.")
    return (x_prime * y_second - y_prime * x_second) / (speed_squared ** 1.5)


def circular_arch_radius(span, rise):
    require_positive("Span", span)
    require_positive("Rise", rise)
    half = span / 2.0
    return (half * half + rise * rise) / (2.0 * rise)


def parabola_height(x_position, span, rise):
    require_positive("Span", span)
    require_positive("Rise", rise)
    return 4.0 * rise * x_position * (span - x_position) / (span * span)


def parabola_crown_curvature(span, rise):
    """Absolute curvature at the crown, where the slope is zero.

    For y = 4 h x (L - x) / L^2, y'' = -8 h / L^2. With y upward, the
    signed curvature at the crown is y''. The value returned here is the
    positive magnitude 8 h / L^2, in 1/m.
    """
    require_positive("Span", span)
    require_positive("Rise", rise)
    return 8.0 * rise / (span * span)


def bezier_quadratic(controls, parameter):
    if len(controls) != 3:
        raise ValueError("A quadratic Bezier curve needs three control points.")
    if not 0.0 <= parameter <= 1.0:
        raise ValueError("The Bezier parameter is kept on 0 to 1.")
    first, second, third = (_xyz(point) for point in controls)
    remain = 1.0 - parameter
    weight_0 = remain * remain
    weight_1 = 2.0 * remain * parameter
    weight_2 = parameter * parameter
    return tuple(
        weight_0 * first[index] + weight_1 * second[index] + weight_2 * third[index]
        for index in range(3)
    )


def bspline_quadratic_segment(controls, parameter):
    """One uniform quadratic B-spline segment.

    S(t) = 1/2 [(1-t)^2 P0 + (1 + 2t - 2t^2) P1 + t^2 P2], for t on 0 to 1.
    The curve does not pass through P1.
    """
    if len(controls) != 3:
        raise ValueError("This segment needs three control points.")
    if not 0.0 <= parameter <= 1.0:
        raise ValueError("The segment parameter is kept on 0 to 1.")
    first, second, third = (_xyz(point) for point in controls)
    remain = 1.0 - parameter
    weight_0 = 0.5 * remain * remain
    weight_1 = 0.5 * (1.0 + 2.0 * parameter - 2.0 * parameter * parameter)
    weight_2 = 0.5 * parameter * parameter
    return tuple(
        weight_0 * first[index] + weight_1 * second[index] + weight_2 * third[index]
        for index in range(3)
    )


def cylinder_fundamentals(radius):
    """Vertical cylinder, outward normal, first and second fundamental forms.

    r(theta, y) = (R cos theta, y, R sin theta).
    E = R^2, F = 0, G = 1, e = -R, f = 0, g = 0.
    Gaussian curvature K = 0. Mean curvature H = (k1 + k2) / 2 = -1 / (2R).
    """
    radius = require_positive("Radius", radius)
    first_e = radius * radius
    second_e = -radius
    gaussian = 0.0
    mean = second_e / (2.0 * first_e)
    return {
        "E": first_e,
        "F": 0.0,
        "G": 1.0,
        "e": second_e,
        "f": 0.0,
        "g": 0.0,
        "K": gaussian,
        "H": mean,
    }


def sphere_curvature(radius):
    """Outward normal. Both principal curvatures are -1/R.

    H = (k1 + k2) / 2 = -1/R. K = k1 k2 = 1/R^2.
    """
    radius = require_positive("Radius", radius)
    principal = -1.0 / radius
    return {
        "k": principal,
        "K": principal * principal,
        "H": principal,
    }


def hypar_crown():
    """y = (x^2 - z^2) / 4 at the origin, upward normal.

    The slope is zero, so the principal curvatures are the second derivatives
    1/2 and -1/2. K is negative. H is zero.
    """
    k1, k2 = 0.5, -0.5
    return {"k1": k1, "k2": k2, "K": k1 * k2, "H": 0.5 * (k1 + k2)}


def shell_height(x_position, z_position, rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M, half_z=SHELL_HALF_Z_M):
    """Educational product of two parabolas. Not a form-found shell.

    y = h (1 - (x/a)^2) (1 - (z/b)^2), with a and b the plan half-spans.
    """
    require_positive("Rise", rise)
    require_positive("Half-span x", half_x)
    require_positive("Half-span z", half_z)
    return rise * (1.0 - (x_position / half_x) ** 2) * (1.0 - (z_position / half_z) ** 2)


def shell_crown_curvature(rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M, half_z=SHELL_HALF_Z_M):
    """Graph curvatures at the crown, where both slopes are zero.

    Upward normal. k1 = y_xx = -2h/a^2. k2 = y_zz = -2h/b^2.
    H = (k1 + k2) / 2. These are exact for this graph at that point.
    They are not curvatures estimated from a mesh.
    """
    k1 = -2.0 * rise / (half_x * half_x)
    k2 = -2.0 * rise / (half_z * half_z)
    return {"k1": k1, "k2": k2, "K": k1 * k2, "H": 0.5 * (k1 + k2)}


def shell_point(x_position, z_position, rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M, half_z=SHELL_HALF_Z_M):
    return (x_position, shell_height(x_position, z_position, rise, half_x, half_z), z_position)


def shell_normal(x_position, z_position, rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M, half_z=SHELL_HALF_Z_M):
    """Upward unit normal of the graph y = f(x, z).

    r_x = (1, f_x, 0), r_z = (0, f_z, 1), and r_x cross r_z points downward.
    The returned normal is the opposite direction, made unit.
    """
    factor_x = -2.0 * rise * x_position / (half_x * half_x) * (1.0 - (z_position / half_z) ** 2)
    factor_z = -2.0 * rise * z_position / (half_z * half_z) * (1.0 - (x_position / half_x) ** 2)
    downward = (factor_x, -1.0, factor_z)
    return scale(-1.0, unit(downward))


def chord_error(dx, rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M):
    """Height of the surface above the straight chord, on z = 0.

    Endpoints are x = 0 and x = dx. The sample points lie on the surface.
    The error is the gap at the midpoint of the chord. It is a geometric
    approximation error, not a finite-element error.
    """
    if dx == 0.0:
        raise ValueError("A chord needs a nonzero length.")
    crown = shell_height(0.0, 0.0, rise, half_x, SHELL_HALF_Z_M)
    end = shell_height(dx, 0.0, rise, half_x, SHELL_HALF_Z_M)
    true_mid = shell_height(0.5 * dx, 0.0, rise, half_x, SHELL_HALF_Z_M)
    return true_mid - 0.5 * (crown + end)


def surface_mesh(divisions_x, divisions_z, rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M, half_z=SHELL_HALF_Z_M):
    """Structured triangles on the educational shell. Nodes lie on the surface."""
    if divisions_x < 1 or divisions_z < 1:
        raise ValueError("A mesh needs at least one division in each plan direction.")
    nodes = []
    for row in range(divisions_z + 1):
        z_position = -half_z + (2.0 * half_z) * row / divisions_z
        for column in range(divisions_x + 1):
            x_position = -half_x + (2.0 * half_x) * column / divisions_x
            nodes.append(shell_point(x_position, z_position, rise, half_x, half_z))
    triangles = []
    width = divisions_x + 1

    def index(column, row):
        return row * width + column

    for row in range(divisions_z):
        for column in range(divisions_x):
            south_west = index(column, row)
            south_east = index(column + 1, row)
            north_west = index(column, row + 1)
            north_east = index(column + 1, row + 1)
            triangles.append((south_west, south_east, north_east))
            triangles.append((south_west, north_east, north_west))
    return nodes, triangles


def unique_edges(triangles):
    found = set()
    for first, second, third in triangles:
        for edge in ((first, second), (second, third), (third, first)):
            found.add(tuple(sorted(edge)))
    return found


def mesh_counts(nodes, triangles):
    vertices = len(nodes)
    edges = len(unique_edges(triangles))
    faces = len(triangles)
    return {
        "vertices": vertices,
        "edges": edges,
        "faces": faces,
        "euler": vertices - edges + faces,
    }


def triangle_metrics(first, second, third):
    """Planar triangle. Jacobian is det([second-first, third-first]).

    Equiangular skewness uses the equilateral angle of 60 degrees:
    max over corners of max((theta-60)/(180-60), (60-theta)/60).
    Edge aspect ratio is the longest edge divided by the shortest edge.
    """
    points = (_xyz(first), _xyz(second), _xyz(third))

    def edge_length(start, end):
        return math.hypot(end[0] - start[0], end[1] - start[1])

    lengths = (
        edge_length(points[0], points[1]),
        edge_length(points[1], points[2]),
        edge_length(points[2], points[0]),
    )
    if min(lengths) == 0.0:
        aspect = math.inf
    else:
        aspect = max(lengths) / min(lengths)

    def corner(opposite, side_a, side_b):
        cosine = (side_a * side_a + side_b * side_b - opposite * opposite) / (2.0 * side_a * side_b)
        cosine = max(-1.0, min(1.0, cosine))
        return math.degrees(math.acos(cosine))

    angles = (
        corner(lengths[1], lengths[0], lengths[2]),
        corner(lengths[2], lengths[0], lengths[1]),
        corner(lengths[0], lengths[2], lengths[1]),
    )
    ideal = 60.0
    skew = 0.0
    for angle in angles:
        skew = max(skew, (angle - ideal) / (180.0 - ideal), (ideal - angle) / ideal)
    jacobian = (points[1][0] - points[0][0]) * (points[2][1] - points[0][1]) - (
        points[1][1] - points[0][1]
    ) * (points[2][0] - points[0][0])
    return {
        "aspect": aspect,
        "min_deg": min(angles),
        "max_deg": max(angles),
        "skew": skew,
        "jacobian": jacobian,
    }


def _bernstein2(index, parameter):
    if index == 0:
        return (1.0 - parameter) ** 2
    if index == 1:
        return 2.0 * parameter * (1.0 - parameter)
    if index == 2:
        return parameter ** 2
    raise ValueError("This patch uses Bernstein index 0, 1, or 2.")


def shell_bezier_controls(rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M, half_z=SHELL_HALF_Z_M):
    """Nine control points of the exact degree-2 Bezier patch.

    u = 0 at x = -half_x and u = 1 at x = half_x.
    v = 0 at z = -half_z and v = 1 at z = half_z.
    Only the centre control has height, and that height is 4 * rise.
    The crown of the surface is rise. The centre control is not the crown.
    """
    xs = (-half_x, 0.0, half_x)
    zs = (-half_z, 0.0, half_z)
    controls = []
    for i, x_position in enumerate(xs):
        row = []
        for j, z_position in enumerate(zs):
            height = 4.0 * rise if i == 1 and j == 1 else 0.0
            row.append((x_position, height, z_position))
        controls.append(tuple(row))
    return tuple(controls)


def shell_bezier_point(u_parameter, v_parameter, rise=SHELL_RISE_M, half_x=SHELL_HALF_X_M, half_z=SHELL_HALF_Z_M):
    """Point on the Bezier patch. u and v are the unit parameters, not metres."""
    weights_u = [_bernstein2(i, u_parameter) for i in range(3)]
    weights_v = [_bernstein2(j, v_parameter) for j in range(3)]
    controls = shell_bezier_controls(rise, half_x, half_z)
    point = [0.0, 0.0, 0.0]
    for i in range(3):
        for j in range(3):
            weight = weights_u[i] * weights_v[j]
            control = controls[i][j]
            point[0] += weight * control[0]
            point[1] += weight * control[1]
            point[2] += weight * control[2]
    return tuple(point)


def face_metrics(first, second, third):
    """One triangle in space.

    Edge lengths are three-dimensional. Aspect ratio, corner angles, and
    equiangular skewness use those lengths and the same formulae as
    triangle_metrics. plan_jacobian is the determinant in the x-z plan,
    (x2 - x1) * (z3 - z1) - (z2 - z1) * (x3 - x1). It is twice the signed
    projected area. It is not the area of the sloping face. area_m2 is half
    the length of the cross product of two edges.
    """
    points = (_xyz(first), _xyz(second), _xyz(third))
    lengths = (
        distance(points[0], points[1]),
        distance(points[1], points[2]),
        distance(points[2], points[0]),
    )
    if min(lengths) == 0.0:
        raise ValueError("A face with a zero edge has no angle.")
    aspect = max(lengths) / min(lengths)

    def corner(opposite, side_a, side_b):
        cosine = (side_a * side_a + side_b * side_b - opposite * opposite) / (2.0 * side_a * side_b)
        cosine = max(-1.0, min(1.0, cosine))
        return math.degrees(math.acos(cosine))

    angles = (
        corner(lengths[1], lengths[0], lengths[2]),
        corner(lengths[2], lengths[0], lengths[1]),
        corner(lengths[0], lengths[2], lengths[1]),
    )
    ideal = 60.0
    skew = 0.0
    for angle in angles:
        skew = max(skew, (angle - ideal) / (180.0 - ideal), (ideal - angle) / ideal)
    edge_u = sub(points[1], points[0])
    edge_v = sub(points[2], points[0])
    plan_jacobian = edge_u[0] * edge_v[2] - edge_u[2] * edge_v[0]
    return {
        "aspect": aspect,
        "min_deg": min(angles),
        "max_deg": max(angles),
        "skew": skew,
        "plan_jacobian": plan_jacobian,
        "area_m2": 0.5 * norm(cross(edge_u, edge_v)),
    }


def mesh_quality_summary(nodes, triangles):
    """Worst values of face_metrics over a triangle list. Not a convergence test."""
    if not triangles:
        raise ValueError("A quality summary needs at least one triangle.")
    rows = [face_metrics(nodes[first], nodes[second], nodes[third]) for first, second, third in triangles]
    return {
        "triangles": len(rows),
        "min_plan_jacobian": min(row["plan_jacobian"] for row in rows),
        "max_aspect": max(row["aspect"] for row in rows),
        "min_angle_deg": min(row["min_deg"] for row in rows),
        "max_angle_deg": max(row["max_deg"] for row in rows),
        "max_skew": max(row["skew"] for row in rows),
        "min_area_m2": min(row["area_m2"] for row in rows),
        "inverted": sum(row["plan_jacobian"] < 0.0 for row in rows),
        "degenerate": sum(row["plan_jacobian"] == 0.0 for row in rows),
    }


def shell_report(rise, half_x, half_z, coarse_x, coarse_z, fine_x, fine_z):
    """Numbers a later analysis course can read. No material, load, or support."""
    crown = shell_crown_curvature(rise, half_x, half_z)
    normal = shell_normal(0.0, 0.0, rise, half_x, half_z)
    centre = shell_bezier_controls(rise, half_x, half_z)[1][1]

    def one(divisions_x, divisions_z):
        nodes, triangles = surface_mesh(divisions_x, divisions_z, rise, half_x, half_z)
        return {
            "divisions": [int(divisions_x), int(divisions_z)],
            "counts": mesh_counts(nodes, triangles),
            "quality": mesh_quality_summary(nodes, triangles),
            "chord_gap_m": chord_error(2.0 * half_x / divisions_x, rise, half_x),
        }

    return {
        "equation": "y = h (1 - (x/a)^2) (1 - (z/b)^2)",
        "rise_m": rise,
        "half_x_m": half_x,
        "half_z_m": half_z,
        "crown_m": shell_height(0.0, 0.0, rise, half_x, half_z),
        "normal": [normal[0], normal[1], normal[2]],
        "k1_per_m": crown["k1"],
        "k2_per_m": crown["k2"],
        "K_per_m2": crown["K"],
        "H_per_m": crown["H"],
        "bezier_centre_m": [centre[0], centre[1], centre[2]],
        "coarse": one(coarse_x, coarse_z),
        "fine": one(fine_x, fine_z),
        "physical_group": "shell",
        "element_type": 2,
        "element_type_meaning": "three-node triangle",
    }


def duplicate_pairs(nodes, tolerance=1.0e-9):
    count = 0
    for index, start in enumerate(nodes):
        for end in nodes[index + 1 :]:
            if distance(start, end) <= tolerance:
                count += 1
    return count


def grid_height(x_position, z_position, span_x=GRID_LX_M, span_z=GRID_LZ_M, rise=GRID_RISE_M):
    require_positive("Span x", span_x)
    require_positive("Span z", span_z)
    require_positive("Rise", rise)
    return rise * math.sin(math.pi * x_position / span_x) * math.sin(math.pi * z_position / span_z)


def parabola_interpolation_gap():
    """Linear interpolation against the parabola, using SciPy's linear interp1d.

    Samples at 0, 2, 6 and 8 m. The crown at 4 m is not a sample.
    """
    import numpy as np
    from scipy.interpolate import interp1d

    positions = np.array([0.0, 2.0, 6.0, 8.0])
    heights = np.array([parabola_height(float(item), ARCH_SPAN_M, ARCH_RISE_M) for item in positions])
    interpolated = interp1d(positions, heights, kind="linear")
    sampled = float(interpolated(4.0))
    true = parabola_height(4.0, ARCH_SPAN_M, ARCH_RISE_M)
    return {"sampled_m": sampled, "true_m": true, "gap_m": true - sampled}


def write_msh(nodes, triangles, physical_name="shell"):
    """A small ASCII Gmsh MSH 4.1 file: one surface, one physical group.

    This writer is the course's own file. It is not a claim that Gmsh
    generated the mesh. Node and element tags start at 1.
    Element type 2 is a three-node triangle.
    """
    if any(character in physical_name for character in "\"\n"):
        raise ValueError("The physical name must be a single plain word or phrase.")
    count_nodes = len(nodes)
    count_elements = len(triangles)
    lines = [
        "$MeshFormat",
        "4.1 0 8",
        "$EndMeshFormat",
        "$PhysicalNames",
        "1",
        f'2 1 "{physical_name}"',
        "$EndPhysicalNames",
        "$Nodes",
        f"1 {count_nodes} 1 {count_nodes}",
        f"2 1 0 {count_nodes}",
    ]
    lines.extend(str(tag) for tag in range(1, count_nodes + 1))
    for node in nodes:
        item = _xyz(node)
        lines.append(f"{item[0]:.10g} {item[1]:.10g} {item[2]:.10g}")
    lines.extend(
        [
            "$EndNodes",
            "$Elements",
            f"1 {count_elements} 1 {count_elements}",
            f"2 1 2 {count_elements}",
        ]
    )
    for tag, triangle in enumerate(triangles, start=1):
        lines.append(f"{tag} {triangle[0] + 1} {triangle[1] + 1} {triangle[2] + 1}")
    lines.append("$EndElements")
    return "\n".join(lines) + "\n"


def read_msh_counts(text):
    """Read the node count, triangle count, and physical name from our writer."""
    if "$MeshFormat" not in text or "4.1 0 8" not in text:
        raise ValueError("This reader expects the course MSH 4.1 header.")
    physical = None
    for line in text.splitlines():
        if line.startswith('2 1 "'):
            physical = line.split('"', 2)[1]
    node_header = text.split("$Nodes", 1)[1].split("$EndNodes", 1)[0].strip().splitlines()
    element_header = text.split("$Elements", 1)[1].split("$EndElements", 1)[0].strip().splitlines()
    node_count = int(node_header[0].split()[1])
    element_count = int(element_header[0].split()[1])
    return {"nodes": node_count, "triangles": element_count, "physical": physical}


def snapshot():
    length = distance(NODE_A, NODE_B)
    local_x, local_y, _local_z = member_frame()
    parameter, hit = line_plane_intersection(LINE_ORIGIN, LINE_DIRECTION, NODE_A, FLOOR_NORMAL)
    rotated = rotate_xy((4.0, 0.0), 90.0)
    translated = add((3.0, 4.0, 0.0), (1.0, 2.0, 0.0))
    reflected = reflect_x_axis((3.0, 1.0, 0.0))
    scaled = scale(2.0, (2.0, 1.0, 0.0))
    bezier = bezier_quadratic(BEZIER, 0.5)
    spline = bspline_quadratic_segment(BEZIER, 0.5)
    cylinder = cylinder_fundamentals(CYLINDER_RADIUS_M)
    sphere = sphere_curvature(SPHERE_RADIUS_M)
    hypar = hypar_crown()
    crown = shell_crown_curvature()
    coarse_nodes, coarse_triangles = surface_mesh(COARSE_NU, COARSE_NV)
    fine_nodes, fine_triangles = surface_mesh(FINE_NU, FINE_NV)
    coarse = mesh_counts(coarse_nodes, coarse_triangles)
    fine = mesh_counts(fine_nodes, fine_triangles)
    coarse_quality = mesh_quality_summary(coarse_nodes, coarse_triangles)
    fine_quality = mesh_quality_summary(fine_nodes, fine_triangles)
    right = triangle_metrics((0.0, 0.0), (1.0, 0.0), (0.0, 1.0))
    flat = triangle_metrics((0.0, 0.0), (2.0, 0.0), (1.0, 0.05))
    gap = parabola_interpolation_gap()
    normal = shell_normal(0.0, 0.0)
    values = {
        "member_length_m": length,
        "member_lx": local_x[0],
        "member_ly": local_x[1],
        "local_y_x": local_y[0],
        "local_y_y": local_y[1],
        "floor_distance_m": point_plane_distance(FLOOR_POINT, NODE_A, FLOOR_NORMAL),
        "intersection_t": parameter,
        "intersection_x_m": hit[0],
        "rotated_y_m": rotated[1],
        "translated_x_m": translated[0],
        "translated_y_m": translated[1],
        "reflected_y_m": reflected[1],
        "scaled_x_m": scaled[0],
        "circle_kappa_per_m": circle_curvature(CIRCLE_RADIUS_M),
        "arch_radius_m": circular_arch_radius(ARCH_SPAN_M, ARCH_RISE_M),
        "parabola_kappa_per_m": parabola_crown_curvature(ARCH_SPAN_M, ARCH_RISE_M),
        "parabola_radius_m": 1.0 / parabola_crown_curvature(ARCH_SPAN_M, ARCH_RISE_M),
        "parabola_crown_m": parabola_height(4.0, ARCH_SPAN_M, ARCH_RISE_M),
        "bezier_y_m": bezier[1],
        "bspline_y_m": spline[1],
        "chord_y_m": 0.0,
        "cylinder_E": cylinder["E"],
        "cylinder_e": cylinder["e"],
        "cylinder_K": cylinder["K"],
        "cylinder_H": cylinder["H"],
        "sphere_K": sphere["K"],
        "sphere_H": sphere["H"],
        "hypar_K": hypar["K"],
        "hypar_H": hypar["H"],
        "shell_crown_m": shell_height(0.0, 0.0),
        "shell_k1_per_m": crown["k1"],
        "shell_k2_per_m": crown["k2"],
        "shell_K": crown["K"],
        "shell_H": crown["H"],
        "shell_normal_y": normal[1],
        "chord_error_coarse_m": chord_error(SHELL_HALF_X_M * 2.0 / COARSE_NU),
        "chord_error_fine_m": chord_error(SHELL_HALF_X_M * 2.0 / FINE_NU),
        "coarse_nodes": coarse["vertices"],
        "coarse_triangles": coarse["faces"],
        "coarse_edges": coarse["edges"],
        "coarse_euler": coarse["euler"],
        "fine_nodes": fine["vertices"],
        "fine_triangles": fine["faces"],
        "fine_edges": fine["edges"],
        "fine_euler": fine["euler"],
        "coarse_min_angle_deg": coarse_quality["min_angle_deg"],
        "coarse_max_aspect": coarse_quality["max_aspect"],
        "coarse_plan_jacobian": coarse_quality["min_plan_jacobian"],
        "fine_min_angle_deg": fine_quality["min_angle_deg"],
        "fine_max_aspect": fine_quality["max_aspect"],
        "bezier_centre_y_m": shell_bezier_controls()[1][1][1],
        "right_aspect": right["aspect"],
        "right_skew": right["skew"],
        "right_jacobian": right["jacobian"],
        "right_min_deg": right["min_deg"],
        "right_max_deg": right["max_deg"],
        "flat_aspect": flat["aspect"],
        "flat_skew": flat["skew"],
        "flat_jacobian": flat["jacobian"],
        "flat_min_deg": flat["min_deg"],
        "flat_max_deg": flat["max_deg"],
        "inverted_jacobian": triangle_metrics((0.0, 0.0), (0.0, 1.0), (1.0, 0.0))["jacobian"],
        "degenerate_jacobian": triangle_metrics((0.0, 0.0), (1.0, 0.0), (2.0, 0.0))["jacobian"],
        "duplicate_pairs": duplicate_pairs([(0.0, 0.0, 0.0), (0.0, 0.0, 1.0e-12), (1.0, 0.0, 0.0)]),
        "grid_centre_y_m": grid_height(3.0, 2.0),
        "grid_nodes": 9,
        "interp_sampled_m": gap["sampled_m"],
        "interp_true_m": gap["true_m"],
        "interp_gap_m": gap["gap_m"],
        "arch_radius_rise_1_m": circular_arch_radius(ARCH_SPAN_M, 1.0),
        "arch_radius_rise_3_m": circular_arch_radius(ARCH_SPAN_M, 3.0),
    }
    return values
