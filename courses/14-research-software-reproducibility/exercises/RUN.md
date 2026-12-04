# How to run Course 14

Work from `courses/14-research-software-reproducibility`. The browser lessons do not run these commands. They do not run pytest, Git, Docker, or GitHub Actions.

## Environment

Python 3.11 or later. The package uses the standard library only. pytest is the test dependency.

```text
python -m pip install -r requirements.txt
```

`python -I` ignores `PYTHONPATH` and does not put the working directory on `sys.path`. The isolated entry point is `python/run_cli.py`, which inserts `python/` and then calls the command line.

## Experiment

```text
python -I python/run_cli.py --config data/beam.json --outdir project/run
```

That command writes `results.json`, `samples.csv`, `REPORT.md`, and `MANIFEST.json` under `project/run`. Run it again. The three scientific files should match. The manifest clock under `run.started_utc` should not match, because the clock is not part of the experiment.

A bad span exits with status 2 and does not write `results.json`:

```text
python -I python/run_cli.py --config data/beam.json --outdir project/run
```

Edit a copy of the configuration if you want to see the refusal. Do not treat a refusal as a zero deflection.

## Checks

```text
python -I solutions/hand_checks.py
python -I python/check_course.py
python -I project/run_project.py
python -m pytest -q
```

`solutions/hand_checks.py` uses `fractions.Fraction` and does not import the beam functions. `python/check_course.py` prints the classroom snapshot. `project/run_project.py` writes into a temporary directory.

## Notebooks

The notebooks call `academy_repro`. They insert `python/` on `sys.path` themselves. Run them with the working directory set to this course. They do not call the network.

## What this does not do

There is no container file in this course. The example workflow `ci/example-test.yml` is not the file GitHub runs. The live file is `.github/workflows/test.yml` at the repository root. A passing job is not a claim that the beam is a real structure.
