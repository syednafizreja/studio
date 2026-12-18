# Hanger transfer

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The Python files are MIT.

This is a second table, not T1 and not `data/bars.csv`. The rows were written for this lesson. They are not measurements of built hangers. The Academy page does not run these files.

## Files

| File | Role |
| --- | --- |
| `hanger_bars.csv` | Eight hangers. H6 has no force. H7 has a zero width. H8 has no modulus. |
| `study.py` | Loads the table and calls `member_report` and `save_stress_plot`. Those two functions are still yours to write. |
| `test_hanger.py` | Starter checks pass now. Two tests stay red until you write the two functions. |
| `samples/hanger_stress.png` | Created only after both functions exist. Do not commit it. |

## Command

Stand in `courses/02-python-engineering`, in the environment from `requirements.txt`. `exercises/RUN.md` shows that install. Do not pass `-I`. `-I` hides pandas, Matplotlib, and pytest.

```powershell
python project\transfer\study.py
python -m pytest project\transfer\test_hanger.py
```

`python -m pytest` with no path still runs the course suite in `tests/`. It does not run this file until you pass the path above.

## Before you write the two functions

`python project\transfer\study.py` loads the CSV, prints the shape and the cells, and names every complete, partial, and rejected row. H6 and H8 stay missing. H7 is rejected. The command then says `member_report` is still an exercise, calculates no stresses, and does not write a figure. It prints the path the figure will use: `project/transfer/samples/hanger_stress.png`.

## What you write

1. `member_report(row)` returns `area_mm2`, `stress_mpa`, and `elongation_mm` for one complete row. Use newtons, square metres, and pascals on the way to MPa and mm. Do not call it on a missing force.
2. `save_stress_plot(reports, path)` calls `label_stress_axes`, plots force against stress, and saves that path. Skip a report when `accepted` is false or when the force or the stress is missing. Do not draw a missing value as zero. The axis starts at 0. Both axes name the unit. The 250 MPa line is the course's steel classroom limit. It is not a code check and it is not an allowable stress for the aluminium rows.

`main` already calls those functions. It does not contain a second calculation. After both functions exist, the same `study.py` command prints the result table with units and writes `samples/hanger_stress.png`.

## Tests

From the course folder:

```powershell
python -m pytest project\transfer\test_hanger.py -k "not once_you_write"
python -m pytest project\transfer\test_hanger.py
```

The first command is the starter. It checks the blank rows, the axis helper, and that `main` passes only the five complete names into the two functions. Those tests pass before you write anything.

These two tests fail until you write the functions. The failure is `NotImplementedError`, which is the unfinished exercise, not a broken table:

- `test_h1_hand_values_once_you_write_member_report`
- `test_save_stress_plot_once_you_write_it`

Derive H1 by hand, then read the assertion. A match is one arithmetic check. It does not show that a real hanger carries that load. The Academy page does not run this file and does not score that sentence.
