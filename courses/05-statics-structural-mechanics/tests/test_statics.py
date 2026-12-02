# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Hand values for the teaching beam, truss, and bracket.

ROUND = 1e-9 is a programming tolerance for identities that are exact in
ordinary arithmetic: equilibrium residuals, a 3-4-5 joint, and N L / (A E).
It is not a structural tolerance and not a code check.

Passing this file does not validate the members as a physical structure.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

ROUND = 1e-9


def test_point_load_beam_matches_moment_balance():
    left, right = st.beam_reactions()
    assert left / 1000.0 == pytest.approx(8.0, abs=ROUND)
    assert right / 1000.0 == pytest.approx(4.0, abs=ROUND)
    force, moment = st.equilibrium_residual_beam()
    assert force == pytest.approx(0.0, abs=ROUND)
    assert moment == pytest.approx(0.0, abs=ROUND)
    assert st.shear_point_n(1.0) / 1000.0 == pytest.approx(8.0, abs=ROUND)
    assert st.shear_point_n(3.0) / 1000.0 == pytest.approx(-4.0, abs=ROUND)
    assert st.moment_point_n_m(2.0) / 1000.0 == pytest.approx(16.0, abs=ROUND)
    assert st.moment_point_n_m(4.0) / 1000.0 == pytest.approx(8.0, abs=ROUND)
    assert st.moment_point_n_m(0.0) == pytest.approx(0.0, abs=ROUND)
    assert st.moment_point_n_m(6.0) == pytest.approx(0.0, abs=ROUND)


def test_shear_is_the_slope_of_the_moment():
    moment_left = st.moment_point_n_m(1.0)
    moment_right = st.moment_point_n_m(1.001)
    slope = (moment_right - moment_left) / 0.001
    assert slope == pytest.approx(st.shear_point_n(1.0), abs=1e-6)
    drop = (st.moment_point_n_m(4.001) - st.moment_point_n_m(3.999)) / 0.002
    assert drop == pytest.approx(st.shear_point_n(4.0), abs=1e-4)


def test_uniform_load_and_midspan_symmetry():
    left, right = st.udl_reactions()
    assert left / 1000.0 == pytest.approx(12.0, abs=ROUND)
    assert right == pytest.approx(left, abs=ROUND)
    assert st.moment_udl_n_m(3.0) / 1000.0 == pytest.approx(18.0, abs=ROUND)
    assert st.shear_udl_n(3.0) == pytest.approx(0.0, abs=ROUND)
    mid_left, mid_right = st.beam_reactions(12_000.0, 6.0, 3.0)
    assert mid_left == pytest.approx(6_000.0, abs=ROUND)
    assert mid_right == pytest.approx(6_000.0, abs=ROUND)


def test_truss_joint_and_bracket():
    forces = st.truss()
    assert forces["ay_n"] / 1000.0 == pytest.approx(6.0, abs=ROUND)
    assert forces["by_n"] / 1000.0 == pytest.approx(6.0, abs=ROUND)
    assert forces["ax_n"] == pytest.approx(0.0, abs=ROUND)
    assert forces["rafter_n"] / 1000.0 == pytest.approx(-7.5, abs=ROUND)
    assert forces["chord_n"] / 1000.0 == pytest.approx(4.5, abs=ROUND)
    assert forces["length_m"] == pytest.approx(5.0, abs=ROUND)
    wall = st.bracket()
    assert wall["tie_n"] / 1000.0 == pytest.approx(20.0, abs=ROUND)
    assert wall["boom_n"] / 1000.0 == pytest.approx(-16.0, abs=ROUND)
    assert wall["ay_n"] == pytest.approx(0.0, abs=ROUND)
    assert wall["cy_n"] / 1000.0 == pytest.approx(12.0, abs=ROUND)
    assert wall["ax_n"] + wall["cx_n"] == pytest.approx(0.0, abs=ROUND)


def test_stress_and_deflection_use_the_stated_hypotheses():
    bar = st.axial_bar()
    assert bar["stress_pa"] / 1e6 == pytest.approx(80.0, abs=1e-9)
    assert bar["extension_m"] * 1000.0 == pytest.approx(0.8, abs=1e-9)
    assert st.second_moment_m4() == pytest.approx(1.0 / 30_000.0, abs=1e-15)
    peak = st.moment_point_n_m(2.0)
    top = st.bending_stress_pa(peak, st.DEPTH_M / 2.0)
    assert -top / 1e6 == pytest.approx(48.0, abs=1e-6)
    assert st.bending_stress_pa(peak, 0.0) == pytest.approx(0.0, abs=ROUND)
    shear = st.shear_stress_rectangle_pa(8_000.0)
    assert shear / 1e6 == pytest.approx(1.2, abs=1e-9)
    assert st.deflection_down_m(0.0) == pytest.approx(0.0, abs=1e-12)
    assert st.deflection_down_m(6.0) == pytest.approx(0.0, abs=1e-12)
    assert st.deflection_down_m(2.0) * 1000.0 == pytest.approx(6.4, abs=1e-9)
    assert st.deflection_down_m(4.0) * 1000.0 == pytest.approx(5.6, abs=1e-9)


def test_counts_are_not_solved_indeterminate_structures():
    snap = st.snapshot()
    assert snap["truss_count_balance"] == 0
    assert snap["beam_indeterminacy_bending"] == 2
    assert snap["beam_indeterminacy_planar"] == 3
    assert snap["roller_beam_shortfall"] == 1
    with pytest.raises(ValueError):
        st.beam_reactions(12_000.0, 6.0, 7.0)
    with pytest.raises(ValueError):
        st.axial_bar(area_m2=0.0)


def test_later_mechanics_matches_the_hand_values():
    assert st.lateral_strain() == pytest.approx(-0.00012, abs=ROUND)
    assert st.thermal_extension_m() * 1000.0 == pytest.approx(0.96, abs=1e-9)
    assert st.thermal_fixed_stress_pa() / 1e6 == pytest.approx(-96.0, abs=ROUND)
    assert st.bar_strain_energy_j() == pytest.approx(16.0, abs=ROUND)
    assert st.zero_force_pair_n() == (pytest.approx(0.0, abs=ROUND), pytest.approx(0.0, abs=ROUND))
    assert st.collinear_third_n(4_500.0) == pytest.approx(0.0, abs=ROUND)
    assert st.contraflexure_m() == pytest.approx(3.0, abs=1e-9)
    assert st.pair_moment_n_m(0.0) == pytest.approx(0.0, abs=1e-6)
    assert st.pair_moment_n_m(6.0) == pytest.approx(0.0, abs=1e-6)
    assert st.pair_moment_n_m(3.0) == pytest.approx(0.0, abs=1e-6)
    assert st.cantilever_tip_down_m() * 1000.0 == pytest.approx(4.8, abs=1e-9)
    assert st.deflection_up_m(2.0) == pytest.approx(-st.deflection_down_m(2.0), abs=ROUND)
    assert st.slenderness_ratio() == pytest.approx(400.0, abs=1e-9)
    assert st.euler_load_n(effective_factor=2.0) * 4.0 == pytest.approx(st.euler_load_n(), abs=1e-6)
    top = st.combined_stress_pa(st.DEPTH_M / 2.0) / 1e6
    bottom = st.combined_stress_pa(-st.DEPTH_M / 2.0) / 1e6
    assert top == pytest.approx(-46.0, abs=1e-6)
    assert bottom == pytest.approx(50.0, abs=1e-6)
    assert 16_000.0 / st.section_modulus_m3() / 1e6 == pytest.approx(48.0, abs=1e-6)
    assert st.truss_apex_down_m() * 1000.0 == pytest.approx(0.57, abs=1e-9)
    with pytest.raises(ValueError):
        st.zero_force_pair_n(0.0)


def test_numpy_equilibrium_matches_the_hand_reactions():
    numpy = pytest.importorskip("numpy")
    matrix = numpy.array([[1.0, 1.0], [0.0, 6.0]])
    load = numpy.array([12.0, 24.0])
    left, right = numpy.linalg.solve(matrix, load)
    assert left == pytest.approx(8.0, abs=ROUND)
    assert right == pytest.approx(4.0, abs=ROUND)
