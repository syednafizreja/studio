"""Closed-cylinder membrane resultants. Not a CalculiX result."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mechanics import cylinder_membrane
vessel = cylinder_membrane()
print(f"hoop {vessel['n_hoop_n_per_m']:.6f}")
print(f"long {vessel['n_long_n_per_m']:.6f}")
print(f"radial {vessel['radial_m']:.6e}")
if abs(vessel["n_hoop_n_per_m"] - 2.0e5) > 1e-6 or abs(vessel["radial_m"] - 2.0e-4) > 1e-12:
    raise SystemExit("membrane check failed")
