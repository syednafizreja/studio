# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Print the worked tie so a test can compare it with js/barbench.js."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import barbench as b

report = b.worked_tie()
chain = b.two_spring_chain(b.SPRING_K1_N_PER_M, b.SPRING_K2_N_PER_M, b.SPRING_F1_N, b.SPRING_F2_N)
root = b.force_root_n(0.0005, report["length_m"], report["area_m2"], report["young_pa"])
study = b.study_rows(b.read_bars_csv())
means = b.mean_stress_by_material(study["complete"])
governed = b.governing_area_m2(report["force_n"], report["length_m"], report["young_pa"], 250.0e6, 0.0005)
at_25 = b.linear_interpolate(b.TIE_TABLE_FORCE_KN, b.TIE_TABLE_ELONGATION_MM, 25.0)

print("stress_MPa", b.format_number(report["stress_mpa"], 2))
print("elongation_mm", b.format_number(report["elongation_mm"], 3))
print("area_mm2", b.format_number(report["area_mm2"], 1))
print("strain", b.format_number(report["strain"], 8))
print("force_half_kN", b.format_number(root["closed_form_n"] / 1000.0, 3))
print("bisection_kN", b.format_number(root["bisection_n"] / 1000.0, 3))
print("u1_mm", b.format_number(chain["u1_mm"], 3))
print("u2_mm", b.format_number(chain["u2_mm"], 3))
print("condition", b.format_number(b.spring_condition_number(), 2))
print("governed_mm2", b.format_number(governed["area_mm2"], 1))
print("governed_by", governed["governed_by"])
print("mean_steel", b.format_number(means["steel"], 2))
print("table_25_mm", b.format_number(at_25, 3))
print("complete", len(study["complete"]))
print("partial", len(study["partial"]))
print("rejected", len(study["rejected"]))
print("mass_kg", b.format_number(b.mass_kg(report["area_m2"], report["length_m"], 7850.0), 3))
