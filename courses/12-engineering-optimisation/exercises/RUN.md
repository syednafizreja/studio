# How to run the files

Educational text CC BY 4.0. The scripts are MIT.

The Academy page does not run Python. Run these commands yourself from the course directory.

```
python -I exercises/beam.py
python -I exercises/scaling.py
python -I exercises/gradient.py
python -I exercises/sampling.py
python -I exercises/coverage.py
python -I solutions/hand_checks.py
python -I project/run_project.py
python -m pytest -q
```

Install the packages in `requirements.txt` into the interpreter you call. `python -I` does not read a user site. The scripts insert `python/` on `sys.path`. They do not import the diagrid repository.

`project/run_project.py` fits a scikit-learn Gaussian process and calls pymoo. The browser does not do that. A passing script is a check of the educational beam. It is not a validated structure and not a certificate.
