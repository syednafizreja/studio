"""Free energy and discrete dissipation for the signed-martensite model.

The expression matches thermodynamics.helmholtz_free_energy and the copy in
niti.helmholtz_free_energy at commit 1f648409. Units are MPa, which is MJ/m^3
for an energy density. The discrete work uses the trapezoidal rule on one
strain increment. A nonnegative result on a tested increment is not a proof
for every process.
"""

from __future__ import annotations

from .parameters import NiTiParams


def helmholtz_free_energy(eps: float, z: float, params: NiTiParams) -> float:
    sigma_0 = 0.5 * (params.sigma_Ms + params.sigma_Af)
    h_eq = 0.5 * (params.H_f + params.H_r)
    elastic = 0.5 * params.E * (eps - params.eps_L * z) ** 2
    transformation = params.eps_L * (sigma_0 * abs(z) + 0.5 * h_eq * z * z)
    return elastic + transformation


def stress_from_energy(eps: float, z: float, params: NiTiParams) -> float:
    """Partial derivative of the free energy with respect to strain at fixed z."""

    return params.E * (eps - params.eps_L * z)


def discrete_dissipation(
    eps_n: float,
    eps_new: float,
    z_n: float,
    z_new: float,
    sigma_n: float,
    sigma_new: float,
    params: NiTiParams,
) -> float:
    psi_n = helmholtz_free_energy(eps_n, z_n, params)
    psi_new = helmholtz_free_energy(eps_new, z_new, params)
    work = 0.5 * (sigma_n + sigma_new) * (eps_new - eps_n)
    return work - (psi_new - psi_n)


def cycle_dissipation(strain: list[float], params: NiTiParams) -> float:
    """Minimum trapezoidal dissipation over a committed strain history."""

    from .superelastic import niti_update

    minimum = float("inf")
    eps_n = 0.0
    z_n = 0.0
    sigma_n = 0.0
    for value in strain:
        sigma, z, _ = niti_update(float(value), z_n, params)
        step = discrete_dissipation(eps_n, float(value), z_n, z, sigma_n, sigma, params)
        minimum = min(minimum, step)
        eps_n, z_n, sigma_n = float(value), z, sigma
    return minimum
