# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""The same back substitution with the sign restored."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


def main():
    upper = [[200.0, -100.0], [0.0, 50.0]]
    cleared = [0.0, 10.0]
    solution = la.back_substitution(upper, cleared)
    matrix = [[200.0, -100.0], [-100.0, 100.0]]
    missing = la.norm2(la.residual(matrix, solution, [0.0, 10.0]))
    print("displacement_m", solution)
    print("residual_N", missing)
    if abs(solution[0] - 0.1) > 1e-12 or abs(solution[1] - 0.2) > 1e-12:
        raise SystemExit("The repaired displacements are not 0.1 m and 0.2 m.")
    if missing > 1e-12:
        raise SystemExit("The repaired residual is not a numerical zero.")
    print("The sign is now a subtraction. The residual checks these two equations only.")


if __name__ == "__main__":
    main()
