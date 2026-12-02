# Axial bar study

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The starter is MIT.

This is the Course 02 project. The model is a prismatic bar with a constant section and a constant modulus. It is a classroom model. It is not a finite-element analysis and not a research result from ShellBench, the diaphragm study, the diagrid optimisation, ShellForm, the NiTi work, or the pavement-carbon study.

## What you write

Copy `axial_bar_study.py` to your own file. The copy must:

1. Read `data/bars.csv` and reject a non-positive width without taking the absolute value.
2. Leave a missing force missing. Do not write zero into T6.
3. Compute the six T1 load-case stresses in a loop and with NumPy. The sequences must agree.
4. Build a pandas table of the complete rows and the mean stress by material.
5. Plot stress against force with the axis starting at zero, units on both axes, and the 250 MPa line labelled as a classroom limit.
6. Use SciPy for a root of the 0.50 mm elongation and check it against the closed form, 33.333 kN.
7. Point at `tests/test_barbench.py`, including `test_tie_stress_is_31_25_megapascal`, and run `python -m pytest`.
8. Save a results CSV and a JSON file that names the model, sets `pedagogical` to true, and records the package versions.
9. Leave a short note of the command you ran.

Numbers you should be able to defend before you look at the solution:

- T1 area 800 mm2, stress 31.25 MPa, elongation 0.375 mm, mass 15.072 kg at 7850 kg/m3.
- Complete rows T1 to T5. Partial T6 and T8. Rejected T7.
- Mean stress of the complete steel rows 83.75 MPa.
- Governing area for 25 kN, 250 MPa, and 0.50 mm is 600 mm2, set by elongation.

The teaching solution is `solutions/axial_bar_study.py`. Read it after your own file runs. Matching it line for line is not the requirement. Matching the numbers, the refusals, and the axis are.

How to run the files is `exercises/RUN.md`. The Academy page does not run Python. A mark in the browser is not a grade and not a certificate.
