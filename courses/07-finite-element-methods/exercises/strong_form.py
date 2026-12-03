# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

print("extension_m", f.bar_extension_m())
print("strain", f.bar_strain())
print("u(x) = P x / (E A). Up is +y on the beam. The bar axis is +x.")
