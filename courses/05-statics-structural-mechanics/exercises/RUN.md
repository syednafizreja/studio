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
Set-Location courses\05-statics-structural-mechanics
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS or Linux:

```bash
cd courses/05-statics-structural-mechanics
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`.venv` is a local install. Do not commit it.

`python/statics.py` uses only the standard library. NumPy and pytest are required for `numpy_equilibrium.py` and `python -m pytest`. SciPy is required for `elastic_curve_scipy.py`, and only there. `plot_beam.py`, `torsion.py`, `euler_column.py`, and `energy_bar.py` use only the standard library.

## Order

Read the lesson before the file that prints its number.

1. `reactions.py` for 8 kN and 4 kN.
2. `truss_joints.py` for 7.5 kN compression and 4.5 kN tension.
3. `shear_moment.py` for the shear jump.
4. `shear_sign_bug.py`, then find the sign, then `../solutions/shear_sign_fixed.py`.
5. `frame_bracket.py`, `axial_bar.py`, `bending_stress.py`, and `deflection.py`.
6. `numpy_equilibrium.py` only after the hand reactions.
7. `plot_beam.py` writes `samples/beam.svg`.
8. `python -m pytest` from this course folder.
9. `../project/determinate_study.py`.

A script that exits 0 has met its asserts. It has not validated a physical structure. The pages do not run these files.
