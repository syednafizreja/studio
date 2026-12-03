# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Classroom constants shared with Course 05, and the isotropic elasticity matrices."""

E_PA = 200.0e9
NU = 0.30
BAR_L_M = 2.0
BAR_A_M2 = 500.0e-6
BAR_N_N = 40_000.0
BAR_Q_N_PER_M = 20_000.0
BEAM_L_M = 6.0
BEAM_P_N = 12_000.0
BEAM_A_M = 2.0
UDL_N_PER_M = 4_000.0
WIDTH_M = 0.05
DEPTH_M = 0.20
TRUSS_SPAN_M = 6.0
TRUSS_HEIGHT_M = 4.0
TRUSS_P_N = 12_000.0
TRUSS_AREA_M2 = 500.0e-6
CANTILEVER_L_M = 2.0
CANTILEVER_P_N = 12_000.0
STRIP_HEIGHT_M = 0.02
STRIP_THICKNESS_M = 0.025


def second_moment_m4(width_m=WIDTH_M, depth_m=DEPTH_M):
    return width_m * depth_m**3 / 12.0


def flexural_rigidity(modulus_pa=E_PA, width_m=WIDTH_M, depth_m=DEPTH_M):
    return modulus_pa * second_moment_m4(width_m, depth_m)


def plane_stress_matrix(modulus_pa=E_PA, poisson=NU):
    """Plane stress. sigma = D epsilon, with the vector [sx, sy, txy]."""
    factor = modulus_pa / (1.0 - poisson * poisson)
    shear = (1.0 - poisson) / 2.0
    return [
        [factor, factor * poisson, 0.0],
        [factor * poisson, factor, 0.0],
        [0.0, 0.0, factor * shear],
    ]


def plane_strain_matrix(modulus_pa=E_PA, poisson=NU):
    """Plane strain. The out-of-plane strain is zero. This is not a shell theory."""
    factor = modulus_pa / ((1.0 + poisson) * (1.0 - 2.0 * poisson))
    shear = (1.0 - 2.0 * poisson) / 2.0
    return [
        [factor * (1.0 - poisson), factor * poisson, 0.0],
        [factor * poisson, factor * (1.0 - poisson), 0.0],
        [0.0, 0.0, factor * shear],
    ]


def shear_modulus_pa(modulus_pa=E_PA, poisson=NU):
    return modulus_pa / (2.0 * (1.0 + poisson))
