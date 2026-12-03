# How to run the files

From this course directory:

```
python -I exercises/curvature.py
python -I exercises/network.py
python -I exercises/membrane.py
python -I exercises/stiffness.py
python -I exercises/arch.py
python -I exercises/buckling.py
python -I exercises/mesh_inspect.py
python -I exercises/scordelis_target.py
python -I solutions/hand_checks.py
python -I project/run_project.py
```

`python -I` uses the standard library. The scripts add `python/` to the path themselves.

CalculiX, if it is installed:

```
python -c "from academy_shell.decks import write_decks; write_decks()"
ccx cantilever_s8r
```

Run that command from `calculix/` after the decks exist, or run pytest, which writes the decks and calls the solver when `ccx` is found. A missing program is a skip, not a displacement.

Gmsh is not required. `exercises/cylinder.geo` is a script for a learner who already has Gmsh. The tests do not execute it.

The Academy pages do not run these files.
