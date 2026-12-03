"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("peak_Pa", values["bilinear_peak_pa"])
    print("unload_Pa", values["bilinear_unload_pa"])


if __name__ == "__main__":
    main()
