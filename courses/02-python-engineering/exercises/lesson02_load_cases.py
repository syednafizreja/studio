# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""One steel tie, six forces. The loop accumulates nothing physical except a count."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

tie = b.worked_tie()
count = 0
peak_MPa = 0.0
for force_kN in b.LOAD_CASES_KN:
    count = count + 1
    stress_pa = b.axial_stress_pa(b.kn_to_n(force_kN), tie["area_m2"])
    stress_MPa = b.pa_to_mpa(stress_pa)
    if stress_MPa > peak_MPa:
        peak_MPa = stress_MPa
    state = "above 30 MPa" if stress_MPa > 30.0 else "at or below 30 MPa"
    print(force_kN, "kN", b.format_number(stress_MPa, 2), "MPa", state)

print("cases", count)
print("peak_MPa", b.format_number(peak_MPa, 2))
base = b.bar_report(b.STEEL_TIE)
doubled = b.bar_report({**b.STEEL_TIE, "force_kN": 50.0})
print("stress at 25 kN", b.format_number(base["stress_mpa"], 2))
print("stress at 50 kN", b.format_number(doubled["stress_mpa"], 2))
