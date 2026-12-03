# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

print("rotated", g.rotate_xy((4.0, 0.0), 90.0))
print("translated", g.add((3.0, 4.0, 0.0), (1.0, 2.0, 0.0)))
print("reflected", g.reflect_x_axis((3.0, 1.0, 0.0)))
print("The homogeneous 1 is not a length.")
