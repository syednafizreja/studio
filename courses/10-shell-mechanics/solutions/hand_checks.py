"""Hand checks gathered for the assessment."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import snapshot
values = snapshot()
print(f"mean {values['cyl_mean_1_per_m']:.6f}")
print(f"hoop {values['hoop_n_per_m']:.1f}")
print(f"tip {values['cantilever_tip_m']:.6f}")
print(f"target {values['scordelis_target']:.4f}")
if abs(values["hoop_n_per_m"] - 200000.0) > 1e-6:
    raise SystemExit("hand check failed")
