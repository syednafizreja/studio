# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Inspect the classroom table. Empty cells stay empty."""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

rows = pd.read_csv(b.DATA_BARS)
materials = pd.read_csv(b.DATA_MATERIALS)
joined = rows.merge(materials, on="material", how="left")
missing_force = joined.loc[joined["name"] == "T6", "force_kN"]
if not missing_force.isna().all():
    raise SystemExit("T6 gained a force during the join")

valid = rows[
    (rows["width_mm"] > 0)
    & (rows["depth_mm"] > 0)
    & (rows["length_m"] > 0)
    & rows["force_kN"].notna()
    & rows["young_GPa"].notna()
].copy()
valid["area_m2"] = valid["width_mm"] * valid["depth_mm"] / 1.0e6
valid["stress_MPa"] = valid["force_kN"] * 1000.0 / valid["area_m2"] / 1.0e6
grouped = valid.groupby("material", sort=False)["stress_MPa"].mean()
hand = b.mean_stress_by_material(b.study_rows(b.read_bars_csv())["complete"])
if abs(float(grouped["steel"]) - hand["steel"]) > 1e-9:
    raise SystemExit("the grouped mean and the Python mean disagree")

destination = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "samples"
destination.mkdir(parents=True, exist_ok=True)
valid.to_csv(destination / "complete_bars.csv", index=False)
print("rows", len(rows))
print("complete", len(valid))
print("mean_steel", b.format_number(float(grouped["steel"]), 2))
print("T8 modulus still missing", bool(pd.isna(rows.loc[rows["name"] == "T8", "young_GPa"]).all()))
print("wrote", destination / "complete_bars.csv")
