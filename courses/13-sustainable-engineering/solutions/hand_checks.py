"""Independent arithmetic for the reference steel stress and the replacement count."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_lca.replacement import replacements
from academy_lca.structural import steel_response


def main() -> None:
    weight = 7850.0 * 9.80665 * 0.0045 + 20000.0
    stress = (weight * 36.0 / 8.0) * 0.15 / 1.2e-4 / 1.0e6
    assert abs(stress - steel_response()["stress_MPa"]) < 1e-9
    assert replacements(50, 25) == 1
    print(stress)


if __name__ == "__main__":
    main()
