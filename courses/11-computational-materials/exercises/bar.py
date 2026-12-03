"""Classroom bar. Educational script. Not a coupon test."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_materials.elasticity import bar_response


def main() -> None:
    result = bar_response(force_N=10000.0, area_m2=2.0e-4, length_m=2.0, young_modulus_MPa=200000.0)
    if abs(result["stress_MPa"] - 50.0) > 1e-9:
        raise SystemExit(result)
    if abs(result["strain"] - 0.00025) > 1e-12:
        raise SystemExit(result)
    if abs(result["extension_m"] - 0.0005) > 1e-12:
        raise SystemExit(result)
    print("bar 50 MPa 0.00025 0.0005 m")


if __name__ == "__main__":
    main()
