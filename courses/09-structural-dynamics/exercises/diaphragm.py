"""Flexible pair against the rigid constraint."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.diaphragm import flexible, rigid

left = flexible()
locked = rigid()
print(f"u_a_m {left['u_a_m']:.8f}")
print(f"u_b_m {left['u_b_m']:.8f}")
print(f"u_rigid_m {locked['u_m']:.8f}")
if abs(left["u_a_m"] - 0.00112) > 1e-12 or abs(left["u_b_m"] - 0.00352) > 1e-12:
    raise SystemExit("flexible diaphragm solution failed")
if abs(locked["u_m"] - 0.0016) > 1e-12:
    raise SystemExit("rigid diaphragm solution failed")
