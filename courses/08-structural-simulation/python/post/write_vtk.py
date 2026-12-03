"""Write a VTK line of the analytical bar. This file is not a CalculiX result."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from academy_sim.bar import extension
from academy_sim.snapshot import BAR_A_M2, BAR_L_M, BAR_N_N, E_PA


def bar_vtk():
    tip = extension(BAR_N_N, BAR_L_M, E_PA, BAR_A_M2)
    return "\n".join(
        [
            "# vtk DataFile Version 3.0",
            "Analytical bar displacement. Not a CalculiX .frd conversion.",
            "ASCII",
            "DATASET POLYDATA",
            "POINTS 2 float",
            "0 0 0",
            f"{BAR_L_M} 0 0",
            "LINES 1 3",
            "2 0 1",
            "POINT_DATA 2",
            "SCALARS axial_displacement_m float 1",
            "LOOKUP_TABLE default",
            "0",
            f"{tip}",
            "",
        ]
    )


def main():
    destination = Path(__file__).resolve().parents[2] / "samples" / "bar_analytical.vtk"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(bar_vtk(), encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
