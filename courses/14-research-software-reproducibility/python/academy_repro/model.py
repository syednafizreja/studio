"""Simply supported Euler-Bernoulli beam with a uniform downward load.

Sign convention, stated once:

- x is measured from the left support, in metres.
- w is a uniform load, positive downward, in newtons per metre.
- A reaction is positive upward.
- Shear on a left face is positive upward, so V(0) equals the left reaction.
- Bending moment is positive when it sags.
- Deflection v is positive downward.

Equilibrium of the whole beam gives two equal reactions, w L / 2.
Moment equilibrium about the right support gives the same pair.
The midspan moment w L^2 / 8 follows by substituting x = L / 2 into
M(x) = (w L / 2) x - w x^2 / 2.

With v positive downward, a sagging shape has negative curvature:
d^2 v / dx^2 is negative while M is positive. The equation is
EI d^2 v / dx^2 = -M. The closed-form midspan deflection
5 w L^4 / (384 EI) is that integral with v(0) = v(L) = 0, reported
positive downward. The numerical integrator solves the same differential
equation by trapezoids. It does not paste the closed form.

Assumptions that are not checked by a hash: linear elasticity, small
slopes, constant EI, no shear deformation, no axial force, self-weight
omitted, neutral axis at mid-depth, and a prismatic span. This is not a
real structure and not a design-code check.
"""

from __future__ import annotations

import math

from academy_repro.config import BeamConfig


class ModelError(ValueError):
    """A model call that breaks the stated assumptions."""


def reactions_N(span_m: float, load_N_per_m: float) -> tuple[float, float]:
    left = load_N_per_m * span_m / 2.0
    return left, left


def shear_N(span_m: float, load_N_per_m: float, x_m: float) -> float:
    _in_span(span_m, x_m)
    left, _right = reactions_N(span_m, load_N_per_m)
    return left - load_N_per_m * x_m


def moment_N_m(span_m: float, load_N_per_m: float, x_m: float) -> float:
    _in_span(span_m, x_m)
    left, _right = reactions_N(span_m, load_N_per_m)
    return left * x_m - load_N_per_m * x_m * x_m / 2.0


def midspan_moment_N_m(span_m: float, load_N_per_m: float) -> float:
    return moment_N_m(span_m, load_N_per_m, span_m / 2.0)


def midspan_stress_Pa(config: BeamConfig) -> float:
    moment = midspan_moment_N_m(config.span_m, config.load_N_per_m)
    return moment * (config.section_depth_m / 2.0) / config.second_moment_m4


def midspan_deflection_closed_m(config: BeamConfig) -> float:
    """5 w L^4 / (384 EI), positive downward."""
    w = config.load_N_per_m
    length = config.span_m
    ei = config.elastic_modulus_Pa * config.second_moment_m4
    return 5.0 * w * length**4 / (384.0 * ei)


def midspan_deflection_integrated_m(config: BeamConfig, panels: int = 800) -> float:
    """Double trapezoidal integral of -M / EI, then a rigid rotation that makes v(L) zero.

    The left-end slope is not known in advance. Integrating from a zero slope
    leaves a nonzero v(L). The linear term that restores v(L) = 0 is the
    simply supported boundary. This is not the closed form written out again.
    """
    if panels < 2 or panels % 2 != 0:
        raise ModelError("panels must be an even integer of at least 2")
    length = config.span_m
    load = config.load_N_per_m
    ei = config.elastic_modulus_Pa * config.second_moment_m4
    dx = length / panels
    kappa = []
    for index in range(panels + 1):
        x_m = index * dx
        kappa.append(-moment_N_m(length, load, x_m) / ei)
    slope = [0.0]
    for index in range(panels):
        slope.append(slope[-1] + 0.5 * (kappa[index] + kappa[index + 1]) * dx)
    disp = [0.0]
    for index in range(panels):
        disp.append(disp[-1] + 0.5 * (slope[index] + slope[index + 1]) * dx)
    slope0 = -disp[-1] / length
    mid = panels // 2
    return disp[mid] + slope0 * (mid * dx)


def equilibrium_residual_N(span_m: float, load_N_per_m: float) -> float:
    """Upward reactions minus the total downward load. Zero means vertical equilibrium."""
    left, right = reactions_N(span_m, load_N_per_m)
    return left + right - load_N_per_m * span_m


def _in_span(span_m: float, x_m: float) -> None:
    if not math.isfinite(x_m) or x_m < 0.0 or x_m > span_m:
        raise ModelError("x_m must lie on the span")
