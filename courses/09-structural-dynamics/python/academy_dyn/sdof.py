"""Single-degree analytical solutions. Positive displacement and positive force share a direction."""

import math

from academy_dyn.constants import FORCE_N, MASS_KG, STIFFNESS_N_PER_M, U0_M, ZETA


def circular_frequency(stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    if mass <= 0 or stiffness <= 0:
        raise ValueError("Mass and stiffness must be positive.")
    return math.sqrt(stiffness / mass)


def natural_period(stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    return 2.0 * math.pi / circular_frequency(stiffness, mass)


def natural_frequency_hz(stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    return 1.0 / natural_period(stiffness, mass)


def critical_damping(stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    return 2.0 * math.sqrt(stiffness * mass)


def damping_coefficient(zeta=ZETA, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    return zeta * critical_damping(stiffness, mass)


def damped_frequency(zeta=ZETA, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    if zeta >= 1.0:
        raise ValueError("The damped frequency is defined for underdamped motion.")
    omega = circular_frequency(stiffness, mass)
    return omega * math.sqrt(1.0 - zeta * zeta)


def logarithmic_decrement(zeta=ZETA):
    if zeta <= 0.0 or zeta >= 1.0:
        raise ValueError("The logarithmic decrement used here is for underdamped motion.")
    return 2.0 * math.pi * zeta / math.sqrt(1.0 - zeta * zeta)


def undamped_free(time, displacement0=U0_M, velocity0=0.0, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    omega = circular_frequency(stiffness, mass)
    return displacement0 * math.cos(omega * time) + (velocity0 / omega) * math.sin(omega * time)


def _underdamped_coefficients(displacement0, velocity0, omega, zeta):
    omega_d = omega * math.sqrt(1.0 - zeta * zeta)
    amplitude = displacement0
    sine = (velocity0 + zeta * omega * displacement0) / omega_d
    return amplitude, sine, omega_d


def underdamped_free(time, displacement0=U0_M, velocity0=0.0, zeta=ZETA, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    if zeta <= 0.0 or zeta >= 1.0:
        raise ValueError("Use the undamped, critical, or overdamped solution for this damping ratio.")
    omega = circular_frequency(stiffness, mass)
    amplitude, sine, omega_d = _underdamped_coefficients(displacement0, velocity0, omega, zeta)
    decay = math.exp(-zeta * omega * time)
    return decay * (amplitude * math.cos(omega_d * time) + sine * math.sin(omega_d * time))


def critical_free(time, displacement0=U0_M, velocity0=0.0, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    omega = circular_frequency(stiffness, mass)
    amplitude = displacement0
    slope = velocity0 + omega * displacement0
    return (amplitude + slope * time) * math.exp(-omega * time)


def overdamped_free(time, displacement0=U0_M, velocity0=0.0, zeta=1.5, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    if zeta <= 1.0:
        raise ValueError("Overdamped motion needs a damping ratio above 1.")
    omega = circular_frequency(stiffness, mass)
    root = omega * math.sqrt(zeta * zeta - 1.0)
    rate_slow = -zeta * omega + root
    rate_fast = -zeta * omega - root
    coefficient = (velocity0 - rate_fast * displacement0) / (rate_slow - rate_fast)
    other = displacement0 - coefficient
    return coefficient * math.exp(rate_slow * time) + other * math.exp(rate_fast * time)


def free_response(time, zeta, displacement0=U0_M, velocity0=0.0, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    if zeta < 0.0:
        raise ValueError("The damping ratio cannot be negative in this model.")
    if zeta == 0.0:
        return undamped_free(time, displacement0, velocity0, stiffness, mass)
    if abs(zeta - 1.0) <= 1.0e-12:
        return critical_free(time, displacement0, velocity0, stiffness, mass)
    if zeta < 1.0:
        return underdamped_free(time, displacement0, velocity0, zeta, stiffness, mass)
    return overdamped_free(time, displacement0, velocity0, zeta, stiffness, mass)


def frequency_ratio_response(ratio, zeta=ZETA):
    return math.sqrt((1.0 - ratio * ratio) ** 2 + (2.0 * zeta * ratio) ** 2)


def harmonic_amplitude(force=FORCE_N, ratio=1.0, zeta=ZETA, stiffness=STIFFNESS_N_PER_M):
    return (force / stiffness) / frequency_ratio_response(ratio, zeta)


def harmonic_phase(ratio=1.0, zeta=ZETA):
    return math.atan2(2.0 * zeta * ratio, 1.0 - ratio * ratio)


def dynamic_amplification(ratio=1.0, zeta=ZETA):
    return 1.0 / frequency_ratio_response(ratio, zeta)


def harmonic_total(time, force=FORCE_N, ratio=1.0, zeta=ZETA, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    """Rest initial conditions. The particular solution is the steady state."""
    if zeta <= 0.0 or zeta >= 1.0:
        raise ValueError("This closed form is the underdamped harmonic solution.")
    omega = circular_frequency(stiffness, mass)
    omega_drive = ratio * omega
    amplitude = harmonic_amplitude(force, ratio, zeta, stiffness)
    phase = harmonic_phase(ratio, zeta)
    cosine = amplitude * math.cos(phase)
    sine_drive = amplitude * omega_drive * math.sin(phase)
    decay_cosine = -cosine
    omega_d = omega * math.sqrt(1.0 - zeta * zeta)
    decay_sine = (zeta * omega * decay_cosine - sine_drive) / omega_d
    steady = amplitude * math.cos(omega_drive * time - phase)
    decay = math.exp(-zeta * omega * time)
    transient = decay * (decay_cosine * math.cos(omega_d * time) + decay_sine * math.sin(omega_d * time))
    return steady + transient


def mechanical_energy(displacement, velocity, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    return 0.5 * mass * velocity * velocity + 0.5 * stiffness * displacement * displacement


def exact_step(time, force=FORCE_N, stiffness=STIFFNESS_N_PER_M, mass=MASS_KG):
    omega = circular_frequency(stiffness, mass)
    return (force / stiffness) * (1.0 - math.cos(omega * time))


def harmonic_base_peaks(amplitude=1.0, zeta=ZETA):
    """Steady peaks for ground acceleration amplitude * cos(omega_n t)."""
    pseudo = amplitude / (2.0 * zeta)
    absolute = amplitude * math.sqrt(1.0 + 1.0 / (4.0 * zeta * zeta))
    return {"psa_m_per_s2": pseudo, "sa_m_per_s2": absolute}
