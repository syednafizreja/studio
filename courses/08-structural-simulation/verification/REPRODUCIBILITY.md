# Reproducibility checklist

Use this list before you quote a number from this course.

1. State the question and the idealisation in one sentence each.
2. Name the element. Do not put B31, CPS3, S4, T3D2, and elasticBeamColumn in one comparison.
3. Record units: metres, newtons, kilograms, pascals.
4. Keep the input deck or the script in the same place as the result.
5. Record the program, the version, the executable name, and the platform. The CalculiX column in `MATRIX.md` is Windows `ccx_static.exe`, CalculiX 2.22, built Sun Aug 4 19:39:24 2024.
6. Run from the directory that contains the deck: `ccx` or `ccx_static`, then the job name without `.inp`.
7. Read `.sta` and `.dat` before a picture. Archive a log that failed or that printed no displacement.
8. Compare with a closed form only when the theories match. Write the tolerance from `tests/TOLERANCES.md`.
9. If the executable or the library is missing, say so. Do not copy the analytical number into a solver column.
10. Separate verification from experimental validation. This folder has no specimen.
11. Do not call the half-sine a ground-motion record, and do not call Steel01 a NiTi model.
12. Another person should be able to repeat the educational checks with `python -m pytest` and the solver checks with the programs named above.
