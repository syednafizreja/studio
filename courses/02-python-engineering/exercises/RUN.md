# Run the Python files on your computer

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The Python files are MIT.

The Academy pages calculate checks in JavaScript. They do not run Python. These files run where you install Python.

## Install

Install Python 3.12 or newer from [python.org](https://www.python.org/downloads/). On Windows, enable the installer option that adds Python to PATH. Close and reopen the terminal after installing.

```bash
python --version
```

You want 3.12 or newer.

Create a virtual environment from the course folder, then install the scientific packages. The core module `python/barbench.py` uses only the standard library. NumPy, SciPy, Matplotlib, pandas, and pytest are required for lessons 07 to 13.

Windows PowerShell:

```powershell
Set-Location courses\02-python-engineering
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS or Linux:

```bash
cd courses/02-python-engineering
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`.venv` is a local install. Do not commit it.

VS Code is a convenient editor. Any editor that saves a plain `.py` file is enough. The run command is the same in the editor terminal and in PowerShell.

## Where to stand

Commands below assume the current directory is `courses/02-python-engineering`.

Standard-library files can use `python -I`, which ignores user site packages:

```powershell
python -I exercises\lesson01_types.py
python -I python\check_tie.py
```

Package lessons must use the environment where you installed `requirements.txt`. Do not pass `-I` to those commands. `-I` hides NumPy, SciPy, pandas, Matplotlib, and pytest.

```powershell
python exercises\lesson07_numpy_tie.py
python exercises\lesson08_plot_tie.py
python exercises\lesson09_scipy_small.py
python exercises\lesson10_pandas_bars.py
python -m pytest
python solutions\axial_bar_study.py
```

## What each file is

| File | What it is |
| --- | --- |
| `exercises/lesson00_environment.py` | Prints the Python version and converts 25 kN to newtons. |
| `exercises/lesson00_packages.py` | Reports whether each scientific package imports. Exit code 0 either way. |
| `exercises/lesson01_types.py` | Types, unit conversion, and the T1 report. |
| `exercises/lesson02_load_cases.py` | Six load cases, then 25 kN beside 50 kN. |
| `exercises/lesson03_functions.py` | A documented function, a 3-4-5 vector, and T1 elongation. |
| `exercises/lesson04_structures.py` | Lists, a tuple, a dictionary, a set, and row classes. |
| `exercises/lesson05_hidden_zero.py` | Wrong on purpose. A zero area becomes 0.0. Do not copy it. |
| `exercises/lesson05_float_equal.py` | Shows that 0.1 + 0.2 is not exactly 0.3. |
| `exercises/lesson06_read_bars.py` | Classifies the CSV and does not write a result. |
| `exercises/lesson07_numpy_tie.py` | Vectorised stress. Needs NumPy. |
| `exercises/lesson08_plot_tie.py` | Saves the response, zoomed, bisection, and histogram figures. |
| `exercises/lesson09_scipy_small.py` | Root, linear solve, integral, one-variable penalty, interpolation. |
| `exercises/lesson10_pandas_bars.py` | Filters the table and writes `samples/complete_bars.csv`. |
| `exercises/lesson11_weak_assert.py` | Wrong on purpose. Exact float equality fails. |
| `solutions/lesson05_raise.py` | The repair: a zero area raises, and the message refuses zero. |
| `solutions/lesson06_read_bars.py` | Writes `bar_results.csv` and `run_meta.json`. |
| `solutions/axial_bar_study.py` | The finished teaching study. Read it after your own attempt. |
| `project/axial_bar_study.py` | The starter. It does not calculate the study. |
| `python/barbench.py` | The shared teaching calculations. |
| `python/check_tie.py` | Prints the locked T1 and spring numbers. |
| `tests/test_barbench.py` | pytest for the standard-library model. |
| `tests/test_scientific.py` | pytest for NumPy, SciPy, pandas, and Matplotlib. |
| `notebooks/axial_bar.ipynb` | Optional notebook for T1. The website does not run it. |
| `notebooks/scientific_tie.ipynb` | Optional notebook for the array, the root, and the table. |
| `data/bars.csv` | Eight classroom rows. See `data/PROVENANCE.md`. |
| `requirements.txt` | Minimum versions for the scientific lessons. |

## Samples

`python exercises/lesson08_plot_tie.py` writes into `samples/`:

- `tie_response.png` and `tie_response.pdf`, with the stress axis starting at 0
- `tie_response_zoomed.png`, axis from 30 MPa to 40 MPa, saved to show the distortion
- `bisection_width.png`
- `tie_hist.png`

`python exercises/lesson10_pandas_bars.py` writes `samples/complete_bars.csv` with a `stress_MPa` column. `python solutions/lesson06_read_bars.py` writes `bar_results.csv` and a short `run_meta.json`. `python solutions/axial_bar_study.py` writes the study outputs and replaces `complete_bars.csv` and `run_meta.json` with the integrated versions. Rerun the command whose file you want. None of these files is a measurement.

## Tests

From the course folder, in the environment that has the requirements:

```powershell
python -m pytest
```

A skip means a package was missing. A skip is not a pass of that scientific check. `python -I -m pytest` is the wrong command, because `-I` hides the installed packages.

## Notebooks

Start Jupyter with the working directory set to `courses/02-python-engineering` or to the `notebooks` folder. The first cell finds `python/barbench.py`. If Jupyter is not installed, the same cells are ordinary Python. The lesson pages do not execute them.

## The project

Copy `project/axial_bar_study.py` to a file of your own and implement the brief in `project/README.md`. Do not edit the solution until your file runs. The browser mark is not a grade and not a certificate.

## The hanger transfer

A different table lives in `project/transfer/`. It is not T1. From this same course folder:

```powershell
python project\transfer\study.py
python -m pytest project\transfer\test_hanger.py
```

Before `member_report` and `save_stress_plot` exist, `study.py` prints the table and the row classes, then stops without a figure. After you write both, the same command prints the stresses and saves `project/transfer/samples/hanger_stress.png`. Starter tests pass with `-k "not once_you_write"`. The two `once_you_write` tests fail until those functions exist. The brief is `project/transfer/README.md`. The Academy page does not run the file.
