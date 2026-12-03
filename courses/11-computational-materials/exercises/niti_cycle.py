"""One educational cycle. Generated strains, not a coupon."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_materials.parameters import NiTiParams
from academy_materials.snapshot import loop_area
from academy_materials.superelastic import niti_update


def main() -> None:
    params = NiTiParams()
    strain = [0.03 * math.sin(2.0 * math.pi * i / 240.0) for i in range(241)]
    zed = 0.0
    stress = []
    for value in strain:
        sigma, zed, _tangent = niti_update(value, zed, params)
        stress.append(sigma)
    area = loop_area(strain, stress)
    if area <= 1.0 or abs(zed) >= 0.05:
        raise SystemExit((area, zed))
    print("cycle", area, zed)


if __name__ == "__main__":
    main()
