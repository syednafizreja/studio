# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Partial derivatives of the cantilever tip and of the rectangular second moment."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

delta = maths.tip_displacement()
print("tip m", delta)
print("hand fraction 1/750", 1.0 / 750.0)
print("d(tip)/dL", maths.tip_partial_length())
print("3 * tip / L", 3.0 * delta / maths.TIP_LENGTH_M)
print("I", maths.second_moment())
print("dI/db holding h", maths.partial_breadth())
print("dI/dh holding b", maths.partial_depth())
grad = maths.section_gradient()
print("directional at 0 rad", maths.directional_derivative(grad, 0.0))
print("A partial holds every other argument fixed. That is the definition, not a picture.")
