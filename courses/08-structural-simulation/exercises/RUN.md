# How to run the files

Work in `courses/08-structural-simulation`. The Academy page does not run Python, CalculiX, or OpenSeesPy.

## Educational checks

These use only the standard library:

```bash
python -I exercises/workflow.py
python -I exercises/equilibrium.py
python -I exercises/elements.py
python -I exercises/materials.py
python -I exercises/deck_read.py
python -I exercises/static_bar.py
python -I exercises/beam_truss.py
python -I exercises/idealisation.py
python -I exercises/euler_load.py
python -I exercises/newton_loop.py
python -I exercises/read_table.py
python -I exercises/frame_check.py
python -I exercises/hysteresis.py
python -I exercises/diagnostics.py
python -I exercises/modal.py
python -I exercises/transient.py
python -I solutions/hand_checks.py
python -I python/check_course.py
python -I python/post/write_vtk.py
python -m pytest
```

`python/post/write_vtk.py` writes `samples/bar_analytical.vtk`. That file is the analytical bar.

## Datasets

`data/bar.json`, `data/truss.json`, `data/beam.json`, `data/column.json`, `data/oscillator.json`, `data/bilinear.json`, and `data/frame.json` are the classroom inputs. Units are metres, newtons, kilograms, and pascals. The scripts read them through `academy_sim.snapshot`.

## CalculiX

Install it as `ENVIRONMENT.md` describes. Then, in the `calculix` directory:

```bash
ccx bar_truss
```

On the Windows bundle, if `ccx` is not the file name:

```bash
ccx_static bar_truss
```

Read `.dat` before any picture. `singular.inp` is unsupported on purpose. Do not add a spring. On CalculiX 2.22 `ccx_static` the process returned status 0, the `.dat` file was empty, and the log said the scaled right-hand side became too small. Ubuntu `calculix-ccx` 2.21 also returned status 0, and its stdout did not contain that phrase. The check on every build is an empty displacement table.

## OpenSeesPy

```bash
python -I python/examples/cantilever_opensees.py
python -I project/run_project.py
```

If the import fails, the script says so. The Euler number it printed first is the teaching cantilever, not an OpenSees result.

## Notebooks

Open `notebooks/checks.ipynb` and `notebooks/solvers.ipynb` from this directory so `Path("python")` resolves. The notebooks do not call CalculiX or OpenSeesPy.
