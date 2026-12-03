"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("newton_steps", values["newton_steps"])
    print("newton_u", values["newton_u_m"])


if __name__ == "__main__":
    main()
