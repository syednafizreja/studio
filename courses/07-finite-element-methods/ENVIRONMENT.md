# Environment

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

The lesson pages do not run Python. Install the packages, then run the files on your computer.

From the studio folder:

```
python -m pip install -r courses/07-finite-element-methods/requirements.txt
```

That file asks for NumPy, SciPy, and pytest. NumPy and SciPy compare a matrix this package has already formed. They do not build the bar, truss, beam, or triangle formulas. Those formulas stay in `python/academy_fem/elements`.

Gmsh is optional. Course 06 installs it for the geometry course. If `python examples/gmsh_rectangle.py` prints that Gmsh did not load, no Gmsh mesh was generated and no node count should be invented. A pytest skip of the Gmsh test is the same fact. A pass of that test means Gmsh imported and produced a mesh on that machine.

`python -I` still sees NumPy and SciPy when they are installed for that interpreter. The browser does not.

A passing pytest run checks the teaching models named in `tests/TOLERANCES.md`. It does not validate a building, a shell, or a design code.
