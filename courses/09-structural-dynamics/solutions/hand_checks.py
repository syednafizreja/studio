"""Run the analytical exercise checks. This file does not launch a ground-motion suite."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for relative in "exercises/free_vibration.py exercises/damping.py exercises/harmonic.py exercises/base_excitation.py exercises/spectrum.py exercises/signal.py exercises/shear.py exercises/modes.py exercises/participation.py exercises/combine.py exercises/rayleigh.py exercises/newmark.py exercises/hysteresis.py exercises/diaphragm.py".split():
    ran = subprocess.run([sys.executable, "-I", str(root / relative)], check=False)
    if ran.returncode != 0:
        raise SystemExit(f"{relative} failed")
print("hand checks passed")
