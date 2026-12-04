"""Unit checks for the teaching inventory. This is not a general unit library."""

from __future__ import annotations

import math

from academy_lca.errors import UnitError

_PAIRS = {
    ("kg", "kgCO2e/kg"): "kgCO2e",
    ("m3", "kgCO2e/m3"): "kgCO2e",
    ("kg*km", "kgCO2e/(kg*km)"): "kgCO2e",
}


def finite_non_negative(name: str, value: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as error:
        raise UnitError(f"{name} must be a finite non-negative number") from error
    if not math.isfinite(number) or number < 0.0:
        raise UnitError(f"{name} must be a finite non-negative number")
    return number


def finite_positive(name: str, value: float) -> float:
    number = finite_non_negative(name, value)
    if number <= 0.0:
        raise UnitError(f"{name} must be greater than zero")
    return number


def _pair(quantity_unit: str, factor_unit: str) -> None:
    if (quantity_unit, factor_unit) not in _PAIRS:
        raise UnitError(f"cannot multiply {quantity_unit} by {factor_unit}")


def _finite(name: str, value: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as error:
        raise UnitError(f"{name} must be a finite number") from error
    if not math.isfinite(number):
        raise UnitError(f"{name} must be a finite number")
    return number


def product(quantity: float, quantity_unit: str, factor: float, factor_unit: str) -> float:
    """Return quantity times factor when the units make kgCO2e.

    Both arguments must be finite and non-negative. A Module D credit is negative
    and must use signed_product so it cannot enter an A-to-C sum by accident.
    """
    _pair(quantity_unit, factor_unit)
    return finite_non_negative("quantity", quantity) * finite_non_negative("factor", factor)


def signed_product(quantity: float, quantity_unit: str, factor: float, factor_unit: str) -> float:
    """Quantity stays non-negative. The factor may be a negative Module D credit."""
    _pair(quantity_unit, factor_unit)
    return finite_non_negative("quantity", quantity) * _finite("factor", factor)


def tonnes_from_kg(kgco2e: float) -> float:
    return finite_non_negative("kgco2e", kgco2e) / 1000.0


def per_kg_from_per_tonne(kgco2e_per_tonne: float) -> float:
    """1 t = 1000 kg, so a per-tonne factor is divided by 1000."""
    return finite_non_negative("kgco2e_per_tonne", kgco2e_per_tonne) / 1000.0


def per_m3_from_per_kg(kgco2e_per_kg: float, density_kg_per_m3: float) -> float:
    return finite_non_negative("kgco2e_per_kg", kgco2e_per_kg) * finite_positive(
        "density_kg_per_m3", density_kg_per_m3
    )
