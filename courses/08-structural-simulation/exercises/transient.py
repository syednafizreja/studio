"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("exact_half_m", values["exact_half_m"])
    print("newmark_half_m", values["newmark_half_m"])


if __name__ == "__main__":
    main()
