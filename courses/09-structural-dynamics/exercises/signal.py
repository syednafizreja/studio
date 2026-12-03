"""Reload the synthetic CSV and check the published checksum."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.ground import checksum, series_matches_csv, synthetic_series

root = Path(__file__).resolve().parents[1]
series = synthetic_series()
text = (root / "data" / "synthetic_modulated.csv").read_text(encoding="utf-8")
digest = checksum(text)
provenance = (root / "data" / "PROVENANCE.md").read_text(encoding="utf-8")
print(f"samples {series['samples']}")
print(f"pga {series['pga_m_per_s2']:.6f}")
print(f"mean {series['mean_m_per_s2']:.3e}")
print(f"sha256 {digest}")
if not series_matches_csv(text, series):
    raise SystemExit("CSV values do not match the generator within 1e-9 m/s^2")
if digest not in provenance:
    raise SystemExit("checksum missing from PROVENANCE.md")
if "not a recorded" not in provenance:
    raise SystemExit("provenance must say the file is not a recorded motion")
