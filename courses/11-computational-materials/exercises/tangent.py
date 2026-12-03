"""Four-state tangent check. One small error is not a general proof."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_materials.parameters import NiTiParams
from academy_materials.tangents import max_relative_tangent_error


def main() -> None:
    error = max_relative_tangent_error(NiTiParams())
    if error <= 0.0 or error >= 1e-7:
        raise SystemExit(error)
    if abs(error - 1.8504164817172542e-10) > 1e-24:
        raise SystemExit(error)
    print("tangent", error)


if __name__ == "__main__":
    main()
