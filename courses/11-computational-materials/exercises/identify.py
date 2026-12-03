"""Recover one threshold from noiseless synthetic stresses. Not an experiment."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_materials.identification import monotonic_forward, parameter_sensitivity, recover_sigma_ms
from academy_materials.parameters import NiTiParams
from academy_materials.superelastic import stress_history


def main() -> None:
    params = NiTiParams()
    strain = monotonic_forward()
    stress, _fractions, _tangents = stress_history(strain, params)
    found = recover_sigma_ms(strain, stress, params)
    if abs(found - 380.0) > 1e-6:
        raise SystemExit(found)
    scores = parameter_sensitivity(strain, params)
    if scores["sigma_As"] != 0.0 or scores["sigma_Af"] != 0.0:
        raise SystemExit(scores)
    print("sigma_Ms", found)


if __name__ == "__main__":
    main()
