# How to run the files

Educational text CC BY 4.0. The scripts are MIT.

The Academy page does not run Python. Run these commands yourself from the course directory.

```
python -I exercises/bar.py
python -I exercises/plastic.py
python -I exercises/niti_cycle.py
python -I exercises/tangent.py
python -I exercises/identify.py
python -I solutions/hand_checks.py
python -I project/run_project.py
python -m pytest -q
```

`python -I` does not read user site packages. Install NumPy, SciPy, and pytest from `requirements.txt` if the imports fail. The scripts insert `python/` on `sys.path`. They do not import the diagrid repository.

A passing script is a check of the educational model. It is not a validated alloy and not a certificate.
