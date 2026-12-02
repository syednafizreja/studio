# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""The left-hand shear is given the wrong sign on purpose.

This file exits 0 so you can read the diagnosis. The jump is not the load.
The repair is solutions/shear_sign_fixed.py.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st


def bad_shear_left_n():
    """Flips the sign convention on the left of the load and keeps the right side."""
    return -st.shear_point_n(1.0)


def main():
    left = bad_shear_left_n()
    right = st.shear_point_n(3.0)
    jump = left - right
    print("wrong_left_shear_kN", left / 1000.0)
    print("right_shear_kN", right / 1000.0)
    print("jump_kN", jump / 1000.0)
    print("The left shear sign is wrong. A jump of -4 kN is not the 12 kN load.")
    if abs(jump - 12_000.0) < 1.0:
        raise SystemExit("The bug is no longer visible. The jump should not equal the load.")


if __name__ == "__main__":
    main()
