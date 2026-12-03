"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("drift_m", values["frame_drift_m"])
    print("base_shear_N", values["frame_base_shear_n"])


if __name__ == "__main__":
    main()
