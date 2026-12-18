"""Educational signed-martensite return map.

The branches follow constitutive_sma.niti_update and the duplicate niti.niti_update
at commit 1f648409. This module does not import that repository. It is isothermal,
rate-independent, and one-dimensional. Temperature, rate, and a three-dimensional
transformation strain are not in the update.

z is the signed martensite fraction in [-1, 1]. Positive z is the tensile variant.
The update stores only z. The previous strain is not an internal variable.
"""

from __future__ import annotations

import math

from .parameters import NiTiParams


def validate_niti_update(eps_new: float, z_n: float, params: NiTiParams) -> None:
    """Refuse a non-finite input or a threshold order this update cannot use.

    Nothing is clipped. H_f and H_r must be positive, and the forward start
    must sit above the reverse start so the loop has a gap.
    """

    values = {
        "strain": eps_new,
        "z_n": z_n,
        "E": params.E,
        "eps_L": params.eps_L,
        "sigma_Ms": params.sigma_Ms,
        "sigma_Mf": params.sigma_Mf,
        "sigma_As": params.sigma_As,
        "sigma_Af": params.sigma_Af,
    }
    for name, value in values.items():
        if not math.isfinite(value):
            raise ValueError(f"{name} must be finite")
    if params.E <= 0.0:
        raise ValueError("E must be positive")
    if params.eps_L <= 0.0:
        raise ValueError("eps_L must be positive")
    if params.H_f <= 0.0:
        raise ValueError("forward hardening H_f must be positive")
    if params.H_r <= 0.0:
        raise ValueError("reverse hardening H_r must be positive")
    if not params.sigma_Ms > params.sigma_As:
        raise ValueError("sigma_Ms must be greater than sigma_As")
    if not -1.0 <= z_n <= 1.0:
        raise ValueError("z_n must lie in [-1, 1]")


def niti_update(eps_new: float, z_n: float, params: NiTiParams) -> tuple[float, float, float]:
    """Return stress in MPa, the new fraction, and the algorithmic tangent in MPa.

    The tangent is the derivative of this discrete branch, not a continuum
    modulus and not a secant from the origin.
    """

    validate_niti_update(eps_new, z_n, params)

    sigma_tr = params.E * (eps_new - params.eps_L * z_n)
    s_tr = 1.0 if sigma_tr >= 0.0 else -1.0
    s_n = 1.0 if z_n >= 0.0 else -1.0

    if abs(z_n) > 0.0:
        xi_n = abs(z_n)
        sigma_r = params.sigma_Af + params.H_r * xi_n
        if s_n * sigma_tr < sigma_r:
            dxi_rev = (sigma_r - s_n * sigma_tr) / (params.E * params.eps_L + params.H_r)
            if dxi_rev < xi_n:
                z_new = s_n * (xi_n - dxi_rev)
                sigma_new = params.E * (eps_new - params.eps_L * z_new)
                tangent = (params.E * params.H_r) / (params.E * params.eps_L + params.H_r)
                return sigma_new, z_new, tangent
            z_n = 0.0
            sigma_tr = params.E * eps_new
            s_tr = 1.0 if sigma_tr >= 0.0 else -1.0
            s_n = 1.0

    xi_n = abs(z_n)
    sigma_f = params.sigma_Ms + params.H_f * xi_n
    if xi_n < 1.0 and abs(sigma_tr) > sigma_f and (z_n == 0.0 or s_tr == s_n):
        dxi_fwd = (abs(sigma_tr) - sigma_f) / (params.E * params.eps_L + params.H_f)
        if xi_n + dxi_fwd < 1.0:
            z_new = s_tr * (xi_n + dxi_fwd)
            sigma_new = params.E * (eps_new - params.eps_L * z_new)
            tangent = (params.E * params.H_f) / (params.E * params.eps_L + params.H_f)
        else:
            z_new = s_tr
            sigma_new = params.E * (eps_new - params.eps_L * z_new)
            tangent = params.E
        return sigma_new, z_new, tangent

    return sigma_tr, z_n, params.E


def completion_strain(params: NiTiParams) -> float:
    """Tensile strain at which a forward step from z = 0 first reaches z = 1."""

    return (params.sigma_Ms + params.E * params.eps_L + params.H_f) / params.E


def forward_tangent_MPa(params: NiTiParams) -> float:
    """Algorithmic tangent on a partial forward branch, in MPa."""

    return (params.E * params.H_f) / (params.E * params.eps_L + params.H_f)


def reverse_tangent_MPa(params: NiTiParams) -> float:
    """Algorithmic tangent on a partial reverse branch, in MPa."""

    return (params.E * params.H_r) / (params.E * params.eps_L + params.H_r)


def stress_history(strain: list[float], params: NiTiParams, z0: float = 0.0) -> tuple[list[float], list[float], list[float]]:
    z = z0
    stresses: list[float] = []
    fractions: list[float] = []
    tangents: list[float] = []
    for value in strain:
        stress, z, tangent = niti_update(float(value), z, params)
        stresses.append(stress)
        fractions.append(z)
        tangents.append(tangent)
    return stresses, fractions, tangents


def newton_solve(
    target_stress: float,
    z_n: float,
    params: NiTiParams,
    eps_initial: float = 0.0,
    tolerance: float = 1e-12,
    max_iterations: int = 5,
) -> tuple[float, float, float, int]:
    """Solve sigma(eps, z_n) = target. The previous strain is not an input."""

    eps = eps_initial
    residual = target_stress
    for iterations in range(1, max_iterations + 1):
        sigma, z_new, tangent = niti_update(eps, z_n, params)
        residual = sigma - target_stress
        if abs(residual) < tolerance:
            return eps, z_new, residual, iterations
        if tangent == 0.0:
            raise RuntimeError("algorithmic tangent is zero")
        eps -= residual / tangent
    raise RuntimeError(
        f"Newton-Raphson did not converge in {max_iterations} iterations (residual={residual:.3e})"
    )
