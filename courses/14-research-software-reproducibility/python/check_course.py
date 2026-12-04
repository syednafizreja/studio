"""Print the classroom snapshot as JSON. The JavaScript twin must agree."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from academy_repro.config import classroom  # noqa: E402
from academy_repro.model import (  # noqa: E402
    equilibrium_residual_N,
    midspan_deflection_closed_m,
    midspan_deflection_integrated_m,
    midspan_moment_N_m,
    midspan_stress_Pa,
    reactions_N,
)
from academy_repro.sampling import iter_samples  # noqa: E402


def snapshot() -> dict:
    config = classroom()
    left, _right = reactions_N(config.span_m, config.load_N_per_m)
    samples = list(iter_samples(config, midspan_deflection_closed_m))
    deflections = [item.midspan_deflection_down_m for item in samples]
    mean = sum(deflections) / len(deflections)
    return {
        "span_m": config.span_m,
        "load_N_per_m": config.load_N_per_m,
        "elastic_modulus_Pa": config.elastic_modulus_Pa,
        "second_moment_m4": config.second_moment_m4,
        "section_depth_m": config.section_depth_m,
        "reaction_N": left,
        "moment_Nm": midspan_moment_N_m(config.span_m, config.load_N_per_m),
        "stress_Pa": midspan_stress_Pa(config),
        "deflection_m": midspan_deflection_closed_m(config),
        "integrated_deflection_m": midspan_deflection_integrated_m(config),
        "seed": config.seed,
        "sample_count": config.sample_count,
        "first_load_N_per_m": samples[0].load_N_per_m,
        "sample_deflection_mean_m": mean,
        "equilibrium_residual_N": equilibrium_residual_N(config.span_m, config.load_N_per_m),
    }


if __name__ == "__main__":
    json.dump(snapshot(), sys.stdout)
    sys.stdout.write("\n")
