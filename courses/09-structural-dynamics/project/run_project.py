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


def portfolio(argv):
    import math
    from academy_dyn.constants import MASS_KG, STIFFNESS_N_PER_M
    from academy_dyn.integrate import newmark
    from academy_dyn.mdof import uniform_shear_frequencies
    from solvers.opensees_models import sdof_base_excitation, sdof_history, three_storey_frequencies

    dt = 0.002
    steps = 150

    def ground(time):
        return 0.5 * math.sin(2.0 * math.pi * time / 0.2) if time <= 0.2 else 0.0

    accel = [ground(index * dt) for index in range(steps + 1)]
    samples = [-MASS_KG * value for value in accel]
    damping = 2.0 * 0.05 * math.sqrt(STIFFNESS_N_PER_M * MASS_KG)
    base = sdof_base_excitation(accel, dt, dashpot=damping)
    solved = sdof_history(samples, dt, dashpot=damping)
    independent = newmark(MASS_KG, STIFFNESS_N_PER_M, lambda time: -MASS_KG * ground(time), dt, steps, damping=damping)
    gap = max(abs(left - right) for left, right in zip(solved["displacement_m"], independent["displacement"]))
    base_gap = max(abs(left - right) for left, right in zip(base["relative_displacement_m"], solved["displacement_m"]))
    absolute = [rel + acc for rel, acc in zip(base["relative_accel_m_s2"], accel)]
    frequencies = three_storey_frequencies()["omega_rad_s"]
    closed = uniform_shear_frequencies(3)
    print("synthetic_ground: sine pulse, 0.5 m/s^2, 0.2 s, not a recorded earthquake")
    print(f"newmark_gap_m {gap:.3e}")
    print(f"omega_1_rad_s {frequencies[0]:.6f}")
    print(f"closed_omega_1_rad_s {closed[0]:.6f}")
    print(f"uniform_excitation_gap_m {base_gap:.3e}")
    print(f"absolute_accel_sample_m_s2 {absolute[20]:.6f}")
    print("relative_displacement: OpenSees nodal displacement under UniformExcitation")
    print("absolute_acceleration = relative acceleration + ground acceleration")
    if gap > 1.0e-8 or base_gap > 1.0e-8:
        return 1
    if abs(frequencies[0] - closed[0]) > 1.0e-8:
        return 1
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 1:
        raise SystemExit(0)
    if sys.argv[1] in ("--solve", "--all", "--check"):
        raise SystemExit(portfolio(sys.argv))
    print("Use no arguments, or --check, --solve, --all.")
    raise SystemExit(2)
