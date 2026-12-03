"""Small-strain isotropic elasticity. Engineering shear strain is the vector entry."""

from __future__ import annotations

import math

from .parameters import BAR_AREA_M2, BAR_E_MPA, BAR_FORCE_N, BAR_LENGTH_M, ElasticParams


def uniaxial_stress_MPa(force_N: float, area_m2: float) -> float:
    if area_m2 <= 0.0:
        raise ValueError("area must be positive")
    return (force_N / area_m2) / 1.0e6


def uniaxial_strain(stress_MPa: float, young_modulus_MPa: float) -> float:
    if young_modulus_MPa <= 0.0:
        raise ValueError("Young's modulus must be positive")
    return stress_MPa / young_modulus_MPa


def extension_m(strain: float, length_m: float) -> float:
    if length_m <= 0.0:
        raise ValueError("length must be positive")
    return strain * length_m


def bar_response(
    force_N: float = BAR_FORCE_N,
    area_m2: float = BAR_AREA_M2,
    length_m: float = BAR_LENGTH_M,
    young_modulus_MPa: float = BAR_E_MPA,
) -> dict[str, float]:
    stress = uniaxial_stress_MPa(force_N, area_m2)
    strain = uniaxial_strain(stress, young_modulus_MPa)
    return {
        "stress_MPa": stress,
        "strain": strain,
        "extension_m": extension_m(strain, length_m),
        "energy_MJ_per_m3": 0.5 * stress * strain,
    }


def shear_modulus_MPa(params: ElasticParams) -> float:
    return params.young_modulus_MPa / (2.0 * (1.0 + params.poisson))


def bulk_modulus_MPa(params: ElasticParams) -> float:
    return params.young_modulus_MPa / (3.0 * (1.0 - 2.0 * params.poisson))


def lame_lambda_MPa(params: ElasticParams) -> float:
    e = params.young_modulus_MPa
    nu = params.poisson
    return e * nu / ((1.0 + nu) * (1.0 - 2.0 * nu))


def principal_stress_2d(sigma_x: float, sigma_y: float, tau_xy: float) -> tuple[float, float]:
    average = 0.5 * (sigma_x + sigma_y)
    radius = math.sqrt((0.5 * (sigma_x - sigma_y)) ** 2 + tau_xy**2)
    return average + radius, average - radius


def stiffness_3d(params: ElasticParams) -> list[list[float]]:
    """Voigt matrix for (ex, ey, ez, gxy, gyz, gzx). gxy is engineering shear."""

    lam = lame_lambda_MPa(params)
    mu = shear_modulus_MPa(params)
    diagonal = lam + 2.0 * mu
    row0 = [diagonal, lam, lam, 0.0, 0.0, 0.0]
    row1 = [lam, diagonal, lam, 0.0, 0.0, 0.0]
    row2 = [lam, lam, diagonal, 0.0, 0.0, 0.0]
    row3 = [0.0, 0.0, 0.0, mu, 0.0, 0.0]
    row4 = [0.0, 0.0, 0.0, 0.0, mu, 0.0]
    row5 = [0.0, 0.0, 0.0, 0.0, 0.0, mu]
    return [row0, row1, row2, row3, row4, row5]


def plane_stress_matrix(params: ElasticParams) -> list[list[float]]:
    e = params.young_modulus_MPa
    nu = params.poisson
    scale = e / (1.0 - nu * nu)
    shear = 0.5 * (1.0 - nu)
    return [
        [scale, scale * nu, 0.0],
        [scale * nu, scale, 0.0],
        [0.0, 0.0, scale * shear],
    ]


def plane_strain_matrix(params: ElasticParams) -> list[list[float]]:
    e = params.young_modulus_MPa
    nu = params.poisson
    scale = e / ((1.0 + nu) * (1.0 - 2.0 * nu))
    return [
        [scale * (1.0 - nu), scale * nu, 0.0],
        [scale * nu, scale * (1.0 - nu), 0.0],
        [0.0, 0.0, scale * 0.5 * (1.0 - 2.0 * nu)],
    ]


def matrix_is_symmetric(matrix: list[list[float]], tol: float = 1e-9) -> bool:
    size = len(matrix)
    for i in range(size):
        for j in range(size):
            if abs(matrix[i][j] - matrix[j][i]) > tol:
                return False
    return True


def apply_matrix(matrix: list[list[float]], vector: list[float]) -> list[float]:
    return [sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix]


def infinitesimal_strain(grad: list[list[float]]) -> list[list[float]]:
    """eps = (grad + grad^T) / 2. grad[i][j] is du_i / dx_j."""

    size = len(grad)
    out = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            out[i][j] = 0.5 * (grad[i][j] + grad[j][i])
    return out


def volumetric_strain(strain: list[list[float]]) -> float:
    return sum(strain[i][i] for i in range(len(strain)))
