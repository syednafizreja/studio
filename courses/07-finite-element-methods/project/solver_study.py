# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Write the teaching report for the bar, the truss, the beam, and the triangle."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem

root = Path(__file__).resolve().parent
report = {
    "note": "Educational linear-elastic solver. Not CalculiX, not OpenSeesPy, not a shell, and not a design-code check.",
    "checklist": list(fem.checklist()),
    "snapshot": fem.snapshot(),
}
destination = root / "solver_report.json"
destination.write_text(json.dumps(report, indent=2, sort_keys=True) + chr(10), encoding="utf-8")
print("wrote", destination)
