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
Set-Location courses\04-linear-algebra-numerical-methods
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS or Linux:

```bash
cd courses/04-linear-algebra-numerical-methods
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`.venv` is a local install. Do not commit it.

`python/linalg.py` uses only the standard library. NumPy, SciPy, Matplotlib, and pytest are required for the SciPy exercises, the figure, the notebooks, and `python -m pytest`.

## Order

Derive the formula in the lesson before you run the file that evaluates it.

```bash
python -I python/check_course.py
python -I exercises/matrix_ops.py
python -I exercises/gaussian_elimination.py
python -I exercises/partial_pivoting.py
python -I exercises/lu_decomposition.py
python -I exercises/condition_numbers.py
python -I exercises/least_squares.py
python -I exercises/qr_factor.py
python -I exercises/eigenvalues.py
python -I exercises/modal_analysis.py
python -I exercises/sparse_assembly.py
python -I exercises/iterative_solvers.py
python -I exercises/numerical_quadrature.py
python -I exercises/elimination_bug.py
python -I solutions/elimination_fixed.py
python -I project/spring_chain_study.py
python exercises/scipy_linalg.py
python exercises/scipy_sparse.py
python exercises/plot_chain.py
python -m pytest
```

`python -I` refuses third-party imports. That is why the SciPy and Matplotlib commands omit `-I`.

`elimination_bug.py` is supposed to print a large residual and still exit 0. That exit is the diagnosis, not a solved chain.

A script that prints a number has not verified the model. Compare the printout with the hand result in the lesson. The tolerances are explained in `tests/test_linalg.py`. A passing pytest run does not validate a building.
