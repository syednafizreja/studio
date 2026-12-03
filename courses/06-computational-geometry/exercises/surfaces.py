# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

print("cylinder", g.cylinder_fundamentals(g.CYLINDER_RADIUS_M))
print("sphere", g.sphere_curvature(g.SPHERE_RADIUS_M))
print("hypar", g.hypar_crown())
print("H = (k1 + k2) / 2 in this course.")
