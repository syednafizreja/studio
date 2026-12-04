"""Unit-interval map for the beam box."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_opt.design_space import from_unit_square, to_unit_square


def main() -> None:
    unit = to_unit_square(0.12, 0.30)
    if abs(unit[0] - 0.25) > 1e-12:
        raise SystemExit(f"breadth unit {unit[0]}")
    restored = from_unit_square(unit[0], unit[1])
    if abs(restored[0] - 0.12) > 1e-12 or abs(restored[1] - 0.30) > 1e-12:
        raise SystemExit(f"inverse failed {restored}")
    print(f"scaled_b {unit[0]:.6f} scaled_d {unit[1]:.6f}")


if __name__ == "__main__":
    main()
