# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""King-post joint equilibrium. Positive member force is tension."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

forces = st.truss()
print("A_y_kN", forces["ay_n"] / 1000.0)
print("B_y_kN", forces["by_n"] / 1000.0)
print("rafter_kN", forces["rafter_n"] / 1000.0)
print("chord_kN", forces["chord_n"] / 1000.0)
if abs(forces["rafter_n"] / 1000.0 + 7.5) > 1e-9:
    raise SystemExit("Each rafter should carry 7.5 kN compression.")
if abs(forces["chord_n"] / 1000.0 - 4.5) > 1e-9:
    raise SystemExit("The bottom chord should carry 4.5 kN tension.")
print("Compression is a negative member force. The printout is not a code check.")
