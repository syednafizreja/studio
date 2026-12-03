"""Undamped period, half-cycle displacement, and energy."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import mechanical_energy, natural_period, undamped_free

period = natural_period()
half = undamped_free(period / 2.0)
energy = mechanical_energy(0.01, 0.0)
print(f"period_s {period:.10f}")
print(f"half_m {half:.10f}")
print(f"energy_j {energy:.10f}")
if abs(half + 0.01) > 1e-12 or abs(energy - 50.0) > 1e-9:
    raise SystemExit("undamped check failed")
