"""Load and validate the beam configuration.

Scientific inputs live in a JSON file. Source code does not own the span,
the load, or the seed.
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path


class ConfigError(ValueError):
    """A configuration field that cannot enter the experiment."""

    def __init__(self, field: str, message: str) -> None:
        self.field = field
        super().__init__(f"{field}: {message}")


CLASSROOM = {
    "schema": "academy_repro.beam.v1",
    "units": "SI",
    "span_m": 8.0,
    "load_N_per_m": 12000.0,
    "elastic_modulus_Pa": 210_000_000_000.0,
    "second_moment_m4": 0.0002,
    "section_depth_m": 0.3,
    "seed": 14,
    "sample_count": 24,
    "load_log_sigma": 0.05,
    "modulus_log_sigma": 0.03,
}

FIELDS = (
    "schema",
    "units",
    "span_m",
    "load_N_per_m",
    "elastic_modulus_Pa",
    "second_moment_m4",
    "section_depth_m",
    "seed",
    "sample_count",
    "load_log_sigma",
    "modulus_log_sigma",
)


@dataclass(frozen=True)
class BeamConfig:
    schema: str
    units: str
    span_m: float
    load_N_per_m: float
    elastic_modulus_Pa: float
    second_moment_m4: float
    section_depth_m: float
    seed: int
    sample_count: int
    load_log_sigma: float
    modulus_log_sigma: float

    def scientific(self) -> dict:
        """Fields that define the experiment. No path and no clock."""
        data = asdict(self)
        return {key: data[key] for key in FIELDS}


def _finite(field: str, value: object) -> float:
    try:
        number = float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError) as error:
        raise ConfigError(field, "must be a finite number") from error
    if not math.isfinite(number):
        raise ConfigError(field, "must be a finite number")
    return number


def _positive(field: str, value: object) -> float:
    number = _finite(field, value)
    if number <= 0.0:
        raise ConfigError(field, "must be positive")
    return number


def validate(raw: dict) -> BeamConfig:
    """Reject unknown keys, non-SI units, and values that are not the stated unit."""
    if not isinstance(raw, dict):
        raise ConfigError("config", "must be a JSON object")
    unknown = sorted(set(raw) - set(FIELDS))
    if unknown:
        raise ConfigError("config", "unknown fields: " + ", ".join(unknown))
    missing = [key for key in FIELDS if key not in raw]
    if missing:
        raise ConfigError("config", "missing fields: " + ", ".join(missing))
    schema = raw["schema"]
    if schema != "academy_repro.beam.v1":
        raise ConfigError("schema", "must be academy_repro.beam.v1")
    units = raw["units"]
    if units != "SI":
        raise ConfigError(
            "units",
            "must be SI. Convert millimetres, kips, and feet before loading.",
        )
    span = _positive("span_m", raw["span_m"])
    if span > 200.0:
        raise ConfigError(
            "span_m",
            f"{span} m is outside the classroom gate of 200 m. "
            "A value near 8000 was probably entered in millimetres.",
        )
    load = _positive("load_N_per_m", raw["load_N_per_m"])
    if load > 1.0e7:
        raise ConfigError(
            "load_N_per_m",
            "above 1e7 N/m. Check that the load is newtons per metre, not newtons per millimetre.",
        )
    modulus = _positive("elastic_modulus_Pa", raw["elastic_modulus_Pa"])
    if modulus < 1.0e9 or modulus > 1.0e12:
        raise ConfigError(
            "elastic_modulus_Pa",
            f"{modulus} is outside 1e9 to 1e12 Pa. "
            "Steel is near 2.1e11 Pa. A value near 210 was probably entered in GPa.",
        )
    inertia = _positive("second_moment_m4", raw["second_moment_m4"])
    if inertia > 10.0:
        raise ConfigError(
            "second_moment_m4",
            "above 10 m^4. Check that the second moment is in metres to the fourth.",
        )
    depth = _positive("section_depth_m", raw["section_depth_m"])
    if depth > 10.0:
        raise ConfigError(
            "section_depth_m",
            f"{depth} m is outside the classroom gate. A depth in millimetres must be converted.",
        )
    try:
        seed = int(raw["seed"])
    except (TypeError, ValueError) as error:
        raise ConfigError("seed", "must be an integer") from error
    if seed < 0 or isinstance(raw["seed"], bool):
        raise ConfigError("seed", "must be an integer greater than or equal to 0")
    try:
        count = int(raw["sample_count"])
    except (TypeError, ValueError) as error:
        raise ConfigError("sample_count", "must be an integer") from error
    if isinstance(raw["sample_count"], bool) or count < 1 or count > 10000:
        raise ConfigError("sample_count", "must be an integer from 1 to 10000")
    load_sigma = _finite("load_log_sigma", raw["load_log_sigma"])
    modulus_sigma = _finite("modulus_log_sigma", raw["modulus_log_sigma"])
    if load_sigma < 0.0 or load_sigma > 1.0:
        raise ConfigError("load_log_sigma", "must be from 0 to 1")
    if modulus_sigma < 0.0 or modulus_sigma > 1.0:
        raise ConfigError("modulus_log_sigma", "must be from 0 to 1")
    return BeamConfig(
        schema=schema,
        units=units,
        span_m=span,
        load_N_per_m=load,
        elastic_modulus_Pa=modulus,
        second_moment_m4=inertia,
        section_depth_m=depth,
        seed=seed,
        sample_count=count,
        load_log_sigma=load_sigma,
        modulus_log_sigma=modulus_sigma,
    )


def classroom() -> BeamConfig:
    return validate(dict(CLASSROOM))


def load_config(path: Path) -> BeamConfig:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ConfigError("config", f"file not found: {path.name}") from error
    except json.JSONDecodeError as error:
        raise ConfigError("config", f"invalid JSON in {path.name}: {error.msg}") from error
    return validate(raw)


def canonical_json(config: BeamConfig) -> str:
    """Stable text for the experiment identifier. Key order is fixed."""
    return json.dumps(config.scientific(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
