"""Cylinder curvatures and the edge scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.geometry import cylinder_curvature, edge_zone_m
curve = cylinder_curvature()
zone = edge_zone_m(4.0, 0.01)
print(f"kappa2 {curve['kappa_2_1_per_m']:.6f}")
print(f"mean {curve['mean_1_per_m']:.6f}")
print(f"edge_m {zone:.6f}")
if abs(curve["mean_1_per_m"] + 0.125) > 1e-12 or abs(zone - 0.2) > 1e-12:
    raise SystemExit("curvature check failed")
