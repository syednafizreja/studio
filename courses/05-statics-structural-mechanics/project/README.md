# Determinate structure project

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT.

The beam is simply supported, span 6 m, with 12 kN downward 2 m from the left. The truss spans 6 m, rises 4 m, and carries 12 kN downward at the apex. The rectangle is 50 mm by 200 mm. E is 200 GPa. The axial bar is a separate member: 40 kN, 500 mm squared, 2 m.

Do these steps in order. `determinate_study.py` prints them and raises if a check fails.

1. Draw the beam free-body diagram and name the pin and the roller.
2. Write vertical equilibrium and moment equilibrium.
3. Find 8 kN and 4 kN.
4. Write the shear and the moment on the course sign convention.
5. Find the 16 kN m peak and the shear jump of 12 kN.
6. Compute I = b h^3 / 12.
7. Compute the 48 MPa outer bending stress and name the compressed face.
8. Integrate the elastic curve, or use the closed form, to find 6.4 mm downward.
9. Solve the truss joint: 7.5 kN compression and 4.5 kN tension.
10. Solve the separate axial bar: 80 MPa and 0.8 mm.
11. Show the beam force residual and moment residual are zero.
12. Double the beam load and show the reactions double.
13. State where linearity would stop being valid.
14. Draw the figure with `exercises/plot_beam.py`.
15. Defend the calculation aloud. The questions are in `oral.html`.

A zero residual verifies the equations that were typed. It does not verify a building, a shell, a diaphragm, or a pavement.

The Academy page does not run this script.
