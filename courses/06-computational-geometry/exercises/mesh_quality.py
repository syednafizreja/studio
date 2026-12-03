# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

print("right", g.triangle_metrics((0.0, 0.0), (1.0, 0.0), (0.0, 1.0)))
print("flat", g.triangle_metrics((0.0, 0.0), (2.0, 0.0), (1.0, 0.05)))
print("inverted", g.triangle_metrics((0.0, 0.0), (0.0, 1.0), (1.0, 0.0)))
print("duplicates", g.duplicate_pairs([(0.0, 0.0, 0.0), (0.0, 0.0, 1.0e-12), (1.0, 0.0, 0.0)]))
