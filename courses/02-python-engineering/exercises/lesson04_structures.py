# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""A section tuple, a bar dictionary, a list of cases, and a set of materials."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

section_mm = (20.0, 40.0)
tie = {
    "name": "T1",
    "material": "steel",
    "length_m": 2.4,
    "width_mm": section_mm[0],
    "depth_mm": section_mm[1],
    "force_kN": 25.0,
    "young_GPa": 200.0,
}
materials = {"steel", "aluminium", "timber"}
rows = b.read_bars_csv()
present = {row["material"] for row in rows}
study = b.study_rows(rows)
print("section width_mm", section_mm[0])
print("materials in the table", sorted(present))
print("steel is known", "steel" in materials)
print("complete", len(study["complete"]))
print("partial", [item["name"] for item in study["partial"]])
print("rejected", [item["name"] for item in study["rejected"]])
print("T1 stress_MPa", b.format_number(b.bar_report(tie)["stress_mpa"], 2))
