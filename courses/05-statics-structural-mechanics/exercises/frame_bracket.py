# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Wall bracket. The tie is a two-force member."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

wall = st.bracket()
print("tie_kN", wall["tie_n"] / 1000.0)
print("boom_kN", wall["boom_n"] / 1000.0)
print("A_x_kN", wall["ax_n"] / 1000.0)
print("C_y_kN", wall["cy_n"] / 1000.0)
if abs(wall["tie_n"] / 1000.0 - 20.0) > 1e-9:
    raise SystemExit("The tie tension is 20 kN.")
if abs(wall["boom_n"] / 1000.0 + 16.0) > 1e-9:
    raise SystemExit("The boom compression is 16 kN.")
if abs(wall["ax_n"] + wall["cx_n"]) > 1e-9 or abs(wall["ay_n"] + wall["cy_n"] - 12_000.0) > 1e-6:
    raise SystemExit("The wall reactions do not balance the 12 kN load.")
print("Member force is positive in tension. The bracket is a teaching model, not a connection design.")
