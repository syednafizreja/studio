"""Worked numbers a student can recompute. Not a certificate."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_materials.snapshot import snapshot


def main() -> None:
    values = snapshot()
    expected = {
        "bar_stress_MPa": 50.0,
        "forward_tangent_MPa": 1133.6032388663969,
        "flag_gap_MPa": 270.0,
        "flag_initial_reverse_MPa": 110.0,
        "newton_iterations": 4.0,
        "ci_misses_recovered": 2.0,
        "ci_misses_true": 3.0,
    }
    for key, target in expected.items():
        if abs(values[key] - target) > 1e-9:
            raise SystemExit((key, values[key], target))
    if values["increment_dissipation_MJ_per_m3"] >= -0.1:
        raise SystemExit(values["increment_dissipation_MJ_per_m3"])
    print("hand checks", len(values))


if __name__ == "__main__":
    main()
