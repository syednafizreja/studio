# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Three-digit chopping and a literal zero pivot."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


naive, pivoted = la.chopped_elimination()
print("naive", naive)
print("pivoted", pivoted)
if naive[0] != 0.0 or pivoted[0] != 1.0:
    raise SystemExit("The chopped pivot example did not lose, then keep, the first unknown.")
failed, solved = la.zero_pivot_case()
print("zero_pivot_failed", failed)
print("after_swap", solved)
if failed != 1.0 or abs(solved[0] - 1.0) > 1e-12:
    raise SystemExit("The zero pivot was not refused and then swapped.")
print("Partial pivoting is a row exchange. It is not a cure for an ill-conditioned matrix.")
