"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("rafter_N", values["truss_rafter_n"])
    print("beam_down_m", values["beam_down_m"])
    print("beam_left_N", values["beam_left_n"])


if __name__ == "__main__":
    main()
