"""Independent arithmetic checks for the worked classroom numbers."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_opt.beam import carbon_kgco2e, mass_kg, peak_stress_MPa
from academy_opt.classroom import gradient_step, kkt_bound_multiplier, snapshot


def main() -> None:
    values = snapshot()
    if abs(values["stress_MPa"] - peak_stress_MPa(0.12, 0.30)) > 1e-9:
        raise SystemExit("snapshot stress drifted")
    if abs(values["carbon_kgco2e"] - 1.55 * mass_kg(0.12, 0.30)) > 1e-6:
        raise SystemExit("carbon is not mass times 1.55")
    if abs(carbon_kgco2e(0.12, 0.30) - values["carbon_kgco2e"]) > 1e-6:
        raise SystemExit("carbon helper drifted")
    if abs(gradient_step() - values["gradient_step_x"]) > 1e-12:
        raise SystemExit("gradient step drifted")
    if abs(kkt_bound_multiplier() - 2.0) > 1e-12:
        raise SystemExit("multiplier drifted")
    if values["false_safe_count"] < 1 or abs(values["coverage"] - 0.95) < 1e-9:
        raise SystemExit("coverage table was misread")
    if not (values["gp_std_outside_MPa"] > values["gp_std_MPa"] > 0):
        raise SystemExit("outside uncertainty did not grow")
    print(f"checks passed keys {len(values)}")


if __name__ == "__main__":
    main()
