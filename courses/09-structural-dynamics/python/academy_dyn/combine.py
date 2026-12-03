"""SRSS and the equal-damping CQC coefficient. These combine modal peaks, not time-history traces."""

import math


def srss(peaks):
    return math.sqrt(sum(value * value for value in peaks))


def correlation(omega_i, omega_j, zeta):
    if omega_i <= 0.0 or omega_j <= 0.0:
        raise ValueError("Frequencies must be positive.")
    if zeta < 0.0:
        raise ValueError("Damping ratio cannot be negative.")
    beta = omega_i / omega_j
    zeta2 = zeta * zeta
    numerator = 8.0 * zeta2 * (1.0 + beta) * beta ** 1.5
    denominator = (1.0 - beta * beta) ** 2 + 4.0 * zeta2 * beta * (1.0 + beta) ** 2
    return numerator / denominator


def cqc(peaks, omegas, zeta):
    if len(peaks) != len(omegas):
        raise ValueError("Each modal peak needs its own frequency.")
    total = 0.0
    for i, left in enumerate(peaks):
        for j, right in enumerate(peaks):
            factor = 1.0 if i == j else correlation(omegas[i], omegas[j], zeta)
            total += factor * left * right
    return math.sqrt(total)
