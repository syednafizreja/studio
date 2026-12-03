# How to run the files

Work in `courses/09-structural-dynamics`. The Academy page does not run Python or OpenSeesPy.

## Educational checks

```bash
python -I exercises/free_vibration.py
python -I exercises/damping.py
python -I exercises/harmonic.py
python -I exercises/base_excitation.py
python -I exercises/spectrum.py
python -I exercises/signal.py
python -I exercises/shear.py
python -I exercises/modes.py
python -I exercises/participation.py
python -I exercises/combine.py
python -I exercises/rayleigh.py
python -I exercises/newmark.py
python -I exercises/hysteresis.py
python -I exercises/diaphragm.py
python -I solutions/hand_checks.py
python -I python/check_course.py
python -I project/run_project.py
python -m pytest
```

`python/examples/figures.py` needs Matplotlib and writes `samples/free_vibration.png`.

## Ground motion

`data/synthetic_modulated.csv` is synthetic. `data/debug_half_sine.csv` is a 0.2 s pulse. Read `data/PROVENANCE.md` before using either file. Neither file is a recorded earthquake.

## OpenSeesPy

Install it only for the solver script, as `ENVIRONMENT.md` describes. If the import fails, `project/run_project.py` says so and does not invent a displacement.
