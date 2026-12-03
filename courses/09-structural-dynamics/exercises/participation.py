"""Effective modal mass sums to the storey mass that was assembled."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import participation, static_response

modal = participation()
response = static_response()
print(f"effective_sum_kg {modal['total_kg']:.6f}")
gap = response["mode1_roof_m"] - response["roof_m"]
print(f"mode1_gap_m {gap:.8f}")
if abs(modal["total_kg"] - 2000.0) > 1e-6:
    raise SystemExit("effective mass does not sum to 2000 kg")
if not 1e-5 < gap < 1e-4:
    raise SystemExit("mode-1 roof gap is not the small positive correction")
