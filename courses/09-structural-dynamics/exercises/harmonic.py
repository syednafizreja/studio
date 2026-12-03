"""Resonant amplitude and phase."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import dynamic_amplification, harmonic_amplitude, harmonic_phase

amplitude = harmonic_amplitude(ratio=1.0)
phase = harmonic_phase(ratio=1.0)
gain = dynamic_amplification(ratio=1.0)
print(f"amplitude_m {amplitude:.10f}")
print(f"phase_rad {phase:.10f}")
print(f"amplification {gain:.10f}")
if abs(amplitude - 0.01) > 1e-12 or abs(phase - math.pi / 2) > 1e-12 or abs(gain - 10) > 1e-12:
    raise SystemExit("resonance check failed")
