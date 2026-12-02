# Spring-chain project

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT.

The system is a line of axial springs. Each stiffness is 100 N/m. The left node is fixed. A load of 10 N pulls the free end. Two springs are the hand case. Three springs are the second mesh.

An axial bar with EA/L = 100 N/m has the same local matrix. This project does not split E, A, and L.

Do these steps in order. `spring_chain_study.py` prints them and raises if a check fails.

1. Define the geometry.
2. Number the nodes and the degrees of freedom.
3. State the member stiffness.
4. Write each local matrix.
5. Assemble the global matrix.
6. Apply the fixed-left boundary condition.
7. Write the load vector.
8. Solve the two-spring system by hand: 0.1 m and 0.2 m.
9. Implement Gaussian elimination and meet that hand result.
10. Compare with NumPy or SciPy by running `exercises/scipy_linalg.py`.
11. Report the 1-norm condition number, which is 9 for two springs.
12. Report the residual norm.
13. Draw the displacements with `exercises/plot_chain.py`.
14. Check equilibrium. The support is -10 N and the energy is 1 J.
15. Solve three springs. The tip is 0.3 m and the support is still -10 N.
16. Write the limitations: linear springs, one axis, no bending, no mass, no quadrature, not a finite-element code.
17. Defend the calculation aloud. The questions are in `oral.html`.

A zero residual verifies the equations that were typed. It does not verify a building, a shell, a diaphragm, or a pavement.

The Academy page does not run this script.
