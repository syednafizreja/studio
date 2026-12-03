"""Tripod and cable equilibrium."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.network import classroom_cable, classroom_tripod
tripod = classroom_tripod()
cable = classroom_cable()
print(f"tripod_z {tripod['z_m']:.6f}")
print(f"tripod_residual {tripod['residual_n']:.3e}")
print(f"cable_z {cable['left_z_m']:.6f}")
print(f"cable_residual {cable['residual_n']:.3e}")
if abs(tripod["z_m"] - 1.0) > 1e-9 or abs(cable["left_z_m"] + 0.5) > 1e-9:
    raise SystemExit("network check failed")
