# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Two-node truss in the plane. Axial stiffness only. No bending stiffness."""

import math

from academy_fem.solvers import scale_matrix


def direction(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    length = math.hypot(dx, dy)
    if length <= 0.0:
        raise ValueError("A truss member needs two distinct nodes.")
    return dx / length, dy / length, length


def stiffness(x1, y1, x2, y2, modulus_pa, area_m2):
    """4 by 4 global stiffness for degrees of freedom [u1, v1, u2, v2]."""
    cosine, sine, length = direction(x1, y1, x2, y2)
    cc = cosine * cosine
    ss = sine * sine
    cs = cosine * sine
    geometric = [
        [cc, cs, -cc, -cs],
        [cs, ss, -cs, -ss],
        [-cc, -cs, cc, cs],
        [-cs, -ss, cs, ss],
    ]
    return scale_matrix(geometric, modulus_pa * area_m2 / length)


def axial_force(x1, y1, x2, y2, modulus_pa, area_m2, displacement):
    """Tension positive. displacement is [u1, v1, u2, v2] in global axes."""
    cosine, sine, length = direction(x1, y1, x2, y2)
    elongation = cosine * (displacement[2] - displacement[0]) + sine * (displacement[3] - displacement[1])
    return modulus_pa * area_m2 * elongation / length
