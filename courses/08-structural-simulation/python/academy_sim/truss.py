"""Pin-jointed plane truss. Tension is positive. Rotation is not an unknown."""

import math

from academy_sim.solve import apply_supports


def member_geometry(nodes, ends):
    start, stop = ends
    x1, y1 = nodes[start]
    x2, y2 = nodes[stop]
    length = math.hypot(x2 - x1, y2 - y1)
    if length == 0.0:
        raise ValueError("A truss member needs two distinct nodes.")
    return length, (x2 - x1) / length, (y2 - y1) / length


def assemble(nodes, members, area, modulus):
    size = 2 * len(nodes)
    stiffness = [[0.0] * size for _ in range(size)]
    for ends in members:
        length, cosine, sine = member_geometry(nodes, ends)
        scale = modulus * area / length
        cc = cosine * cosine
        ss = sine * sine
        cs = cosine * sine
        local = (
            (cc, cs, -cc, -cs),
            (cs, ss, -cs, -ss),
            (-cc, -cs, cc, cs),
            (-cs, -ss, cs, ss),
        )
        dofs = (2 * ends[0], 2 * ends[0] + 1, 2 * ends[1], 2 * ends[1] + 1)
        for row in range(4):
            for col in range(4):
                stiffness[dofs[row]][dofs[col]] += scale * local[row][col]
    return stiffness


def member_forces(nodes, members, area, modulus, displacement):
    """Axial force in each member. Tension is positive."""
    forces = []
    for ends in members:
        length, cosine, sine = member_geometry(nodes, ends)
        i, j = ends
        ui, vi = displacement[2 * i], displacement[2 * i + 1]
        uj, vj = displacement[2 * j], displacement[2 * j + 1]
        stretch = (uj - ui) * cosine + (vj - vi) * sine
        forces.append(modulus * area / length * stretch)
    return forces


def solve(nodes, members, area, modulus, applied, prescribed):
    stiffness = assemble(nodes, members, area, modulus)
    displacement, reaction = apply_supports(stiffness, applied, prescribed)
    forces = member_forces(nodes, members, area, modulus, displacement)
    return displacement, reaction, forces
