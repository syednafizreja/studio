# Slice 01 test report

Workspace: `C:\Users\ASUS\Research\studio-implementation-2026-12-17\workspace`

Command:

```text
node --test
```

Python on `PATH` for that run was `C:\Users\ASUS\AppData\Local\Python\pythoncore-3.15-64\python.exe`, version 3.15.0. The `python` entry under WindowsApps is a store stub and returns exit 9009. The repository's CI note says Node 22 and Python 3.12. This machine ran Node's test runner with Python 3.15. The course tests that execute Python passed on 3.15 except the two pymoo imports below.

## Result

239 tests. 237 passed. 2 failed. Duration about 423 seconds.

The five tests in `test/slice01.test.js` passed:

- Course 09, 10, and 13 leads match the index, the catalogue, and the README, and the three old headline sentences are absent from those surfaces.
- Required, review, and later lists are distinct, every course id exists, `recommends` equals the required ids, first lessons repeat the competency strings, and the required graph has no cycle.
- All twelve pathways resolve, name an entry lesson, and say that available does not mean the path contains every dependency. Pathway 01's external requirement is Course 02. Pathway 04's external requirements include Course 07.
- Seven dossiers are `available` and their `href` files exist. Seven campaigns are `planned` and have no `href`.
- In lesson 04, `7.321`, `8.966`, and `3.536` occur only inside `<div id="worked-solution" hidden>`. `revealWorkedSolution` clears `hidden`. `resetWorkedSolution` sets it again. `workedJoint()` still formats cable A as 7.321 and cable B as 8.966.

`test/course.test.js` still requires the cable-B form to precede the first `determinant` and the first `7.321`, and it still rejects the string `5 / (2 sin 45°) = 3.536`. Those assertions passed. `test/catalogue.test.js` passed, so every catalogue lead matches `course.lead`. `test/research.test.js` now expects dossier publication `available` rather than `planned`. That assertion was the old bug. It was retargeted. It was not deleted.

## Environment failures, not caused by this slice

Both failures are in `test/course12.test.js`:

- `project/run_project.py` raises `ModuleNotFoundError: No module named 'pymoo'`.
- `surrogate_case.ipynb` fails at the same import.

The tests were not edited and were not skipped. The course pages already say the browser does not run pymoo. The same two failures were recorded in the audit as pre-existing when pymoo is absent. pymoo was not installed for this run.

## Independent re-run on Python 3.12

`py -3.12` does not see an interpreter. `py -0p` lists Astral CPython 3.12.15 at `C:\Users\ASUS\AppData\Roaming\uv\python\cpython-3.12.15-windows-x86_64-none\python.exe`. The WindowsApps `python.exe` is still the store stub.

An isolated environment was created at `C:\Users\ASUS\Research\studio-implementation-2026-12-17\py312-test`. It is not inside the repository. Packages were installed only from the course `requirements.txt` files named in `.github/workflows/test.yml`, plus `openseespy`, which that workflow also installs. Nothing was installed globally. Requirements and CI were not edited.

Resolved Course 12 solver package: pymoo 0.6.2 (`pymoo-0.6.2-cp312-cp312-win_amd64.whl`). The requirement line is `pymoo>=0.6.1.5`. CI does not pin 0.6.2. 0.6.2 is the wheel pip selected for Python 3.12 on this machine, and it matches the version named in the older release notes.

`python -I` from that environment imports pymoo 0.6.2.

`node --test test/course12.test.js` with that `python` first on `PATH`: 7 passed, 0 failed, about 134 seconds. The two tests that failed under Python 3.15 both passed:

- `course Python files run`, 85.2 seconds, including `project/run_project.py`, which imports `academy_opt.multiobjective` and then `pymoo.algorithms.moo.nsga2`.
- `the notebooks execute away from the Academy page`, 38.6 seconds, including `surrogate_case.ipynb`.

`node --test` with the same interpreter: 239 passed, 0 failed, about 350 seconds. No test was removed or weakened.

The earlier 237/2 result stands as the Python 3.15 result. It is not a pass. The 239/0 result is the Python 3.12 result.

## What was not browser-tested

Lesson 04's hidden region was checked by reading the HTML and by calling the reveal and reset functions against a stub `document`. A rendered browser accessibility tree was not captured in this run. The numbers sit in an element with the `hidden` attribute, which removes it from the accessibility tree until reveal. The check result uses `role="status"` and receives the tension only after a correct cable-B submission.
