# Solution key

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The programs are MIT.

Read these after your own attempt. Each file is a teaching solution for the prismatic-bar model. None of them is a research result.

| File | What it shows |
| --- | --- |
| `lesson05_raise.py` | `axial_stress_pa(25000, 0)` raises `ValueError`. The message says the result is not reported as zero. |
| `lesson06_read_bars.py` | Classifies `data/bars.csv`, writes `bar_results.csv` for the five complete rows, and writes `run_meta.json`. |
| `axial_bar_study.py` | The integrated study: validation, NumPy, pandas, a zero-based Matplotlib figure, a SciPy root checked against 33.333 kN, and metadata. |

Run from `courses/02-python-engineering`, in the environment that has `requirements.txt` installed:

```powershell
python solutions\lesson05_raise.py
python solutions\lesson06_read_bars.py
python solutions\axial_bar_study.py
```

The study script needs NumPy, SciPy, Matplotlib, and pandas. `lesson05_raise.py` and `lesson06_read_bars.py` use the standard library.

A green pytest run of `tests/` checks the shared module. It does not prove that a prismatic bar is the right model of a real member. The browser does not run these files, and it does not issue a certificate.
