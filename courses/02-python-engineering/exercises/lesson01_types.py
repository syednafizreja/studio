# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Types, a unit conversion, and the worked steel tie."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

force_kN = 25
length_m = 2.4
width_mm = 20
depth_mm = 40
material = "steel"
over_limit = False

print("type of force_kN", type(force_kN).__name__)
print("type of length_m", type(length_m).__name__)
print("type of material", type(material).__name__)
print("type of over_limit", type(over_limit).__name__)
print("25 kN in N", b.convert_unit(force_kN, "kN", "N"))
print("built-in round of 2.5", round(2.5))
print("course format of 2.5 to 0 digits", b.format_number(2.5, 0))

report = b.bar_report(b.STEEL_TIE)
print("area_mm2", b.format_number(report["area_mm2"], 1))
print("stress_MPa", b.format_number(report["stress_mpa"], 2))
print("strain", b.format_number(report["strain"], 8))
print("elongation_mm", b.format_number(report["elongation_mm"], 3))
print("over the 250 MPa classroom limit", report["stress_mpa"] > 250.0)
