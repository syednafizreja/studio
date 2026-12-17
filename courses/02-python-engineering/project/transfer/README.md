# Hanger transfer

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The Python files are MIT.

This is a second table, not T1 and not `data/bars.csv`. The rows were written for this lesson. They are not measurements of built hangers. The Academy page does not run these files.

## Files

| File | Role |
| --- | --- |
| `hanger_bars.csv` | Eight hangers. H6 has no force. H7 has a zero width. H8 has no modulus. |
| `study.py` | Loads the table, names the bad rows, and stops. You write `member_report` and `save_stress_plot`. |
| `test_hanger.py` | Rejects a silent zero, checks the plot labels, and locks H1 once your function exists. |

## Command

Stand in `courses/02-python-engineering`, in the environment from `requirements.txt`. `exercises/RUN.md` shows that install. Do not pass `-I`. `-I` hides pandas, Matplotlib, and pytest.

```powershell
python project\transfer\study.py
python -m pytest project\transfer\test_hanger.py
```

`python -m pytest` with no path still runs the course suite in `tests/`. It does not run this file until you pass the path above.

## What you write

1. Read the printed shape, the column names, and the blank cells.
2. Keep H6 and H8 missing. Reject H7. Do not write zero into a blank.
3. In `member_report`, return `area_mm2`, `stress_mpa`, and `elongation_mm` for one complete row. Use newtons, square metres, and pascals on the way to MPa and mm.
4. `test_h1_hand_values_once_you_write_member_report` locks H1 with a tolerance. Derive that row by hand, then read the assertion. A match is one arithmetic check.
5. In `save_stress_plot`, call `label_stress_axes`, plot force against stress for the complete rows only, and save a figure. The axis starts at 0. Both axes name the unit. The 250 MPa line is the course's steel classroom limit. It is not a code check and it is not an allowable stress for the aluminium rows.
6. Say what the stresses do not establish: a measured member, a code check, or a safe hanger.

A passing test shows that your function matches the locked H1 arithmetic. It does not show that a real hanger carries that load.
