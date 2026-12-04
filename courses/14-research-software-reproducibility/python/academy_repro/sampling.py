"""Seeded samples for the beam inputs.

The generator is the Numerical Recipes linear congruential step

    next = (1664525 * state + 1013904223) mod 2^32

followed by Box-Muller. It is not numpy.random and not random.Random.
The same integers are implemented in js/repro.js so the lesson page can
show the same first draw. The page still does not run this module.

A factor is exp(sigma * z). It stays positive. sigma is a log-standard
deviation, not a coefficient of variation. A seed repeats the sequence.
A seed does not make the physical load certain, and it does not validate
the beam.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from academy_repro.config import BeamConfig


def lcg(state: int) -> int:
    return (1664525 * int(state) + 1013904223) & 0xFFFFFFFF


def _unit(state: int) -> tuple[int, float]:
    state = lcg(state)
    return state, (state + 0.5) / 4294967296.0


def standard_normal(state: int) -> tuple[int, float]:
    state, u1 = _unit(state)
    state, u2 = _unit(state)
    draw = math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)
    return state, draw


@dataclass(frozen=True)
class Sample:
    index: int
    load_factor: float
    modulus_factor: float
    load_N_per_m: float
    elastic_modulus_Pa: float
    midspan_deflection_down_m: float


def iter_samples(config: BeamConfig, deflection):
    """Yield samples. `deflection` is a function of a BeamConfig."""
    state = int(config.seed)
    for index in range(config.sample_count):
        state, z_load = standard_normal(state)
        state, z_modulus = standard_normal(state)
        load_factor = math.exp(config.load_log_sigma * z_load)
        modulus_factor = math.exp(config.modulus_log_sigma * z_modulus)
        varied = BeamConfig(
            schema=config.schema,
            units=config.units,
            span_m=config.span_m,
            load_N_per_m=config.load_N_per_m * load_factor,
            elastic_modulus_Pa=config.elastic_modulus_Pa * modulus_factor,
            second_moment_m4=config.second_moment_m4,
            section_depth_m=config.section_depth_m,
            seed=config.seed,
            sample_count=config.sample_count,
            load_log_sigma=config.load_log_sigma,
            modulus_log_sigma=config.modulus_log_sigma,
        )
        yield Sample(
            index=index,
            load_factor=load_factor,
            modulus_factor=modulus_factor,
            load_N_per_m=varied.load_N_per_m,
            elastic_modulus_Pa=varied.elastic_modulus_Pa,
            midspan_deflection_down_m=deflection(varied),
        )
