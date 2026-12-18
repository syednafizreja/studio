"""Hand checks for the classroom oscillator. A snapshot key is not the source of the expected value."""

import math
import os
from pathlib import Path

import pytest

from academy_dyn.combine import correlation, cqc, srss
from academy_dyn.constants import FORCE_N, MASS_KG, STIFFNESS_N_PER_M, ZETA
from academy_dyn.diaphragm import flexible, rigid
from academy_dyn.ground import checksum, series_matches_csv, synthetic_series
from academy_dyn.hysteresis import residual_displacement, zero_force_displacement
from academy_dyn.integrate import central_difference_demo, newmark_step_history, timestep_errors
from academy_dyn.mdof import orthogonality, participation, shear_frequencies, static_response, uniform_shear_frequencies
from academy_dyn.nonlinear import static_plastic_check
from academy_dyn.sdof import (
    circular_frequency,
    dynamic_amplification,
    harmonic_amplitude,
    harmonic_base_peaks,
    harmonic_phase,
    logarithmic_decrement,
    natural_period,
    underdamped_free,
)
from academy_dyn.snapshot import snapshot

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic_modulated.csv"


def test_undamped_period_and_half_cycle():
    omega = math.sqrt(STIFFNESS_N_PER_M / MASS_KG)
    period = 2.0 * math.pi / omega
    assert circular_frequency() == pytest.approx(omega)
    assert natural_period() == pytest.approx(period)
    assert math.cos(omega * period / 2.0) == pytest.approx(-1.0)
    assert snapshot()["free_half_m"] == pytest.approx(-0.01)


def test_damped_half_cycle_matches_the_decay_envelope():
    omega = math.sqrt(STIFFNESS_N_PER_M / MASS_KG)
    omega_d = omega * math.sqrt(1.0 - ZETA * ZETA)
    time = math.pi / omega_d
    expected = -0.01 * math.exp(-ZETA * omega * time)
    assert underdamped_free(time) == pytest.approx(expected)
    assert logarithmic_decrement() == pytest.approx(2.0 * math.pi * ZETA / math.sqrt(1.0 - ZETA * ZETA))


def test_resonance_amplitude_phase_and_base_peaks():
    assert harmonic_amplitude(FORCE_N, 1.0, ZETA, STIFFNESS_N_PER_M) == pytest.approx(0.01)
    assert harmonic_phase(1.0, ZETA) == pytest.approx(math.pi / 2.0)
    assert dynamic_amplification(1.0, ZETA) == pytest.approx(10.0)
    peaks = harmonic_base_peaks(1.0, ZETA)
    assert peaks["psa_m_per_s2"] == pytest.approx(10.0)
    assert peaks["sa_m_per_s2"] == pytest.approx(math.sqrt(101.0))
    assert peaks["sa_m_per_s2"] != pytest.approx(peaks["psa_m_per_s2"])


def test_newmark_approaches_the_step_solution_as_the_step_shrinks():
    exact = (FORCE_N / STIFFNESS_N_PER_M) * 2.0
    coarse = newmark_step_history(4)
    fine = newmark_step_history(80)
    assert exact == pytest.approx(0.002)
    assert abs(fine["displacement_m"] - exact) < abs(coarse["displacement_m"] - exact)
    errors = timestep_errors()
    assert errors[0] > errors[1] > errors[2]


def test_central_difference_limit_is_visible():
    demo = central_difference_demo()
    assert demo["stable_dt_s"] < demo["limit_s"] < demo["unstable_dt_s"]
    assert demo["stable_peak_m"] == pytest.approx(0.01, rel=1e-6)
    assert demo["unstable_peak_m"] > 1.0


def test_two_storey_static_and_modal_sum():
    response = static_response()
    assert response["floor_m"] == pytest.approx(0.002)
    assert response["roof_m"] == pytest.approx(0.003)
    assert response["modal_roof_m"] == pytest.approx(0.003)
    # Equal storey forces nearly match mode 1, so the roof gap is small and mode 1 is slightly high.
    gap = response["mode1_roof_m"] - response["roof_m"]
    assert 1.0e-5 < gap < 1.0e-4


def test_modes_are_orthogonal_and_the_effective_mass_sums():
    assert abs(orthogonality()) < 1.0e-9
    modal = participation()
    assert sum(modal["effective_kg"]) == pytest.approx(2000.0)
    first, second = shear_frequencies()
    assert first < second


def test_three_storey_formula_matches_scipy():
    scipy_linalg = pytest.importorskip("scipy.linalg")
    import numpy as np

    stiffness = 1.0e6
    mass = 1000.0
    matrix = stiffness * np.array([[2.0, -1.0, 0.0], [-1.0, 2.0, -1.0], [0.0, -1.0, 1.0]])
    values = scipy_linalg.eigh(matrix, mass * np.eye(3), eigvals_only=True)
    formula = uniform_shear_frequencies(3, mass, stiffness)
    assert np.sqrt(values) == pytest.approx(formula)


def test_srss_and_cqc():
    assert srss((0.012, 0.004)) == pytest.approx(math.sqrt(0.012**2 + 0.004**2))
    assert correlation(10.0, 10.0, 0.05) == pytest.approx(1.0)
    close = cqc((1.0, 1.0), (10.0, 10.5), 0.05)
    assert close > srss((1.0, 1.0))
    assert close < 2.0


def test_rayleigh_hits_the_two_chosen_frequencies_only():
    from academy_dyn.mdof import rayleigh_coefficients, rayleigh_ratio

    omega = shear_frequencies()
    alpha, beta = rayleigh_coefficients(0.05, omega[0], omega[1])
    assert rayleigh_ratio(omega[0], alpha, beta) == pytest.approx(0.05)
    assert rayleigh_ratio(omega[1], alpha, beta) == pytest.approx(0.05)
    midpoint = math.sqrt(omega[0] * omega[1])
    gap = abs(rayleigh_ratio(midpoint, alpha, beta) - 0.05)
    assert gap > 1.0e-3
    assert gap < 0.02


def test_diaphragm_hand_arithmetic():
    solved = flexible()
    determinant = 1.05e6 * 3.0e5 - (5.0e4) ** 2
    assert solved["u_a_m"] == pytest.approx(3.5e8 / determinant)
    assert solved["u_b_m"] == pytest.approx(1.1e9 / determinant)
    assert rigid()["u_m"] == pytest.approx(0.0016)
    assert solved["u_b_m"] > rigid()["u_m"] > solved["u_a_m"]


def test_perfectly_plastic_residual_and_refusal():
    assert residual_displacement(0.02) == pytest.approx(0.015)
    assert zero_force_displacement() == pytest.approx(0.015, abs=1e-6)
    refused = static_plastic_check(8000.0)
    assert refused["status"] == "refused"
    assert refused["displacement_m"] is None
    assert refused["residual_n"] == pytest.approx(3000.0)


def test_synthetic_motion_is_not_a_record_and_matches_its_file():
    series = synthetic_series()
    assert series["kind"] == "synthetic"
    assert series["pga_m_per_s2"] == pytest.approx(1.0)
    assert abs(series["mean_m_per_s2"]) < 1.0e-12
    file_text = DATA.read_text(encoding="utf-8")
    assert series_matches_csv(file_text, series)
    provenance = (ROOT / "data" / "PROVENANCE.md").read_text(encoding="utf-8")
    assert checksum(file_text) in provenance
    assert "not a recorded" in provenance
    values = snapshot()
    assert values["spectrum_psa_m_per_s2"] != pytest.approx(values["spectrum_sa_m_per_s2"])


def test_opensees_matches_where_the_formulation_is_the_same():
    if os.environ.get("REQUIRE_SOLVERS") == "1":
        import openseespy  # noqa: F401
    else:
        pytest.importorskip("openseespy")
    from solvers.opensees_models import diaphragm_static, sdof_frequency, sdof_step, shear_frequencies_opensees

    assert sdof_frequency()["period_s"] == pytest.approx(natural_period(), rel=1e-8)
    assert sdof_step()["displacement_m"] == pytest.approx(0.002, abs=1e-5)
    found = shear_frequencies_opensees()
    expected = shear_frequencies()
    assert found["omega_rad_s"] == pytest.approx(expected, rel=1e-6)
    solved = diaphragm_static()
    assert solved["u_a_m"] == pytest.approx(flexible()["u_a_m"], rel=1e-6)
    assert solved["u_b_m"] == pytest.approx(flexible()["u_b_m"], rel=1e-6)
    assert solved["status"] == 0
