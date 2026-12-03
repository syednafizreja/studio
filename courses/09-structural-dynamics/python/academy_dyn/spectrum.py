"""Response spectrum of one acceleration series. Pseudo-acceleration is not the absolute peak."""

import math

from academy_dyn.constants import ZETA
from academy_dyn.integrate import newmark
from academy_dyn.sdof import critical_damping


def oscillator_peaks(acceleration, dt, period, zeta=ZETA):
    omega = 2.0 * math.pi / period
    stiffness = omega * omega
    mass = 1.0
    damping = zeta * critical_damping(stiffness, mass)
    samples = list(acceleration)

    def force_at(time):
        index = int(round(time / dt))
        if index < 0:
            index = 0
        if index >= len(samples):
            index = len(samples) - 1
        return -mass * samples[index]

    steps = len(samples) - 1
    history = newmark(mass, stiffness, force_at, dt, steps, damping=damping)
    displacement = max(abs(value) for value in history["displacement"])
    absolute = [
        abs(-(damping * vel + stiffness * disp) / mass)
        for disp, vel in zip(history["displacement"], history["velocity"])
    ]
    return {
        "sd_m": displacement,
        "psv_m_per_s": omega * displacement,
        "psa_m_per_s2": omega * omega * displacement,
        "sa_abs_m_per_s2": max(absolute),
        "omega_rad_s": omega,
        "period_s": period,
    }


def spectrum(series, periods, zeta=ZETA):
    return [oscillator_peaks(series["acceleration_m_per_s2"], series["dt_s"], period, zeta) for period in periods]
