# Run the Course 07 files

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

The page does not run Python. These files run on your computer. Install the environment in [ENVIRONMENT.md](../ENVIRONMENT.md). NumPy and SciPy compare a matrix the element modules have already formed. They do not replace those modules. Gmsh is optional.

From the course folder:

```
python -I exercises/governing.py
python -I python/examples/solver_agreement.py
python -I python/examples/gmsh_rectangle.py
python -m pytest
```

`python/academy_fem` is the educational package: a bar, a truss, an Euler-Bernoulli beam, and a plane-stress triangle. `python/fem.py` re-exports the locked snapshot. `js/fem.js` is the same calculation for the browser. Inputs live in `data/`. Tolerances live in [tests/TOLERANCES.md](../tests/TOLERANCES.md). A passing test checks that teaching model. It does not check a building, a shell, or a design code.

Notebooks `notebooks/first_solver.ipynb` and `notebooks/checks.ipynb` also run on your computer, from this folder. The pages do not run them.

If `exercises/mesh.py` or `python/examples/gmsh_rectangle.py` says Gmsh did not load, no Gmsh mesh was generated.

Up is +y. The bar axis is +x. Tension is positive.
