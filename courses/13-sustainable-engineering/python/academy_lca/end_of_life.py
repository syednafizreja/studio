"""End-of-life reporting. Module D stays beside A to C."""

from __future__ import annotations

from academy_lca.carbon import module_d, report_split

__all__ = ["module_d", "report_split", "subtraction_differs"]


def subtraction_differs(a_to_c: float, module_d_value: float) -> bool:
    """True when adding the Module D term would change the A-to-C number."""
    return (a_to_c + module_d_value) != a_to_c
