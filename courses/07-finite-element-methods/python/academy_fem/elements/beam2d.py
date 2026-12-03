# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Euler-Bernoulli beam. Degrees of freedom [v1, theta1, v2, theta2].

v is positive upward. theta is dv/dx, anticlockwise positive.
Shear deformation is omitted. This is not a Timoshenko element.
"""

from academy_fem.shape_functions import gauss_legendre, hermite, hermite_curvature


def stiffness(modulus_pa, inertia_m4, length_m):
    factor = modulus_pa * inertia_m4 / length_m**3
    length = length_m
    raw = [
        [12.0, 6.0 * length, -12.0, 6.0 * length],
        [6.0 * length, 4.0 * length**2, -6.0 * length, 2.0 * length**2],
        [-12.0, -6.0 * length, 12.0, -6.0 * length],
        [6.0 * length, 2.0 * length**2, -6.0 * length, 4.0 * length**2],
    ]
    return [[factor * value for value in row] for row in raw]


def stiffness_gauss(modulus_pa, inertia_m4, length_m, points=2):
    jacobian = length_m / 2.0
    total = [[0.0, 0.0, 0.0, 0.0] for _ in range(4)]
    for place, weight in gauss_legendre(points):
        curvature = hermite_curvature(place, length_m)
        scale = weight * modulus_pa * inertia_m4 * jacobian
        for row in range(4):
            for col in range(4):
                total[row][col] += scale * curvature[row] * curvature[col]
    return total


def uniform_load(force_per_m, length_m):
    """Consistent nodal load. force_per_m is positive upward."""
    length = length_m
    return [
        force_per_m * length / 2.0,
        force_per_m * length**2 / 12.0,
        force_per_m * length / 2.0,
        -force_per_m * length**2 / 12.0,
    ]


def point_load(length_m, place_m, force_y):
    """A point force between the nodes, positive upward, moved to the nodes by the shape functions."""
    if place_m < 0.0 or place_m > length_m:
        raise ValueError("The point load is outside the element.")
    xi = 2.0 * place_m / length_m - 1.0
    return [force_y * value for value in hermite(xi, length_m)]


def displacement_at(xi, length_m, nodal):
    shapes = hermite(xi, length_m)
    return sum(shapes[index] * nodal[index] for index in range(4))


def sagging_moment(xi, length_m, modulus_pa, inertia_m4, nodal):
    """Sagging moment, positive when the top fibre is in compression.

    v is positive upward, so a sagging curve has positive curvature and M = EI v''.
    """
    curvature = hermite_curvature(xi, length_m)
    second = sum(curvature[index] * nodal[index] for index in range(4))
    return modulus_pa * inertia_m4 * second
