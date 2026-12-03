"""Euler-Bernoulli plane frame element.

Each node carries axial displacement, transverse displacement, and rotation.
Rotation is counterclockwise. Shear deformation is not included.
A CalculiX B31 beam is a different element. This matrix is not that element.
"""

import math

from academy_sim.solve import apply_supports


def local_stiffness(length, modulus, area, inertia):
    axial = modulus * area / length
    bend = modulus * inertia
    l2 = length * length
    l3 = l2 * length
    return [
        [axial, 0.0, 0.0, -axial, 0.0, 0.0],
        [0.0, 12.0 * bend / l3, 6.0 * bend / l2, 0.0, -12.0 * bend / l3, 6.0 * bend / l2],
        [0.0, 6.0 * bend / l2, 4.0 * bend / length, 0.0, -6.0 * bend / l2, 2.0 * bend / length],
        [-axial, 0.0, 0.0, axial, 0.0, 0.0],
        [0.0, -12.0 * bend / l3, -6.0 * bend / l2, 0.0, 12.0 * bend / l3, -6.0 * bend / l2],
        [0.0, 6.0 * bend / l2, 2.0 * bend / length, 0.0, -6.0 * bend / l2, 4.0 * bend / length],
    ]


def transformation(cosine, sine):
    """Maps global (u, v, rotation) into the element axes."""
    row = (cosine, sine, 0.0)
    normal = (-sine, cosine, 0.0)
    spin = (0.0, 0.0, 1.0)
    block = (row, normal, spin)
    size = 6
    out = [[0.0] * size for _ in range(size)]
    for block_row in range(2):
        for i in range(3):
            for j in range(3):
                out[3 * block_row + i][3 * block_row + j] = block[i][j]
    return out


def global_stiffness(length, cosine, sine, modulus, area, inertia):
    local = local_stiffness(length, modulus, area, inertia)
    transform = transformation(cosine, sine)
    # Kg = T^T ke T
    temp = [[0.0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6):
            temp[i][j] = sum(local[i][k] * transform[k][j] for k in range(6))
    out = [[0.0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6):
            out[i][j] = sum(transform[k][i] * temp[k][j] for k in range(6))
    return out


def assemble(nodes, members, modulus, area, inertia):
    size = 3 * len(nodes)
    stiffness = [[0.0] * size for _ in range(size)]
    for start, stop in members:
        x1, y1 = nodes[start]
        x2, y2 = nodes[stop]
        length = math.hypot(x2 - x1, y2 - y1)
        if length == 0.0:
            raise ValueError("A beam member needs two distinct nodes.")
        element = global_stiffness(length, (x2 - x1) / length, (y2 - y1) / length, modulus, area, inertia)
        dofs = [3 * start + axis for axis in range(3)] + [3 * stop + axis for axis in range(3)]
        for row in range(6):
            for col in range(6):
                stiffness[dofs[row]][dofs[col]] += element[row][col]
    return stiffness


def solve(nodes, members, modulus, area, inertia, applied, prescribed):
    stiffness = assemble(nodes, members, modulus, area, inertia)
    return apply_supports(stiffness, applied, prescribed)


def simply_supported_point(span, load, at, modulus, inertia):
    """Downward displacement under a point load, from the closed form.

    The load and the returned displacement are positive downward, matching
    the Course 05 statement. y in the element solver is positive upward, so
    the solver's transverse displacement is the negative of this value.
    delta = P a^2 b^2 / (3 E I L)
    """
    left = at
    right = span - at
    return load * left**2 * right**2 / (3.0 * modulus * inertia * span)


def cantilever_tip(length, load, modulus, inertia):
    """Tip displacement in the direction of a transverse end load. P L^3 / (3 E I)."""
    return load * length**3 / (3.0 * modulus * inertia)
