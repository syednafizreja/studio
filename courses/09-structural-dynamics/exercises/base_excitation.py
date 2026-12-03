"""Harmonic base motion: pseudo-acceleration is not the absolute peak."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import harmonic_base_peaks

peaks = harmonic_base_peaks(1.0, 0.05)
print(f"psa {peaks['psa_m_per_s2']:.10f}")
print(f"sa {peaks['sa_m_per_s2']:.10f}")
if abs(peaks["psa_m_per_s2"] - 10.0) > 1e-9:
    raise SystemExit("pseudo-acceleration is not 10")
if abs(peaks["sa_m_per_s2"] - math.sqrt(101.0)) > 1e-9:
    raise SystemExit("absolute peak is not sqrt(101)")
if peaks["psa_m_per_s2"] == peaks["sa_m_per_s2"]:
    raise SystemExit("the two accelerations must differ")
