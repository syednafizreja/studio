"""Virgin bilinear step. Not Steel02."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_materials.parameters import PlasticParams
from academy_materials.return_mapping import PlasticState, plastic_update


def main() -> None:
    params = PlasticParams(200000.0, 250.0, 10000.0)
    stress, state, tangent = plastic_update(0.002, PlasticState(), params)
    residual = abs(stress) - (250.0 + 10000.0 * state.accumulated)
    if abs(residual) > 1e-9:
        raise SystemExit(residual)
    trial, trial_state, trial_tangent = plastic_update(0.001, PlasticState(), params)
    if abs(trial - 200.0) > 1e-9 or trial_tangent != 200000.0 or trial_state.plastic_strain != 0.0:
        raise SystemExit((trial, trial_tangent))
    print("plastic", stress, state.plastic_strain, tangent)


if __name__ == "__main__":
    main()
