"""Human-readable report. The scientific text has no clock in it."""

from __future__ import annotations

from academy_repro.config import BeamConfig
from academy_repro.model import (
    midspan_deflection_closed_m,
    midspan_moment_N_m,
    midspan_stress_Pa,
    reactions_N,
)
from academy_repro.provenance import experiment_id


def render_report(config: BeamConfig, mean_deflection_m: float, deflection_std_m: float) -> str:
    left, right = reactions_N(config.span_m, config.load_N_per_m)
    moment = midspan_moment_N_m(config.span_m, config.load_N_per_m)
    stress = midspan_stress_Pa(config)
    deflection = midspan_deflection_closed_m(config)
    identifier = experiment_id(config)
    return f"""# Classroom beam experiment

This report is a teaching record for one simply supported beam. It is not a design calculation and not a validated structure.

## Question

How large are the support reactions, the midspan sagging moment, the extreme-fibre bending stress, and the midspan downward deflection when a uniform load is applied to a linear elastic Euler-Bernoulli beam, and how does a seeded uncertainty on the load and the modulus move that deflection?

## Model

The span is {config.span_m:.6g} m. The uniform load is {config.load_N_per_m:.6g} N/m, positive downward. The elastic modulus is {config.elastic_modulus_Pa:.6g} Pa. The second moment is {config.second_moment_m4:.6g} m^4 and is an input, not b d^3 / 12. The section depth is {config.section_depth_m:.6g} m, and the extreme fibre is at half that depth. Self-weight is omitted. Shear deformation is omitted. Slopes are assumed small.

## Deterministic result

Left reaction {left:.6g} N. Right reaction {right:.6g} N. Midspan moment {moment:.6g} N m. Extreme-fibre stress {stress:.6g} Pa. Midspan deflection {deflection:.6g} m downward, from 5 w L^4 / (384 EI).

## Samples

Seed {config.seed}. Sample count {config.sample_count}. Load log-standard deviation {config.load_log_sigma:.6g}. Modulus log-standard deviation {config.modulus_log_sigma:.6g}. The generator is the documented linear congruential step and Box-Muller, not NumPy. Mean sampled deflection {mean_deflection_m:.6g} m. Sample standard deviation {deflection_std_m:.6g} m. The same seed repeats these samples. A different seed is a different draw from the same model, not a second physical beam.

## Provenance

Experiment identifier `{identifier}`. That identifier is the SHA-256 of the canonical configuration. It does not include the clock. The manifest records file hashes, the Python version, the package version, the seed, and a separate run timestamp. A matching hash identifies bytes. It does not prove the model.

## What another person runs

From the course directory, `python -I` ignores `PYTHONPATH` and does not add the current directory to the path. `python/run_cli.py` inserts its own directory and then runs:

```
python -I python/run_cli.py --config data/beam.json --outdir project/run
```

`project/run_project.py` inserts `python/` and calls the experiment function into a temporary directory. It does not write `project/run`.

## What this bundle does not show

No laboratory measurement. No design code. No finite-element mesh. No claim that a container, a green continuous-integration badge, or a passing test makes the beam a real structure. Reproducibility, verification, and validation are different claims and are separated in the course.
"""
