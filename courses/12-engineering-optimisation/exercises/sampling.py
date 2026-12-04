"""Factorial count and one Latin hypercube inside the beam box."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_opt.beam import B_MAX_M, B_MIN_M, D_MAX_M, D_MIN_M
from academy_opt.sampling import factorial_corners, latin_hypercube


def main() -> None:
    corners = factorial_corners()
    if len(corners) != 4:
        raise SystemExit(f"factorial {len(corners)}")
    sample = latin_hypercube(8, 3)
    if len(sample) != 8:
        raise SystemExit("hypercube count")
    for breadth, depth in sample:
        if not (B_MIN_M <= breadth <= B_MAX_M and D_MIN_M <= depth <= D_MAX_M):
            raise SystemExit(f"outside box {breadth} {depth}")
    print(f"factorial_count {len(corners)} hypercube {len(sample)}")


if __name__ == "__main__":
    main()
