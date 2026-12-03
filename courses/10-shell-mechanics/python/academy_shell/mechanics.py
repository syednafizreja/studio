"""Membrane resultants, plate stiffness, and classical linear buckling formulas.

These are closed-form teaching results. A CalculiX factor is a different object
and is not substituted for them.
"""

import math

E_PA = 200.0e9
NU = 0.3
THICKNESS_M = 0.01
PLATE_SIDE_M = 1.0
VESSEL_RADIUS_M = 2.0
VESSEL_THICKNESS_M = 0.01
VESSEL_PRESSURE_PA = 1.0e5
VESSEL_NU = 0.0


def bending_stiffness(e_pa=E_PA, thickness_m=THICKNESS_M, nu=NU):
    """D = E t^3 / (12 (1 - nu^2)), in N·m."""
    return e_pa * thickness_m ** 3 / (12.0 * (1.0 - nu * nu))


def membrane_stiffness(e_pa=E_PA, thickness_m=THICKNESS_M, nu=NU):
    """C = E t / (1 - nu^2), in N/m."""
    return e_pa * thickness_m / (1.0 - nu * nu)


def cylinder_membrane(pressure_pa=VESSEL_PRESSURE_PA, radius_m=VESSEL_RADIUS_M, thickness_m=VESSEL_THICKNESS_M, e_pa=E_PA, nu=VESSEL_NU):
    """Closed circular cylinder. Hoop and longitudinal resultants from equilibrium.

    Radial displacement uses the isotropic Hooke law with sigma_x = p R / (2 t)
    and sigma_theta = p R / t. It is not a CalculiX result.
    """
    n_hoop = pressure_pa * radius_m
    n_long = 0.5 * pressure_pa * radius_m
    sigma_hoop = n_hoop / thickness_m
    sigma_long = n_long / thickness_m
    strain_hoop = (sigma_hoop - nu * sigma_long) / e_pa
    return {
        "n_hoop_n_per_m": n_hoop,
        "n_long_n_per_m": n_long,
        "sigma_hoop_pa": sigma_hoop,
        "sigma_long_pa": sigma_long,
        "radial_m": strain_hoop * radius_m,
    }


def plate_ncr(e_pa=E_PA, thickness_m=THICKNESS_M, nu=NU, side_m=PLATE_SIDE_M):
    """Uniaxial critical force per unit width of a simply supported square plate.

    The Navier mode sin(pi x / a) sin(pi y / a) gives N_cr = 4 pi^2 D / a^2.
    """
    d_nm = bending_stiffness(e_pa, thickness_m, nu)
    return 4.0 * math.pi ** 2 * d_nm / (side_m * side_m)


def zoelly_pressure(e_pa=E_PA, thickness_m=THICKNESS_M, radius_m=VESSEL_RADIUS_M, nu=NU):
    """Classical linear critical pressure of a complete thin sphere.

    p_cl = 2 E (t/R)^2 / sqrt(3 (1 - nu^2)).
    This is not an experimental capacity and not a CalculiX factor.
    """
    return 2.0 * e_pa * (thickness_m / radius_m) ** 2 / math.sqrt(3.0 * (1.0 - nu * nu))


def cylinder_axial_stress(e_pa=E_PA, thickness_m=THICKNESS_M, radius_m=VESSEL_RADIUS_M, nu=NU):
    """Classical linear axial stress of a long perfect cylinder.

    sigma_cl = E (t/R) / sqrt(3 (1 - nu^2)).
    """
    return e_pa * (thickness_m / radius_m) / math.sqrt(3.0 * (1.0 - nu * nu))
