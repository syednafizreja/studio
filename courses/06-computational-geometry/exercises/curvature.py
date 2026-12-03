# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

print("circle_kappa", g.circle_curvature(g.CIRCLE_RADIUS_M))
print("parabola_kappa", g.parabola_crown_curvature(g.ARCH_SPAN_M, g.ARCH_RISE_M))
print("arch_radius", g.circular_arch_radius(g.ARCH_SPAN_M, g.ARCH_RISE_M))
