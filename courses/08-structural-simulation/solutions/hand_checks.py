"""Closed forms for the teaching models. No solver is called."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    checks = [
        "bar_extension_m",
        "bar_stress_pa",
        "truss_rafter_n",
        "beam_down_m",
        "euler_pcr_n",
        "period_s",
        "exact_half_m",
        "bilinear_peak_pa",
        "frame_base_shear_n",
    ]
    for key in checks:
        print(key, values[key])


if __name__ == "__main__":
    main()
