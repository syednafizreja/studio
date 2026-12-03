# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

length = g.distance(g.NODE_A, g.NODE_B)
print("length_m", length)
print("unit", g.unit(g.sub(g.NODE_B, g.NODE_A)))
frame = g.member_frame()
print("local_x", frame[0])
print("local_y", frame[1])
print("local_z", frame[2])
print("Up is +y. The length is geometry, not a force.")
