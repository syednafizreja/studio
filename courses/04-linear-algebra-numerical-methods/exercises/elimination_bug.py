# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Wrong back-substitution sign. The residual is large on purpose.

This file exits 0 so you can read the diagnosis. A large residual is not a pass
of the spring equations. The repair is solutions/elimination_fixed.py.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


def bad_back_substitution(upper, rhs):
    """The sign inside the sum is the bug. It adds a term the algorithm subtracts."""
    n = len(rhs)
    solution = [0.0] * n
    for i in range(n - 1, -1, -1):
        total = rhs[i]
        for j in range(i + 1, n):
            total += upper[i][j] * solution[j]
        solution[i] = total / upper[i][i]
    return solution


def main():
    upper = [[200.0, -100.0], [0.0, 50.0]]
    cleared = [0.0, 10.0]
    wrong = bad_back_substitution(upper, cleared)
    matrix = [[200.0, -100.0], [-100.0, 100.0]]
    missing = la.norm2(la.residual(matrix, wrong, [0.0, 10.0]))
    print("wrong_displacement_m", wrong)
    print("residual_N", missing)
    print("The sign in back substitution is wrong. Do not treat this print as the chain.")
    if missing < 1.0:
        raise SystemExit("The bug is no longer visible. The residual should stay large.")


if __name__ == "__main__":
    main()
