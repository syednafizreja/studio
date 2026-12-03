# Run the Course 07 files

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

The page does not run Python. These files run on your computer. They use the standard library. Gmsh is optional.

From the course folder:

```
python -I exercises/governing.py
python -m pytest
```

`python/academy_fem` is the educational package: a bar, a truss, an Euler-Bernoulli beam, and a plane-stress triangle. `python/fem.py` re-exports the locked snapshot. `js/fem.js` is the same calculation for the browser. A passing test checks that teaching model. It does not check a building, a shell, or a design code.

If `exercises/mesh.py` says Gmsh did not load, no Gmsh mesh was generated.

Up is +y. The bar axis is +x. Tension is positive.
