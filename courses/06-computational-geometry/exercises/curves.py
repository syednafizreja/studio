# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

print("bezier", g.bezier_quadratic(g.BEZIER, 0.5))
print("bspline", g.bspline_quadratic_segment(g.BEZIER, 0.5))
print("The control point is not required to lie on either curve.")
