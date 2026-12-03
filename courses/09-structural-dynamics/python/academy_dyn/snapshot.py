"""One dictionary the JavaScript twin must match."""

import math

from academy_dyn.combine import correlation, cqc, srss
from academy_dyn.constants import (
    CLOSE_OMEGA_RAD_S,
    CLOSE_PEAKS,
    FORCE_N,
    MASS_KG,
    MODAL_PEAKS_M,
    STIFFNESS_N_PER_M,
    U0_M,
    ZETA,
)
from academy_dyn.diaphragm import flexible, rigid
from academy_dyn.ground import arias_intensity, cumulative_squared, half_sine, significant_duration, synthetic_series
from academy_dyn.hysteresis import plastic_cycle, residual_displacement, zero_force_displacement
from academy_dyn.integrate import central_difference_demo, newmark_step_history, timestep_errors
from academy_dyn.mdof import (
    modal_masses,
    orthogonality,
    participation,
    rayleigh_coefficients,
    rayleigh_ratio,
    shear_frequencies,
    shear_shapes,
    static_response,
    uniform_shear_frequencies,
)
from academy_dyn.sdof import (
    circular_frequency,
    critical_damping,
    damped_frequency,
    damping_coefficient,
    dynamic_amplification,
    exact_step,
    harmonic_amplitude,
    harmonic_base_peaks,
    harmonic_phase,
    logarithmic_decrement,
    mechanical_energy,
    natural_frequency_hz,
    natural_period,
    underdamped_free,
    undamped_free,
)
from academy_dyn.spectrum import oscillator_peaks


def _damped_half_cycle():
    omega = circular_frequency()
    omega_d = damped_frequency()
    time = math.pi / omega_d
    return underdamped_free(time), time, math.exp(-ZETA * omega * time) * (-U0_M)


def snapshot():
    omega = circular_frequency()
    period = natural_period()
    omega_d = damped_frequency()
    damped_value, damped_time, damped_closed = _damped_half_cycle()
    quarter = undamped_free(period / 4.0)
    energy_start = mechanical_energy(U0_M, 0.0)
    velocity_quarter = -U0_M * omega
    energy_quarter = mechanical_energy(quarter, velocity_quarter)
    step = newmark_step_history(20)
    errors = timestep_errors()
    omegas = shear_frequencies()
    shapes = shear_shapes()
    modal = participation()
    static = static_response()
    alpha, beta = rayleigh_coefficients(ZETA, omegas[0], omegas[1])
    geometric = math.sqrt(omegas[0] * omegas[1])
    separated = cqc(MODAL_PEAKS_M, omegas, ZETA)
    close = cqc(CLOSE_PEAKS, CLOSE_OMEGA_RAD_S, ZETA)
    flex = flexible()
    locked = rigid()
    series = synthetic_series()
    reference = oscillator_peaks(series["acceleration_m_per_s2"], series["dt_s"], period, ZETA)
    cycle = plastic_cycle(ratio=0.02)
    central = central_difference_demo()
    duration = significant_duration(series)
    base_peaks = harmonic_base_peaks(1.0)
    three = uniform_shear_frequencies(3)
    return {
        "omega_n_rad_s": omega,
        "period_s": period,
        "frequency_hz": natural_frequency_hz(),
        "critical_damping_n_s_per_m": critical_damping(),
        "damping_n_s_per_m": damping_coefficient(),
        "omega_d_rad_s": omega_d,
        "log_decrement": logarithmic_decrement(),
        "free_quarter_m": quarter,
        "free_half_m": undamped_free(period / 2.0),
        "free_damped_half_cycle_m": damped_value,
        "free_damped_closed_m": damped_closed,
        "damped_half_cycle_s": damped_time,
        "energy_start_j": energy_start,
        "energy_quarter_j": energy_quarter,
        "static_m": FORCE_N / STIFFNESS_N_PER_M,
        "resonance_amp_m": harmonic_amplitude(ratio=1.0),
        "resonance_phase_rad": harmonic_phase(ratio=1.0),
        "half_frequency_amp_m": harmonic_amplitude(ratio=0.5),
        "amplification_resonance": dynamic_amplification(ratio=1.0),
        "exact_half_m": exact_step(period / 2.0),
        "newmark_half_m": step["displacement_m"],
        "newmark_error_4": errors[0],
        "newmark_error_20": errors[1],
        "newmark_error_80": errors[2],
        "omega_1_rad_s": omegas[0],
        "omega_2_rad_s": omegas[1],
        "mode1_ratio": shapes[0][1],
        "mode2_ratio": shapes[1][1],
        "orthogonality_kg": orthogonality(),
        "effective_1_kg": modal["effective_kg"][0],
        "effective_2_kg": modal["effective_kg"][1],
        "effective_sum_kg": modal["total_kg"],
        "gamma_1": modal["gamma"][0],
        "gamma_2": modal["gamma"][1],
        "modal_mass_1_kg": modal_masses()[0],
        "floor_static_m": static["floor_m"],
        "roof_static_m": static["roof_m"],
        "roof_modal_m": static["modal_roof_m"],
        "roof_mode1_m": static["mode1_roof_m"],
        "srss_m": srss(MODAL_PEAKS_M),
        "cqc_separated_m": separated,
        "cqc_close_m": close,
        "cqc_close_rho": correlation(CLOSE_OMEGA_RAD_S[0], CLOSE_OMEGA_RAD_S[1], ZETA),
        "rayleigh_alpha_per_s": alpha,
        "rayleigh_beta_s": beta,
        "rayleigh_zeta_1": rayleigh_ratio(omegas[0], alpha, beta),
        "rayleigh_zeta_2": rayleigh_ratio(omegas[1], alpha, beta),
        "rayleigh_zeta_geometric": rayleigh_ratio(geometric, alpha, beta),
        "diaphragm_ua_m": flex["u_a_m"],
        "diaphragm_ub_m": flex["u_b_m"],
        "diaphragm_rigid_m": locked["u_m"],
        "residual_plastic_m": residual_displacement(),
        "unload_zero_force_m": zero_force_displacement(),
        "hardened_peak_n": cycle["peak_force_n"],
        "pga_m_per_s2": series["pga_m_per_s2"],
        "synthetic_mean_m_per_s2": series["mean_m_per_s2"],
        "synthetic_samples": float(series["samples"]),
        "squared_accel_m2_per_s3": cumulative_squared(series),
        "arias_m_per_s": arias_intensity(series),
        "significant_duration_s": duration["duration_s"],
        "spectrum_sd_m": reference["sd_m"],
        "spectrum_psa_m_per_s2": reference["psa_m_per_s2"],
        "spectrum_sa_m_per_s2": reference["sa_abs_m_per_s2"],
        "half_sine_peak_m_per_s2": half_sine(PULSE_HALF_TIME()),
        "harmonic_base_psa_m_per_s2": base_peaks["psa_m_per_s2"],
        "harmonic_base_sa_m_per_s2": base_peaks["sa_m_per_s2"],
        "plastic_refusal_n": 3000.0,
        "three_omega_1_rad_s": three[0],
        "three_period_1_s": 2.0 * math.pi / three[0],
        "central_stable_peak_m": central["stable_peak_m"],
        "central_unstable_peak_m": central["unstable_peak_m"],
        "central_limit_s": central["limit_s"],
    }


def PULSE_HALF_TIME():
    from academy_dyn.constants import PULSE_S
    return PULSE_S / 2.0
