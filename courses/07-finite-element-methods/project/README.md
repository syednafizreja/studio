# Educational solver

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

Run `python project/solver_study.py` from the course folder. It writes `solver_report.json` from `python/academy_fem`.

Part A is the Course 05 bar: tip 0.0008 m, reaction -40000 N, stress 80 MPa. Part B is the king-post truss: rafters -7500 N, chord 4500 N. The beam block is the Course 05 beam: reactions 8000 N and 4000 N, sagging moment 16000 N m, downward displacement 0.0064 m. The triangle patch recovers 80 MPa. The plane-stress cantilever tips are a different model from P L cubed / (3 E I).

The package is an educational linear-elastic implementation. It is not CalculiX, not OpenSeesPy, not a shell, and not a design-code check. The oral defence is the comparison and the limit, not the existence of the file.
