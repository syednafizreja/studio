"""Residual displacement, hardened peak, and a refused static demand."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.hysteresis import plastic_cycle, residual_displacement
from academy_dyn.nonlinear import static_plastic_check

residual = residual_displacement(0.02)
cycle = plastic_cycle(0.02, ratio=0.02)
refused = static_plastic_check(8000.0)
print(f"residual_m {residual:.6f}")
print(f"hardened_peak_n {cycle['peak_force_n']:.6f}")
print(f"status {refused['status']}")
print(f"unbalanced_n {refused['residual_n']:.1f}")
print(f"displacement {refused['displacement_m']}")
if abs(residual - 0.015) > 1e-12:
    raise SystemExit("residual is not 0.015 m")
if refused["displacement_m"] is not None or refused["residual_n"] != 3000.0:
    raise SystemExit("the 8000 N case must stay refused")
