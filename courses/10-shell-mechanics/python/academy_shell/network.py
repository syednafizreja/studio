"""Force density for an educational pin-jointed network.

The educational sign is the one in the lesson: positive q is tension, and
sum_j q_ij (x_i - x_j) = p_i. ShellForm uses the opposite sign for q so that
a compression network stands above its supports. This module does not import
ShellForm.
"""

from .linalg import solve_linear


def solve_network(coordinates, edges, densities, fixed, loads):
    """Return coordinates that satisfy nodal equilibrium at the given densities.

    coordinates: sequence of (x, y, z) in metres.
    edges: sequence of (i, j).
    densities: force density on each edge, N/m. Positive is tension here.
    fixed: indices whose coordinates stay as given.
    loads: sequence of (px, py, pz) in newtons, one row per node.
    """
    count = len(coordinates)
    if len(loads) != count:
        raise ValueError("each node needs a load")
    if len(edges) != len(densities):
        raise ValueError("each edge needs a force density")
    free = [i for i in range(count) if i not in set(fixed)]
    if not free:
        return [tuple(row) for row in coordinates]
    index = {node: row for row, node in enumerate(free)}
    size = len(free)
    matrix = [[0.0] * size for _ in range(size)]
    incident = [[] for _ in range(count)]
    for (left, right), density in zip(edges, densities):
        incident[left].append((right, density))
        incident[right].append((left, density))
    for node in free:
        row = index[node]
        for other, density in incident[node]:
            matrix[row][row] += density
            if other in index:
                matrix[row][index[other]] -= density
    solved = [list(row) for row in coordinates]
    for axis in range(3):
        rhs = []
        for node in free:
            value = loads[node][axis]
            for other, density in incident[node]:
                if other not in index:
                    value += density * coordinates[other][axis]
            rhs.append(value)
        part = solve_linear(matrix, rhs)
        for node, value in zip(free, part):
            solved[node][axis] = value
    return [tuple(row) for row in solved]


def residual(coordinates, edges, densities, fixed, loads):
    """Return the largest absolute free-node residual, in newtons."""
    fixed_set = set(fixed)
    incident = [[] for _ in coordinates]
    for (left, right), density in zip(edges, densities):
        incident[left].append((right, density))
        incident[right].append((left, density))
    worst = 0.0
    for node, load in enumerate(loads):
        if node in fixed_set:
            continue
        for axis in range(3):
            total = -load[axis]
            for other, density in incident[node]:
                total += density * (coordinates[node][axis] - coordinates[other][axis])
            worst = max(worst, abs(total))
    return worst


def classroom_tripod():
    """One free node, three ties, q = 1 N/m, load (0, 0, -3) N."""
    coordinates = ((0.0, 0.0, 2.0), (2.0, 0.0, 2.0), (1.0, 2.0, 2.0), (0.0, 0.0, 0.0))
    edges = ((0, 3), (1, 3), (2, 3))
    densities = (1.0, 1.0, 1.0)
    fixed = (0, 1, 2)
    loads = ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, -3.0))
    found = solve_network(coordinates, edges, densities, fixed, loads)
    return {
        "coordinates_m": found,
        "x_m": found[3][0],
        "y_m": found[3][1],
        "z_m": found[3][2],
        "residual_n": residual(found, edges, densities, fixed, loads),
    }


def classroom_cable():
    """Two free nodes on a span of 2 m. Positive q, downward loads, so the cable sags."""
    coordinates = ((0.0, 0.0, 0.0), (2.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 0.0))
    edges = ((0, 2), (2, 3), (3, 1))
    densities = (2.0, 1.0, 2.0)
    fixed = (0, 1)
    loads = ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, -1.0), (0.0, 0.0, -1.0))
    found = solve_network(coordinates, edges, densities, fixed, loads)
    return {
        "coordinates_m": found,
        "left_x_m": found[2][0],
        "right_x_m": found[3][0],
        "left_z_m": found[2][2],
        "right_z_m": found[3][2],
        "residual_n": residual(found, edges, densities, fixed, loads),
    }
