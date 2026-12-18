"""Two-storey shear building. The closed form is the check for the matrix eigenproblem."""

import math

from academy_dyn.constants import STOREY_MASS_KG, STOREY_STIFFNESS_N_PER_M


def shear_stiffness(stiffness=STOREY_STIFFNESS_N_PER_M):
    return (
        (2.0 * stiffness, -stiffness),
        (-stiffness, stiffness),
    )


def shear_frequencies(mass=STOREY_MASS_KG, stiffness=STOREY_STIFFNESS_N_PER_M):
    ratio = stiffness / mass
    first = math.sqrt(ratio * (3.0 - math.sqrt(5.0)) / 2.0)
    second = math.sqrt(ratio * (3.0 + math.sqrt(5.0)) / 2.0)
    return first, second


def uniform_shear_frequencies(storeys, mass=STOREY_MASS_KG, stiffness=STOREY_STIFFNESS_N_PER_M):
    scale = 2.0 * math.sqrt(stiffness / mass)
    return tuple(
        scale * math.sin((2 * mode - 1) * math.pi / (4 * storeys + 2))
        for mode in range(1, storeys + 1)
    )


def uniform_shear_shape(storeys, mode):
    return tuple(
        math.sin(level * (2 * mode - 1) * math.pi / (2 * storeys + 1))
        for level in range(1, storeys + 1)
    )


def shear_shapes():
    first = (1.0 + math.sqrt(5.0)) / 2.0
    second = (1.0 - math.sqrt(5.0)) / 2.0
    return ((1.0, first), (1.0, second))


def _dot_mass(left, right, mass):
    return mass * (left[0] * right[0] + left[1] * right[1])


def _dot(left, right):
    return left[0] * right[0] + left[1] * right[1]


def modal_masses(mass=STOREY_MASS_KG):
    return tuple(_dot_mass(shape, shape, mass) for shape in shear_shapes())


def participation(mass=STOREY_MASS_KG):
    influence = (1.0, 1.0)
    factors = []
    effective = []
    for shape in shear_shapes():
        modal_mass = _dot_mass(shape, shape, mass)
        load = _dot_mass(shape, influence, mass)
        factors.append(load / modal_mass)
        effective.append(load * load / modal_mass)
    return {"gamma": tuple(factors), "effective_kg": tuple(effective), "total_kg": sum(effective)}


def uniform_shear_matrices(storeys, mass=STOREY_MASS_KG, stiffness=STOREY_STIFFNESS_N_PER_M, dashpot=0.0):
    """Mass, damping, and stiffness for a uniform shear building.

    Floor 1 is the first free floor. The matrix is storeys by storeys.
    A storey dashpot uses the same pattern as the storey stiffness.
    """
    if storeys < 1:
        raise ValueError("a shear building needs at least one free floor")
    stiff = [[0.0 for _column in range(storeys)] for _row in range(storeys)]
    stiff[0][0] += stiffness
    for level in range(storeys - 1):
        stiff[level][level] += stiffness
        stiff[level + 1][level + 1] += stiffness
        stiff[level][level + 1] -= stiffness
        stiff[level + 1][level] -= stiffness
    mass_matrix = [[mass if row == column else 0.0 for column in range(storeys)] for row in range(storeys)]
    if dashpot:
        damping = [[dashpot / stiffness * value for value in row] for row in stiff]
    else:
        damping = [[0.0 for _column in range(storeys)] for _row in range(storeys)]
    return mass_matrix, damping, stiff


def modal_damping_ratios(mass, damping, stiffness):
    """Modal damping ratios of a symmetric damping matrix.

    zeta_i = phi_i^T C phi_i / (2 omega_i phi_i^T M phi_i). A storey dashpot
    sized from one 5 percent oscillator does not put 5 percent in every mode
    when C is proportional to K. Higher modes then carry more damping.
    """
    import numpy as np

    mass = np.asarray(mass, dtype=float)
    damping = np.asarray(damping, dtype=float)
    stiffness = np.asarray(stiffness, dtype=float)
    if damping.shape != mass.shape or not np.allclose(damping, damping.T):
        raise ValueError("the damping matrix is not symmetric")
    stiffness_values = np.linalg.eigvalsh(damping)
    modes, vectors = np.linalg.eig(np.linalg.solve(mass, stiffness))
    order = np.argsort(modes.real)
    ratios = []
    omegas = []
    for index in order:
        omega = math.sqrt(max(float(modes[index].real), 0.0))
        shape = np.real(vectors[:, index])
        modal_mass = float(shape @ mass @ shape)
        modal_damping = float(shape @ damping @ shape)
        ratio = modal_damping / (2.0 * omega * modal_mass) if omega > 0.0 and modal_mass != 0.0 else 0.0
        ratios.append(ratio)
        omegas.append(omega)
    return {
        "zeta": tuple(ratios),
        "omega_rad_s": tuple(omegas),
        "damping_eigenvalues": tuple(float(value) for value in stiffness_values),
        "symmetric": True,
    }


def orthogonality(mass=STOREY_MASS_KG):
    shapes = shear_shapes()
    return _dot_mass(shapes[0], shapes[1], mass)


def static_response(force=(1000.0, 1000.0), mass=STOREY_MASS_KG, stiffness=STOREY_STIFFNESS_N_PER_M):
    matrix = shear_stiffness(stiffness)
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    roof_numerator = matrix[0][0] * force[1] - matrix[1][0] * force[0]
    floor_numerator = matrix[1][1] * force[0] - matrix[0][1] * force[1]
    floor = floor_numerator / determinant
    roof = roof_numerator / determinant
    shapes = shear_shapes()
    omegas = shear_frequencies(mass, stiffness)
    modal_floor = 0.0
    modal_roof = 0.0
    first_roof = 0.0
    contributions = []
    for shape, omega in zip(shapes, omegas):
        modal_stiffness = (omega * omega) * _dot_mass(shape, shape, mass)
        coordinate = _dot(shape, force) / modal_stiffness
        contributions.append(coordinate)
        modal_floor += shape[0] * coordinate
        modal_roof += shape[1] * coordinate
    first_coordinate = contributions[0]
    first_roof = shapes[0][1] * first_coordinate
    return {
        "floor_m": floor,
        "roof_m": roof,
        "modal_floor_m": modal_floor,
        "modal_roof_m": modal_roof,
        "mode1_roof_m": first_roof,
    }


def rayleigh_coefficients(zeta, omega_i, omega_j):
    if omega_i <= 0.0 or omega_j <= 0.0:
        raise ValueError("The two frequencies must be positive.")
    alpha = 2.0 * zeta * omega_i * omega_j / (omega_i + omega_j)
    beta = 2.0 * zeta / (omega_i + omega_j)
    return alpha, beta


def rayleigh_ratio(omega, alpha, beta):
    return alpha / (2.0 * omega) + beta * omega / 2.0


def solve_two(matrix, force):
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    if determinant == 0.0:
        raise ValueError("The two-by-two matrix is singular.")
    first = (matrix[1][1] * force[0] - matrix[0][1] * force[1]) / determinant
    second = (matrix[0][0] * force[1] - matrix[1][0] * force[0]) / determinant
    return first, second
