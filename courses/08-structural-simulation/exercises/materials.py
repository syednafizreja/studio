"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.sections import second_moment, weak_second_moment
from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("yield_strain", values["yield_strain"])
    print("strong_I_m4", second_moment())
    print("weak_I_m4", weak_second_moment())


if __name__ == "__main__":
    main()
