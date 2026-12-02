# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""A local function with a docstring, a type hint, and a return value."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b


def tip_force_kN(mass_kg: float, g_m_s2: float = 9.81) -> float:
    """Weight of a mass, returned in kilonewtons.

    g_m_s2 is the gravitational acceleration. The default is the course value 9.81.
    The name does not stop a caller from passing a number in the wrong unit.
    """
    weight_N = mass_kg * g_m_s2
    return weight_N / 1000.0


force_3_4 = (3.0, 4.0)
print("weight of 50 kg in kN", b.format_number(tip_force_kN(50.0), 3))
print("magnitude of (3, 4) kN", b.format_number(b.vector_magnitude(force_3_4), 1))
print("tie elongation_mm", b.format_number(b.worked_tie()["elongation_mm"], 3))
