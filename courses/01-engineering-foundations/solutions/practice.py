# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Solution key for exercises/practice.py. Explanations are in README.md.

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

import foundations as f


def metres_from_mm(length_mm):
    # 1000 mm = 1 m, so divide by 1000. The unit family is length.
    return f.convert_unit(length_mm, "mm", "m")


def newtons_from_kN(force_kN):
    # 1 kN = 1000 N. The unit family is force.
    return f.convert_unit(force_kN, "kN", "N")


def magnitude_kN(x, y, z=0):
    return f.magnitude((x, y, z))


def main():
    length_m = metres_from_mm(3500)
    force_N = newtons_from_kN(2.5)
    size = magnitude_kN(3, 4, 0)
    parts = f.components_2d(10, 30)
    symmetric = f.two_cable_joint(5, 135, 45)
    mini = f.mini_project()
    print("3500 mm =", length_m, "m")
    print("2.5 kN =", force_N, "N")
    print("Magnitude of (3, 4, 0) kN =", size, "kN")
    print("10 kN at 30 degrees: Fx =", parts[0], "kN, Fy =", parts[1], "kN")
    print("Symmetric 5 kN joint: each cable", symmetric["tension_a"], "kN")
    print("Mini project cable A:", mini["tension_a"], "kN")
    print("Mini project cable B:", mini["tension_b"], "kN")
    print("Mini project residual:", mini["residual_magnitude"], "kN")
    if abs(length_m - 3.5) > 1e-12:
        raise SystemExit("length conversion failed")
    if abs(force_N - 2500) > 1e-12:
        raise SystemExit("force conversion failed")
    if abs(size - 5) > 1e-12:
        raise SystemExit("magnitude failed")
    if mini["residual_magnitude"] > 1e-9:
        raise SystemExit("mini project does not balance")


if __name__ == "__main__":
    main()
