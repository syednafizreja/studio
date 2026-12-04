"""Fields an engineer looks for on an EPD, and a declared-unit scale.

This module does not read an EPD file. No product EPD was opened for the capstone.
"""

from __future__ import annotations

from academy_lca.units import finite_positive, per_kg_from_per_tonne

EPD_FIELDS = (
    "product identifier",
    "manufacturer",
    "programme operator",
    "product category rules",
    "declared unit",
    "geography",
    "validity",
    "GWP indicator",
    "modules covered",
    "technical performance",
    "data quality",
)


def scale_declared(value_per_declared: float, quantity_in_declared_units: float) -> float:
    """Impact of a quantity measured in the same declared unit as the factor."""
    return finite_positive("value_per_declared", value_per_declared) * finite_positive(
        "quantity_in_declared_units", quantity_in_declared_units
    )


def kg_factor_from_tonne_factor(kgco2e_per_tonne: float) -> float:
    return per_kg_from_per_tonne(kgco2e_per_tonne)
