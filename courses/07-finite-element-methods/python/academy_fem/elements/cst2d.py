# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Constant-strain triangle for plane stress or plane strain.

This is a flat continuum element. It is not a shell and not a solid brick.
"""

from academy_fem.materials import plane_strain_matrix, plane_stress_matrix
from academy_fem.solvers import matmul, matvec, scale_matrix, transpose


def geometry(points):
    (x1, y1), (x2, y2), (x3, y3) = points
    twice = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    if twice <= 0.0:
        raise ValueError("Triangle nodes must run anticlockwise. A clockwise element is inverted.")
    area = 0.5 * twice
    slopes_x = [y2 - y3, y3 - y1, y1 - y2]
    slopes_y = [x3 - x2, x1 - x3, x2 - x1]
    return area, slopes_x, slopes_y


def area_coordinates(points, x_m, y_m):
    """Linear shape functions. They are 1 at their node and 0 at the other two.

    N_i = (a_i + b_i x + c_i y) / (2A). The sum is 1 at every point.
    """
    area, slopes_x, slopes_y = geometry(points)
    (x1, y1), (x2, y2), (x3, y3) = points
    constants = [
        x2 * y3 - x3 * y2,
        x3 * y1 - x1 * y3,
        x1 * y2 - x2 * y1,
    ]
    factor = 1.0 / (2.0 * area)
    return [
        factor * (constants[node] + slopes_x[node] * x_m + slopes_y[node] * y_m)
        for node in range(3)
    ]


def strain_displacement(points):
    area, slopes_x, slopes_y = geometry(points)
    factor = 1.0 / (2.0 * area)
    matrix = [[0.0] * 6 for _ in range(3)]
    for node in range(3):
        matrix[0][2 * node] = factor * slopes_x[node]
        matrix[1][2 * node + 1] = factor * slopes_y[node]
        matrix[2][2 * node] = factor * slopes_y[node]
        matrix[2][2 * node + 1] = factor * slopes_x[node]
    return matrix, area


def constitutive(modulus_pa, poisson, model):
    if model == "stress":
        return plane_stress_matrix(modulus_pa, poisson)
    if model == "strain":
        return plane_strain_matrix(modulus_pa, poisson)
    raise ValueError("The continuum model is 'stress' or 'strain'.")


def stiffness(points, thickness_m, modulus_pa, poisson, model="stress"):
    """ke = t A B^T D B. B is constant, so no quadrature is required."""
    operator, area = strain_displacement(points)
    elasticity = constitutive(modulus_pa, poisson, model)
    product = matmul(transpose(operator), matmul(elasticity, operator))
    return scale_matrix(product, thickness_m * area), operator, area


def strain(points, displacement):
    operator, _area = strain_displacement(points)
    return matvec(operator, displacement)


def stress(points, displacement, modulus_pa, poisson, model="stress"):
    elasticity = constitutive(modulus_pa, poisson, model)
    return matvec(elasticity, strain(points, displacement))
