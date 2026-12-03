# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

for rise in (1.0, 2.0, 3.0):
    print("rise_m", rise, "radius_m", g.circular_arch_radius(8.0, rise))
print("grid_centre_y_m", g.grid_height(3.0, 2.0))
