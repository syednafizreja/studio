# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Read the classroom table and classify rows. Writing the result file is the next step."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

rows = b.read_bars_csv()
study = b.study_rows(rows)
print("rows", len(rows))
print("complete", [item["name"] for item in study["complete"]])
print("partial", [(item["name"], item["missing"]) for item in study["partial"]])
print("rejected", [(item["name"], item["reasons"]) for item in study["rejected"]])
print("The result CSV is not written by this starter.")
