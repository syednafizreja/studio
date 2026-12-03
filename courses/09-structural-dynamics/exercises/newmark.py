"""Average acceleration approaches 0.002 m. Central difference has a limit."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.integrate import central_difference_demo, newmark_step_history, timestep_errors

result = newmark_step_history(20)
errors = timestep_errors()
demo = central_difference_demo()
print(f"newmark_m {result['displacement_m']:.8f}")
print(f"exact_m {result['exact_m']:.8f}")
print(f"errors {errors[0]:.3e} {errors[1]:.3e} {errors[2]:.3e}")
print(f"central_limit_s {demo['limit_s']:.6f}")
if abs(result["exact_m"] - 0.002) > 1e-12:
    raise SystemExit("exact half-period displacement is not 0.002 m")
if not errors[0] > errors[1] > errors[2]:
    raise SystemExit("time-step error did not fall")
if demo["stable_peak_m"] > 0.02 or demo["unstable_peak_m"] < 1.0:
    raise SystemExit("central-difference stability demo failed")
