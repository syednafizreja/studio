# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Point-load reactions from moment equilibrium. Standard library only."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

left, right = st.beam_reactions()
print("R_A_kN", left / 1000.0)
print("R_B_kN", right / 1000.0)
force, moment = st.equilibrium_residual_beam()
print("force_residual_N", force)
print("moment_residual_Nm", moment)
if abs(left / 1000.0 - 8.0) > 1e-9 or abs(right / 1000.0 - 4.0) > 1e-9:
    raise SystemExit("The reactions do not match moments about the pins.")
if abs(force) > 1e-9 or abs(moment) > 1e-9:
    raise SystemExit("Equilibrium is not closed.")
print("Upward is positive. A zero residual checks these equations. It does not check a beam in a laboratory.")
