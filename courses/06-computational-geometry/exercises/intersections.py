# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

t, point = g.line_plane_intersection(g.LINE_ORIGIN, g.LINE_DIRECTION, g.NODE_A, g.FLOOR_NORMAL)
print("t", t)
print("point", point)
try:
    g.line_plane_intersection(g.LINE_ORIGIN, (1.0, 0.0, 0.0), g.NODE_A, g.FLOOR_NORMAL)
except ValueError as error:
    print("parallel", error)
