# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

for name, nu, nv in (("coarse", 4, 3), ("fine", 8, 6)):
    counts = g.mesh_counts(*g.surface_mesh(nu, nv))
    print(name, counts)
print("coarse_gap_m", g.chord_error(2.0))
print("fine_gap_m", g.chord_error(1.0))
print("A smaller gap is geometric. It is not a converged analysis.")
