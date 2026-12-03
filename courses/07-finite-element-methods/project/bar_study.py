# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Write the teaching report for the bar and the beam."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem

root = Path(__file__).resolve().parent
report = {
    "note": "Teaching bar and beam. Not a building, not a shell, and not a code check.",
    "checklist": list(fem.checklist()),
    "snapshot": fem.snapshot(),
}
(root / "bar_report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print("wrote", root / "bar_report.json")
