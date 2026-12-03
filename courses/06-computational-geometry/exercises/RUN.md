# Run the Course 06 files

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

From the repository root:

```bash
python -m pip install -r courses/06-computational-geometry/requirements.txt
python -m pytest courses/06-computational-geometry
python courses/06-computational-geometry/python/check_course.py
python courses/06-computational-geometry/project/shell_study.py
python courses/06-computational-geometry/exercises/gmsh_shell.py
```

On Windows PowerShell the same commands work if `python` is the interpreter that has NumPy, SciPy, and pytest.

The pages in a browser do not run these files. They use `js/geometry.js`.

On Linux the Gmsh wheel also needs the system library libGLU. The Ubuntu package is `libglu1-mesa`. If Gmsh is missing or that library does not load, the script says so and the structured mesh remains the checked mesh.

`exercises/gmsh_panel.py` meshes a flat rectangle when Gmsh imports. `exercises/gmsh_shell.py` meshes the educational Bezier shell and checks the node heights against the equation. A missing import prints a sentence and exits without a number. That sentence is not a mesh. `python exercises/gmsh_shell.py --write` saves a Gmsh file under `project/`. The committed meshes are the ones written by `project/shell_study.py`.
