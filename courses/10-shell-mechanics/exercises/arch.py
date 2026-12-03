"""Two stress-free arches and one Newton correction."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import snapshot
values = snapshot()
print(f"peak {values['arch_peak_n']:.6f}")
print(f"imperfect {values['arch_imperfect_peak_n']:.6f}")
print(f"first {values['first_newton_load_n']:.6f}")
print(f"converged {values['newton_load_n']:.6f}")
if values["arch_peak_n"] <= values["arch_imperfect_peak_n"]:
    raise SystemExit("arch peak did not fall")
if abs(values["newton_load_n"] - 1000.0) > 1e-6:
    raise SystemExit("newton check failed")
