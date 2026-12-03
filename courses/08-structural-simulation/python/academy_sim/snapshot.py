"""Numbers the lesson pages and the JavaScript twin both have to recover."""

import json
from pathlib import Path

from academy_sim.bar import extension, stress
from academy_sim.beam import cantilever_tip, simply_supported_point, solve as solve_beam
from academy_sim.dynamics import circular_frequency, exact_step, newmark, period, teaching_pulse
from academy_sim.material import bilinear_history, newton_cubic
from academy_sim.sections import euler_pinned, second_moment, weak_second_moment
from academy_sim.truss import solve as solve_truss

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"

E_PA = 200.0e9
BAR_A_M2 = 0.0005
BAR_L_M = 2.0
BAR_N_N = 40000.0
BEAM_SPAN_M = 6.0
BEAM_LOAD_N = 12000.0
BEAM_AT_M = 2.0
WIDTH_M = 0.05
DEPTH_M = 0.20
MASS_KG = 1000.0
SPRING_N_PER_M = 1.0e6
STEP_FORCE_N = 1000.0
PULSE_M_PER_S2 = 0.5
PULSE_S = 0.2
YIELD_PA = 250.0e6
HARDENING_RATIO = 0.02
NEWTON_K = 1000.0
NEWTON_C = 1000.0
NEWTON_P = 100.0
FRAME_LOAD_N = 10000.0
FRAME_HEIGHT_M = 3.0
FRAME_SPAN_M = 4.0


def _load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def classroom_truss():
    model = _load("truss.json")
    nodes = [tuple(node) for node in model["nodes_m"]]
    members = [tuple(member) for member in model["members"]]
    applied = [0.0] * (2 * len(nodes))
    applied[5] = -model["apex_load_n"]
    prescribed = {int(key): value for key, value in model["fixed_dofs"].items()}
    displacement, reaction, forces = solve_truss(
        nodes, members, model["area_m2"], model["modulus_pa"], applied, prescribed
    )
    return displacement, reaction, forces


def classroom_beam_mesh():
    """Two Euler elements, with a node under the 12 kN load.

    y is upward. The transverse load is negative.
    """
    inertia = second_moment()
    area = WIDTH_M * DEPTH_M
    nodes = [(0.0, 0.0), (BEAM_AT_M, 0.0), (BEAM_SPAN_M, 0.0)]
    members = [(0, 1), (1, 2)]
    applied = [0.0] * 9
    applied[4] = -BEAM_LOAD_N
    prescribed = {0: 0.0, 1: 0.0, 7: 0.0}
    return solve_beam(nodes, members, E_PA, area, inertia, applied, prescribed)


def portal_frame():
    """Fixed portal. The check is equilibrium of this discrete model.

    The same Euler element is what an OpenSees elasticBeamColumn with a
    Linear transformation is asked to match. A CalculiX B31 model is not
    this frame.
    """
    inertia = second_moment()
    area = WIDTH_M * DEPTH_M
    nodes = [(0.0, 0.0), (0.0, FRAME_HEIGHT_M), (FRAME_SPAN_M, FRAME_HEIGHT_M), (FRAME_SPAN_M, 0.0)]
    members = [(0, 1), (1, 2), (3, 2)]
    applied = [0.0] * 12
    applied[3] = FRAME_LOAD_N
    prescribed = {0: 0.0, 1: 0.0, 2: 0.0, 9: 0.0, 10: 0.0, 11: 0.0}
    return solve_beam(nodes, members, E_PA, area, inertia, applied, prescribed)


def oscillator_histories():
    half = period(SPRING_N_PER_M, MASS_KG) / 2.0
    steps = 20
    dt = half / steps
    history = newmark(MASS_KG, SPRING_N_PER_M, lambda time: STEP_FORCE_N, dt, steps)
    samples = 40
    pulse_dt = PULSE_S / samples
    pulse = newmark(
        MASS_KG,
        SPRING_N_PER_M,
        lambda time: -MASS_KG * teaching_pulse(PULSE_M_PER_S2, PULSE_S, time),
        pulse_dt,
        samples,
    )
    return half, dt, history[-1], pulse_dt, pulse[-1]


def snapshot():
    """Flat floats. The JavaScript twin must recover the same keys."""
    displacement, reaction, forces = classroom_truss()
    beam_u, beam_r = classroom_beam_mesh()
    frame_u, frame_r = portal_frame()
    half, dt, newmark_half, pulse_dt, pulse_end = oscillator_histories()
    strains = [0.0, 0.002, 0.0]
    stresses, tangent = bilinear_history(strains, E_PA, YIELD_PA, HARDENING_RATIO)
    unknown, residuals = newton_cubic(NEWTON_K, NEWTON_C, NEWTON_P)
    inertia = second_moment()
    weak = weak_second_moment()
    return {
        "bar_extension_m": extension(BAR_N_N, BAR_L_M, E_PA, BAR_A_M2),
        "bar_stress_pa": stress(BAR_N_N, BAR_A_M2),
        "bar_reaction_n": -BAR_N_N,
        "truss_rafter_n": forces[0],
        "truss_chord_n": forces[2],
        "truss_apex_m": displacement[5],
        "truss_support_n": reaction[1],
        "beam_left_n": beam_r[1],
        "beam_right_n": beam_r[7],
        "beam_moment_n_m": BEAM_LOAD_N * BEAM_AT_M * (BEAM_SPAN_M - BEAM_AT_M) / BEAM_SPAN_M,
        "beam_down_m": -beam_u[4],
        "beam_closed_down_m": simply_supported_point(BEAM_SPAN_M, BEAM_LOAD_N, BEAM_AT_M, E_PA, inertia),
        "cantilever_down_m": cantilever_tip(2.0, BEAM_LOAD_N, E_PA, inertia),
        "euler_pcr_n": euler_pinned(E_PA, weak, BAR_L_M),
        "omega_rad_s": circular_frequency(SPRING_N_PER_M, MASS_KG),
        "period_s": period(SPRING_N_PER_M, MASS_KG),
        "exact_half_m": exact_step(STEP_FORCE_N, SPRING_N_PER_M, MASS_KG, half),
        "newmark_half_m": newmark_half,
        "newmark_dt_s": dt,
        "pulse_end_m": pulse_end,
        "pulse_dt_s": pulse_dt,
        "yield_strain": YIELD_PA / E_PA,
        "bilinear_peak_pa": stresses[1],
        "bilinear_unload_pa": stresses[2],
        "bilinear_tangent_pa": tangent,
        "newton_u_m": unknown,
        "newton_residual_n": residuals[-1],
        "newton_steps": float(len(residuals)),
        "frame_drift_m": frame_u[3],
        "frame_base_shear_n": frame_r[0] + frame_r[9],
        "hanger_m": extension(BEAM_LOAD_N, BAR_L_M, E_PA, BAR_A_M2),
    }
