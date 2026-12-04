"""GWP as a sum of quantity times a compatible factor."""

from __future__ import annotations

from academy_lca.factors import Factor
from academy_lca.units import product, signed_product, tonnes_from_kg


def line(quantity: float, quantity_unit: str, factor: Factor) -> float:
    if factor.modules == "D":
        raise ValueError("use module_d() for a beyond-boundary term so it is not added in silence")
    return product(quantity, quantity_unit, factor.value, factor.unit)


def module_d(quantity: float, quantity_unit: str, factor: Factor) -> float:
    if factor.modules != "D":
        raise ValueError("module_d requires a factor whose modules field is D")
    return signed_product(quantity, quantity_unit, factor.value, factor.unit)


def inventory(lines: list[tuple[float, str, Factor]]) -> float:
    """Sum of A-to-C lines. A caller must not pass a Module D factor."""
    return sum(line(quantity, unit, factor) for quantity, unit, factor in lines)


def report_split(a_to_c: float, module_d_value: float) -> dict[str, float]:
    """Keep Module D beside A-C. Their sum is not the reported result."""
    return {
        "a_to_c_kgco2e": a_to_c,
        "module_d_kgco2e": module_d_value,
        "a_to_c_tco2e": tonnes_from_kg(a_to_c),
        "subtracting_d_would_give_kgco2e": a_to_c + module_d_value,
    }
