# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Hand checks for the beam, the truss, and the bar. Raises if a check fails."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st


def require(name, got, expected, tol=1e-9):
    print(name, got)
    if abs(got - expected) > tol:
        raise SystemExit(f"{name} is {got}, not {expected}.")


def main():
    left, right = st.beam_reactions()
    require("R_A_kN", left / 1000.0, 8.0)
    require("R_B_kN", right / 1000.0, 4.0)
    force, moment = st.equilibrium_residual_beam()
    require("force_residual_N", force, 0.0)
    require("moment_residual_Nm", moment, 0.0)
    require("V_left_kN", st.shear_point_n(1.0) / 1000.0, 8.0)
    require("V_right_kN", st.shear_point_n(3.0) / 1000.0, -4.0)
    require("M_peak_kNm", st.moment_point_n_m(2.0) / 1000.0, 16.0)
    top = -st.bending_stress_pa(st.moment_point_n_m(2.0), st.DEPTH_M / 2.0) / 1e6
    require("top_compression_MPa", top, 48.0, tol=1e-6)
    require("v_mm", st.deflection_down_m(2.0) * 1000.0, 6.4)
    forces = st.truss()
    require("rafter_compression_kN", -forces["rafter_n"] / 1000.0, 7.5)
    require("chord_tension_kN", forces["chord_n"] / 1000.0, 4.5)
    bar = st.axial_bar()
    require("bar_MPa", bar["stress_pa"] / 1e6, 80.0)
    require("bar_mm", bar["extension_m"] * 1000.0, 0.8)
    doubled_left, doubled_right = st.beam_reactions(24_000.0)
    require("doubled_R_A_kN", doubled_left / 1000.0, 16.0)
    require("bar_energy_J", st.bar_strain_energy_j(), 16.0)
    require("apex_mm", st.truss_apex_down_m() * 1000.0, 0.57)
    require("cantilever_tip_mm", st.cantilever_tip_down_m() * 1000.0, 4.8)
    require("slenderness", st.slenderness_ratio(), 400.0)
    print("Linearity doubled the reactions because the equations are linear.")
    print("The Euler load is a separate column. It is not a check that the beam or the boom is safe.")
    print("Limits: small slope, elastic, prismatic, plane pins, ideal Euler hypotheses stated beside that load, not a code check, not a building.")


if __name__ == "__main__":
    main()
