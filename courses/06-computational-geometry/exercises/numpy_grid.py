# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

import numpy as np
xs = np.linspace(0.0, 6.0, 3)
zs = np.linspace(0.0, 4.0, 3)
heights = np.array([[g.grid_height(float(x), float(z)) for z in zs] for x in xs])
print("nodes", heights.size)
print("centre", float(heights[1, 1]))
