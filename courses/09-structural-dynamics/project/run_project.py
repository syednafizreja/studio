"""Small Course 09 project. A refused plastic demand is printed and not replaced."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.diaphragm import flexible, rigid
from academy_dyn.hysteresis import residual_displacement
from academy_dyn.integrate import newmark_step_history
from academy_dyn.nonlinear import static_plastic_check
from academy_dyn.sdof import harmonic_amplitude, natural_period

print("synthetic_or_pulse: the modulated CSV is synthetic; the half-sine is a debug pulse; neither is a recorded earthquake")
print(f"period_s {natural_period():.10f}")
print(f"resonance_m {harmonic_amplitude(ratio=1.0):.6f}")
step = newmark_step_history(20)
print(f"newmark_m {step['displacement_m']:.8f}")
print(f"exact_m {step['exact_m']:.8f}")
print(f"residual_m {residual_displacement(0.02):.6f}")
refused = static_plastic_check(8000.0)
print(f"plastic_status {refused['status']}")
print(f"plastic_unbalanced_n {refused['residual_n']}")
print(f"plastic_displacement_m {refused['displacement_m']}")
if refused["displacement_m"] is not None:
    raise SystemExit("refused demand must not grow a displacement")
left = flexible()
print(f"diaphragm_ua_m {left['u_a_m']:.8f}")
print(f"diaphragm_ub_m {left['u_b_m']:.8f}")
print(f"diaphragm_rigid_m {rigid()['u_m']:.8f}")
try:
    from solvers.opensees_models import sdof_frequency, sdof_step

    frequency = sdof_frequency()
    transient = sdof_step()
except ImportError:
    print("OpenSeesPy is not installed. No solver displacement was invented.")
else:
    print(f"opensees_period_s {frequency['period_s']:.10f}")
    print(f"opensees_half_m {transient['displacement_m']:.8f}")
    print(f"opensees_status {transient['status']}")


def _ground(time):
    import math

    return 0.5 * math.sin(2.0 * math.pi * time / 0.2) if time <= 0.2 else 0.0


def check():
    import math

    from academy_dyn.constants import MASS_KG, STIFFNESS_N_PER_M, ZETA
    from academy_dyn.mdof import uniform_shear_frequencies
    from academy_dyn.sdof import natural_period

    print(f"period_s {natural_period():.10f}")
    print(f"zeta {ZETA}")
    print(f"dashpot_n_s_per_m {2.0 * ZETA * math.sqrt(STIFFNESS_N_PER_M * MASS_KG):.6f}")
    from academy_dyn.mdof import modal_damping_ratios, uniform_shear_matrices

    _mass, _damp, _stiff = uniform_shear_matrices(3, dashpot=2.0 * ZETA * math.sqrt(STIFFNESS_N_PER_M * MASS_KG))
    ratios = modal_damping_ratios(_mass, _damp, _stiff)["zeta"]
    print("modal_zeta " + " ".join(f"{value:.6f}" for value in ratios))
    print("story_dashpot_reference_zeta 0.05")
    print("modal_zeta_is_not_all_0.05 1")
    for index, omega in enumerate(uniform_shear_frequencies(3), start=1):
        print(f"closed_omega_{index}_rad_s {omega:.6f}")
    try:
        import openseespy.opensees  # noqa: F401
    except ImportError:
        print("OpenSeesPy is not installed. No solver displacement was invented.")
    else:
        print("openseespy available")
    print("The page does not run OpenSeesPy.")
    return 0


def portfolio(write_plots=False):
    import math

    from academy_dyn.constants import MASS_KG, STIFFNESS_N_PER_M, STOREY_MASS_KG, STOREY_STIFFNESS_N_PER_M, ZETA
    from academy_dyn.history import write_history_csv, write_history_plots
    from academy_dyn.integrate import newmark, newmark_system
    from academy_dyn.mdof import uniform_shear_frequencies, uniform_shear_matrices
    from solvers.opensees_models import (
        sdof_base_excitation,
        sdof_history,
        three_storey_base_excitation,
        three_storey_frequencies,
        three_storey_modes,
    )

    dt = 0.002
    steps = 200

    accel = [_ground(index * dt) for index in range(steps + 1)]
    samples = [-MASS_KG * value for value in accel]
    damping = 2.0 * ZETA * math.sqrt(STIFFNESS_N_PER_M * MASS_KG)
    base = sdof_base_excitation(accel, dt, dashpot=damping)
    solved = sdof_history(samples, dt, dashpot=damping)
    independent = newmark(MASS_KG, STIFFNESS_N_PER_M, lambda time: -MASS_KG * _ground(time), dt, steps, damping=damping)
    gap = max(abs(left - right) for left, right in zip(solved["displacement_m"], independent["displacement"]))
    base_gap = max(abs(left - right) for left, right in zip(base["relative_displacement_m"], solved["displacement_m"]))
    absolute = [rel + acc for rel, acc in zip(base["relative_accel_m_s2"], accel)]
    frequencies = three_storey_frequencies()["omega_rad_s"]
    closed = uniform_shear_frequencies(3)
    storey_c = 2.0 * ZETA * math.sqrt(STOREY_STIFFNESS_N_PER_M * STOREY_MASS_KG)
    building = three_storey_base_excitation(accel, dt, dashpot=storey_c)
    mass, damp, stiff = uniform_shear_matrices(3, dashpot=storey_c)

    def force_at(time):
        scale = -_ground(time)
        return [scale * mass[row][row] for row in range(3)]

    matrix = newmark_system(mass, damp, stiff, force_at, dt, steps)
    mdof_gap = max(
        abs(building["relative_displacement_m"][floor][index] - matrix["displacement"][index][floor])
        for floor in range(3)
        for index in range(steps + 1)
    )
    out = Path(__file__).resolve().parent / "out"
    csv_path = write_history_csv(out / "three_storey.csv", building, accel, dt)
    print("synthetic_ground: sine pulse, 0.5 m/s^2, 0.2 s, not a recorded earthquake")
    print(f"newmark_gap_m {gap:.3e}")
    print(f"omega_1_rad_s {frequencies[0]:.6f}")
    print(f"closed_omega_1_rad_s {closed[0]:.6f}")
    print(f"uniform_excitation_gap_m {base_gap:.3e}")
    print(f"absolute_accel_sample_m_s2 {absolute[25]:.6f}")
    print(f"mdof_newmark_gap_m {mdof_gap:.3e}")
    print(f"csv {csv_path.name}")
    print("relative_displacement: OpenSees nodal displacement under UniformExcitation")
    print("absolute_acceleration = relative acceleration + ground acceleration")
    print("three_storey_mass_kg 1000 on each free floor")
    print("three_storey_stiffness_N_per_m 1000000 in each storey")
    if write_plots:
        for path in write_history_plots(out, building, accel, dt, three_storey_modes()):
            print(f"plot {path.name}")
    if gap > 1.0e-8 or base_gap > 1.0e-8 or mdof_gap > 1.0e-6:
        return 1
    if abs(frequencies[0] - closed[0]) > 1.0e-8:
        return 1
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 1:
        raise SystemExit(0)
    if sys.argv[1] == "--check":
        raise SystemExit(check())
    if sys.argv[1] == "--solve":
        raise SystemExit(portfolio(False))
    if sys.argv[1] == "--all":
        raise SystemExit(portfolio(True))
    print("Use no arguments, or --check, --solve, --all.")
    raise SystemExit(2)
