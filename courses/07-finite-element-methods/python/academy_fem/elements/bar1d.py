# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Two-node linear bar. Axial only."""

from academy_fem.shape_functions import bar_shape_derivative, gauss_legendre


def strain_operator(length_m):
    return bar_shape_derivative(length_m)


def stiffness(modulus_pa, area_m2, length_m):
    """ke = (EA/L) [[1, -1], [-1, 1]]. Constant E and A."""
    value = modulus_pa * area_m2 / length_m
    return [[value, -value], [-value, value]]


def stiffness_gauss(modulus_pa, area_m2, length_m, points=1):
    """Same integral on xi in [-1, 1]. One point is enough for constant B."""
    derivative = bar_shape_derivative(length_m)
    jacobian = length_m / 2.0
    total = [[0.0, 0.0], [0.0, 0.0]]
    for _place, weight in gauss_legendre(points):
        scale = weight * modulus_pa * area_m2 * jacobian
        for row in range(2):
            for col in range(2):
                total[row][col] += scale * derivative[row] * derivative[col]
    return total


def uniform_load(force_per_m, length_m):
    """Consistent nodal forces for a uniform axial load, positive in +x."""
    share = force_per_m * length_m / 2.0
    return [share, share]


def strain(length_m, end_displacements):
    derivative = bar_shape_derivative(length_m)
    return derivative[0] * end_displacements[0] + derivative[1] * end_displacements[1]


def stress(modulus_pa, length_m, end_displacements):
    return modulus_pa * strain(length_m, end_displacements)
