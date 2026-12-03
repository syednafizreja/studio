"""Plate and sphere closed forms. Not CalculiX factors."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mechanics import plate_ncr, zoelly_pressure
print(f"ncr {plate_ncr():.6f}")
print(f"zoelly {zoelly_pressure():.6f}")
if plate_ncr() < 1.0e5 or zoelly_pressure() < 1.0e6:
    raise SystemExit("buckling check failed")
