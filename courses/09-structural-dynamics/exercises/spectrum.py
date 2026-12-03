"""One spectral ordinate of the synthetic series."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.ground import synthetic_series
from academy_dyn.sdof import natural_period
from academy_dyn.spectrum import oscillator_peaks

series = synthetic_series()
peaks = oscillator_peaks(series["acceleration_m_per_s2"], series["dt_s"], natural_period(), 0.05)
print(f"sd_m {peaks['sd_m']:.10f}")
print(f"psa {peaks['psa_m_per_s2']:.10f}")
print(f"sa {peaks['sa_abs_m_per_s2']:.10f}")
if abs(peaks["psa_m_per_s2"] - peaks["sa_abs_m_per_s2"]) < 1e-6:
    raise SystemExit("pseudo-acceleration and absolute acceleration should be reported separately")
