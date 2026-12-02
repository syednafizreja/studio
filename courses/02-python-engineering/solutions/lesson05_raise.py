# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""The repair for lesson05_hidden_zero.py. A bad area is an error, not a stress of zero."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

try:
    print(b.axial_stress_pa(25000.0, 0.0))
except ValueError as error:
    print("refused:", error)
