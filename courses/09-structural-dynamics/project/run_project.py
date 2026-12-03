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
print("project finished: one oscillator, one refusal, no ground-motion suite")
