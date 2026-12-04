"""Engineering expectations for the classroom beam.

These checks can fail. A function that merely returns a number would not
satisfy them. Passing them does not validate a built beam.
"""

from __future__ import annotations

from academy_repro.config import BeamConfig
from academy_repro.model import (
    equilibrium_residual_N,
    midspan_deflection_closed_m,
    midspan_deflection_integrated_m,
    moment_N_m,
    shear_N,
)


def invariant_report(config: BeamConfig, panels: int = 800) -> dict:
    length = config.span_m
    load = config.load_N_per_m
    residual = equilibrium_residual_N(length, load)
    end_left = moment_N_m(length, load, 0.0)
    end_right = moment_N_m(length, load, length)
    quarter = moment_N_m(length, load, 0.25 * length)
    mirror = moment_N_m(length, load, 0.75 * length)
    shear_left = shear_N(length, load, 0.0)
    shear_right = shear_N(length, load, length)
    closed = midspan_deflection_closed_m(config)
    integrated = midspan_deflection_integrated_m(config, panels=panels)
    return {
        "vertical_equilibrium_residual_N": residual,
        "moment_at_left_N_m": end_left,
        "moment_at_right_N_m": end_right,
        "quarter_span_moment_difference_N_m": quarter - mirror,
        "shear_sum_N": shear_left + shear_right,
        "closed_deflection_m": closed,
        "integrated_deflection_m": integrated,
        "deflection_gap_m": integrated - closed,
    }
