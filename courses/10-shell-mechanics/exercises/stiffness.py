"""Isotropic C and D."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mechanics import bending_stiffness, membrane_stiffness
d_nm = bending_stiffness()
c_npm = membrane_stiffness()
print(f"D {d_nm:.6f}")
print(f"C {c_npm:.6f}")
print(f"ratio {d_nm / c_npm:.6e}")
if abs(d_nm / c_npm - 1.0e-4 / 12.0) > 1e-12:
    raise SystemExit("stiffness check failed")
