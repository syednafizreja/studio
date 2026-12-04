"""Names for uncertainty, and a gate that refuses a small-sample calibration claim."""

from __future__ import annotations

from academy_opt.classroom import accepts_classroom_calibration

KINDS = (
    "aleatory variability",
    "epistemic uncertainty",
    "parameter uncertainty",
    "measurement error",
    "model-form uncertainty",
    "numerical error",
)


def kind_names() -> tuple[str, ...]:
    return KINDS


def calibration_claim_allowed(empirical_coverage: float, claimed: float, samples: int) -> bool:
    return accepts_classroom_calibration(empirical_coverage, claimed, samples)
