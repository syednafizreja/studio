# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

print("items", ",".join(f.checklist()))
print("D11_pa", f.plane_stress_d11())
if "analysis type" not in f.checklist():
    raise SystemExit("analysis type is missing")
