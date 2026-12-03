"""Shear frequencies and mass orthogonality."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import orthogonality, shear_frequencies

first, second = shear_frequencies()
product = orthogonality()
print(f"omega_1 {first:.8f}")
print(f"omega_2 {second:.8f}")
print(f"orthogonality_kg {product:.3e}")
if abs(product) > 1e-9 or not first < second:
    raise SystemExit("modal check failed")
