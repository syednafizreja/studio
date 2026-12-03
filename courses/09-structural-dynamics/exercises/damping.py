"""Underdamped half-cycle and logarithmic decrement."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import damped_frequency, logarithmic_decrement, underdamped_free

zeta = 0.05
omega_d = damped_frequency(zeta)
half_time = math.pi / omega_d
value = underdamped_free(half_time, zeta=zeta)
print(f"omega_d {omega_d:.10f}")
print(f"decrement {logarithmic_decrement(zeta):.10f}")
print(f"half_m {value:.10f}")
if not -0.009 < value < -0.008:
    raise SystemExit("damped half-cycle is outside the expected band")
