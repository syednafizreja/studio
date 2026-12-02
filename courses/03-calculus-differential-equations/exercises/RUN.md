# Run the Python files on your computer

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The Python files are MIT.

The Academy pages calculate checks in JavaScript. They do not run Python. These files run where you install Python.

## Install

Install Python 3.12 or newer. On Windows, enable the installer option that adds Python to PATH.

```bash
python --version
```

Create a virtual environment from this course folder.

Windows PowerShell:

```powershell
Set-Location courses\03-calculus-differential-equations
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS or Linux:

```bash
cd courses/03-calculus-differential-equations
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`.venv` is a local install. Do not commit it.

`python/maths.py` uses only the standard library. NumPy, SciPy, Matplotlib, and pytest are required for the SciPy exercise, the notebooks, and `python -m pytest`.

## Order

Derive the formula in the lesson before you run the file that evaluates it.

```bash
python -I python/check_course.py
python -I exercises/functions_eval.py
python -I exercises/numerical_diff.py
python -I exercises/numerical_integral.py
python -I exercises/partial_diff.py
python -I exercises/newton_root.py
python -I exercises/euler_ivp.py
python -I exercises/rk4_ivp.py
python -I exercises/oscillator_response.py
python -I exercises/error_comparison.py
python -I exercises/timestep_convergence.py
python exercises/scipy_oscillator.py
python -I project/oscillator_study.py
python -m pytest
```

`python -I` refuses third-party imports. That is why the SciPy file is the one command without `-I`.

A script that prints a number has not verified the model. Compare the printout with the hand result in the lesson. The tolerances are explained in `tests/test_maths.py`.
