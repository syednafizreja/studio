"""SRSS, and CQC for a close pair."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.combine import cqc, srss

separated = srss((0.012, 0.004))
close = cqc((1.0, 1.0), (10.0, 10.5), 0.05)
print(f"srss_m {separated:.8f}")
print(f"cqc_close {close:.8f}")
if abs(separated - math.sqrt(0.00016)) > 1e-12:
    raise SystemExit("SRSS failed")
if not math.sqrt(2.0) < close < 2.0:
    raise SystemExit("close-mode CQC should lie between SRSS and the absolute sum")
