"""Choose only among designs that pass the classroom checks."""

from __future__ import annotations


def prefer(records: list[dict]) -> dict | None:
    """Lowest A-to-C among feasible records. An infeasible record cannot win."""
    feasible = [row for row in records if row.get("feasible") is True]
    if not feasible:
        return None
    return min(feasible, key=lambda row: row["a_to_c_kgco2e"])
