"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("extension_m", values["bar_extension_m"])
    print("stress_Pa", values["bar_stress_pa"])
    print("reaction_N", values["bar_reaction_n"])


if __name__ == "__main__":
    main()
