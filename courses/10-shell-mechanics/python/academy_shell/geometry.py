"""Parametric cylinder used by this course. It is not the Course 06 polynomial and not ShellForm."""

import math


RADIUS_M = 4.0
SPHERE_RADIUS_M = 4.0


def cylinder_point(x_m, phi_rad, radius_m=RADIUS_M):
    """Point on r(x, phi) = (x, R sin phi, R cos phi). phi = 0 is the crown."""
    return (x_m, radius_m * math.sin(phi_rad), radius_m * math.cos(phi_rad))


def cylinder_normal(phi_rad):
    """Unit normal (0, sin phi, cos phi). At the crown it is +z."""
    return (0.0, math.sin(phi_rad), math.cos(phi_rad))


def cylinder_fundamental(radius_m=RADIUS_M):
    """First and second fundamental form for this parameterisation.

    E = r_x · r_x, F = r_x · r_phi, G = r_phi · r_phi.
    The second-form coefficient along phi is n · r_phi_phi.
    Normal curvature along phi is that coefficient divided by G.
    """
    first_e = 1.0
    first_f = 0.0
    first_g = radius_m * radius_m
    second_g = -radius_m
    kappa_phi = second_g / first_g
    return {
        "E": first_e,
        "F": first_f,
        "G": first_g,
        "g": second_g,
        "kappa_phi_1_per_m": kappa_phi,
    }


def cylinder_curvature(radius_m=RADIUS_M):
    """Principal curvatures, Gaussian curvature, and mean curvature.

    kappa_1 is the generator. kappa_2 is the hoop, signed with the normal above.
    Gaussian K = kappa_1 kappa_2. Mean H = (kappa_1 + kappa_2) / 2.
    """
    kappa_1 = 0.0
    kappa_2 = -1.0 / radius_m
    return {
        "kappa_1_1_per_m": kappa_1,
        "kappa_2_1_per_m": kappa_2,
        "gaussian_1_per_m2": kappa_1 * kappa_2,
        "mean_1_per_m": 0.5 * (kappa_1 + kappa_2),
        "magnitude_1_per_m": 1.0 / radius_m,
    }


def sphere_curvature(radius_m=SPHERE_RADIUS_M):
    """Sphere with the normal pointing outward, so both principal curvatures are -1/R."""
    kappa = -1.0 / radius_m
    return {
        "kappa_1_per_m": kappa,
        "gaussian_1_per_m2": kappa * kappa,
        "mean_1_per_m": kappa,
        "magnitude_1_per_m": 1.0 / radius_m,
    }


def edge_zone_m(radius_m, thickness_m):
    """Bending boundary-layer length scale sqrt(R t), in metres."""
    if radius_m <= 0.0 or thickness_m <= 0.0:
        raise ValueError("radius and thickness must be positive")
    return math.sqrt(radius_m * thickness_m)
