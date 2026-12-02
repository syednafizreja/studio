# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Print the values the JavaScript tests compare with this module."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import foundations as f


def main():
    worked = f.worked_joint()
    mini = f.mini_project()
    fx, fy, _ = f.components_2d(10.0, 30.0)
    payload = {
        "tensionA": worked["tension_a"],
        "tensionB": worked["tension_b"],
        "residual": worked["residual_magnitude"],
        "miniA": mini["tension_a"],
        "miniB": mini["tension_b"],
        "miniResidual": mini["residual_magnitude"],
        "magnitude345": f.magnitude((3.0, 4.0, 0.0)),
        "fx30": fx,
        "fy30": fy,
        "kNtoN": f.convert_unit(10.0, "kN", "N"),
        "mmToM": f.convert_unit(2400.0, "mm", "m"),
        "weight50": f.weight_n(50.0),
        "formatA": f.format_force(worked["tension_a"]),
        "formatB": f.format_force(worked["tension_b"]),
    }
    json.dump(payload, sys.stdout)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
