# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("rigid_n", s["patch_rigid_n"])
print("extension_m", s["bar_extension_m"])
print("A zero residual is algebra, not a site tolerance.")
