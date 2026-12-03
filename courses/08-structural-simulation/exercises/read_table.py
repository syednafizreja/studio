"""Parse a displacement table built from the analytical tip.

The table is a fixture for the parser. It is not a CalculiX result.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot
from solvers.calculix_run import displacement_table


def main():
    tip = snapshot()["bar_extension_m"]
    text = (
        "\n displacements (vx,vy,vz) for set NALL and time  1\n"
        f"         2  {tip:.6e}  0.0  0.0\n"
        "\n"
    )
    rows = displacement_table(text)
    print("tip_m", rows[2][0])
    if abs(rows[2][0] - tip) > 1e-12:
        raise SystemExit("The parser did not recover the analytical tip.")


if __name__ == "__main__":
    main()
