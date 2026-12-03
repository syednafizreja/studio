"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("base_shear_N", values["frame_base_shear_n"])

    from academy_sim.solve import SingularSystem, solve_linear
    try:
        solve_linear([[0.0]], [1.0])
    except SingularSystem as error:
        print("singular", error)
    else:
        raise SystemExit("A singular teaching system was solved.")


if __name__ == "__main__":
    main()
