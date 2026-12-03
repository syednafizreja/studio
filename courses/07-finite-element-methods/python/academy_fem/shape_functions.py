# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Interpolation used by the bar, the beam, and the triangle."""

import math


def bar_shape(x_m, length_m):
    """N1 = 1 - x/L, N2 = x/L. Both are 1 at their own node and 0 at the other."""
    if length_m <= 0.0:
        raise ValueError("The element length must be positive.")
    ratio = x_m / length_m
    return [1.0 - ratio, ratio]


def bar_shape_derivative(length_m):
    if length_m <= 0.0:
        raise ValueError("The element length must be positive.")
    return [-1.0 / length_m, 1.0 / length_m]


def quadratic_shape(x_m, length_m):
    """Three-node bar. Nodes at 0, L/2, and L. An extension, not the coded stiffness."""
    ratio = x_m / length_m
    return [
        (1.0 - ratio) * (1.0 - 2.0 * ratio),
        4.0 * ratio * (1.0 - ratio),
        ratio * (2.0 * ratio - 1.0),
    ]


def natural_coordinate(x_m, length_m):
    """xi in [-1, 1] maps the element. x = L (xi + 1) / 2, so dx/dxi = L/2."""
    return 2.0 * x_m / length_m - 1.0, length_m / 2.0


def hermite(xi, length_m):
    """Cubic beam functions for [v1, theta1, v2, theta2]. theta is dv/dx."""
    first = 0.25 * (2.0 - 3.0 * xi + xi**3)
    second = length_m * (1.0 - xi - xi**2 + xi**3) / 8.0
    third = 0.25 * (2.0 + 3.0 * xi - xi**3)
    fourth = length_m * (-1.0 - xi + xi**2 + xi**3) / 8.0
    return [first, second, third, fourth]


def hermite_curvature(xi, length_m):
    """d2v/dx2 coefficients. v positive upward."""
    scale = 4.0 / (length_m * length_m)
    return [
        scale * (1.5 * xi),
        scale * (length_m * (-2.0 + 6.0 * xi) / 8.0),
        scale * (-1.5 * xi),
        scale * (length_m * (2.0 + 6.0 * xi) / 8.0),
    ]


def gauss_legendre(points):
    """Points and weights on [-1, 1]."""
    if points == 1:
        return [(0.0, 2.0)]
    if points == 2:
        place = 1.0 / math.sqrt(3.0)
        return [(-place, 1.0), (place, 1.0)]
    if points == 3:
        place = math.sqrt(0.6)
        return [(-place, 5.0 / 9.0), (0.0, 8.0 / 9.0), (place, 5.0 / 9.0)]
    raise ValueError("This course codes one, two, and three Gauss points.")


def integrate_gauss(function, points):
    total = 0.0
    for place, weight in gauss_legendre(points):
        total += weight * function(place)
    return total
