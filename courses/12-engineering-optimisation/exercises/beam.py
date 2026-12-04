"""Reference beam identities. The page does not run this file."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_opt.beam import carbon_kgco2e, closed_form_stress_Pa, peak_stress_Pa, response


def main() -> None:
    item = response(0.12, 0.30)
    gap = abs(closed_form_stress_Pa(0.12, 0.30) - peak_stress_Pa(0.12, 0.30))
    if gap > 1e-6:
        raise SystemExit(f"stress forms disagree by {gap}")
    if abs(item["carbon_kgco2e"] - carbon_kgco2e(0.12, 0.30)) > 1e-9:
        raise SystemExit("carbon helper disagreed")
    if not item["stress_feasible"] or not item["deflection_feasible"]:
        raise SystemExit("reference section should pass the classroom limits")
    print(f"stress_MPa {item['stress_MPa']:.6f} carbon_kgco2e {item['carbon_kgco2e']:.4f}")


if __name__ == "__main__":
    main()
