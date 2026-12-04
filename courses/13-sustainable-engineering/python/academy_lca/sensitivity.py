"""One-at-a-time change and a linear break-even distance."""

from __future__ import annotations


def break_even_distance(fixed_left: float, per_km_left: float, fixed_right: float, per_km_right: float) -> float | None:
    """Distance where fixed + rate * distance is equal. None if the rates match."""
    gap = per_km_left - per_km_right
    if gap == 0.0:
        return None
    return (fixed_right - fixed_left) / gap


def one_at_a_time(base: float, perturbed: dict[str, float]) -> list[dict[str, float]]:
    rows = []
    for name, value in perturbed.items():
        rows.append({"name": name, "value": value, "delta": value - base, "ratio": value / base if base else float("inf")})
    return rows
