# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Seventeen checks for one educational spring chain.

The script raises if a number disagrees with the hand solution. Passing is
not a validation of a building, a frame, or a finite-element code.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la

ROUND = 1e-12


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    members = 2
    stiffness = la.STIFFNESS_N_PER_M
    load = la.END_LOAD_N
    print("1 geometry: nodes in a line,", members, "springs, k =", stiffness, "N/m")
    print("  An axial bar with EA/L equal to that k has the same local matrix.")
    print("  E, A, and L are not separated in this file.")
    print("2 nodes and degrees of freedom: 0, 1, 2. Positive displacement to the right.")
    print("3 member stiffness:", stiffness, "N/m, the same in every spring.")
    local = la.spring_local(stiffness)
    print("4 local matrix", local)
    require(local == [[100.0, -100.0], [-100.0, 100.0]], "The local spring is not k and -k.")
    full = la.assemble_chain([stiffness, stiffness])
    print("5 assembled matrix")
    for row in full:
        print(" ", row)
    reduced, reduced_load = la.reduce_fixed_left(full, [0.0, 0.0, load])
    print("6 boundary condition: delete degree of freedom 0. u0 = 0.")
    print("7 load vector on the free nodes", reduced_load)
    solved = la.gaussian_solve(reduced, reduced_load)
    print("8 hand solution expected: 0.1 m and 0.2 m")
    print("9 elimination solution", solved)
    require(abs(solved[0] - 0.1) < ROUND and abs(solved[1] - 0.2) < ROUND, "Elimination missed the hand solution.")
    print("10 NumPy and SciPy comparison is exercises/scipy_linalg.py, run after this file.")
    cond = la.condition_1(reduced)
    print("11 condition number, 1-norm", cond)
    require(abs(cond - 9.0) < 1e-9, "The 1-norm condition number is not 9.")
    missing = la.norm2(la.residual(reduced, solved, reduced_load))
    print("12 residual norm N", missing)
    require(missing < ROUND, "The residual is not a numerical zero.")
    print("13 displacement plot: exercises/plot_chain.py writes samples/chain_displacement.png")
    displacements = [0.0] + solved
    reaction = la.reaction_at_fixed_left(full, displacements)
    energy = 0.5 * stiffness * (solved[0] ** 2 + (solved[1] - solved[0]) ** 2)
    print("14 support reaction N", reaction, "energy J", energy)
    require(abs(reaction + load) < ROUND, "The support and the tip load are not in equilibrium.")
    require(abs(energy - 1.0) < 1e-12, "The stored energy is not 1 J.")
    _full3, reduced3, load3, three = la.classroom_chain(3)
    print("15 second mesh, three springs, tip m", three[-1])
    require(abs(three[-1] - 0.3) < 1e-9, "The three-spring tip is not 0.3 m.")
    require(la.norm2(la.residual(reduced3, three[1:], load3)) < 1e-9, "The second mesh residual is not small.")
    print("16 limitations: linear axial springs, one axis, no bending, no mass,")
    print("    equal k, one support pattern, no quadrature, not a finite-element code,")
    print("    not a building, not a shell, not a diaphragm.")
    print("17 oral defence: oral.html. Recompute one entry if k or the load changes.")
    print("Passing these checks verifies the written equations only.")


if __name__ == "__main__":
    main()
