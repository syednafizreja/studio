# Phase 1 report

## Workspace

The implementation is in `C:\Users\ASUS\AppData\Local\Temp\studio-living-atlas-01`.

The recoverable snapshot of the original working tree, including the untracked planning docs and the nested `studio` directory, is `C:\Users\ASUS\AppData\Local\Temp\studio-living-atlas-snapshot-20261208`. `.venv`, `__pycache__`, and `.pytest_cache` were not copied. `SNAPSHOT.txt` records HEAD `bc9706deac961323140ea88dea36253de03cad15`.

`C:\Users\ASUS\studio` was not edited. Nothing was committed, pushed, or published.

The integration copy does not contain the nested `studio` directory. That directory is a second copy of the site inside the original tree. It remains in the original checkout and in the snapshot. Leaving it in the integration copy made the test runner execute two sites.

## What was built

Design tokens, the global shell, the homepage beam, the catalogue filters and course map, the pathway page, course-index overviews, the learning page, and the research-hub shell. All sixteen course indexes link to the real lessons. The homepage beam imports the Course 14 closed form.

Checked in the browser at 1280 px: load 12000 N/m reads 48 kN, 96 kN m, 72 MPa, and 15.238 mm (8/525 m). Setting the slider to 18000 N/m reads 72 kN, 144 kN m, 108 MPa, and 22.857 mm. No horizontal overflow was measured at 390, 768, 1024, 1280, or 1440 px on the home, catalogue, pathways, learning, research, Course 01, and Course 05 pages. Screenshots are in `docs/design/review`.

## Tests

`node --test test` in the integration copy: 210 tests, 207 passed, 3 failed.

Two failures are the existing Course 12 imports of pymoo under the default Python, which has no pymoo module. They are `project/run_project.py` and `surrogate_case.ipynb`. Dependencies were not changed.

The third failure is `test/balance.test.js`, "the readme boards quote the count the rooms state". It expects `README.md` to start with `# studio\n`. The file on disk starts with `# studio\r\n`. The original `C:\Users\ASUS\studio\README.md` has the same bytes. This pass did not edit the README.

## Remaining work

Lesson pages still use the previous editorial CSS. The laboratory pages still use the shared instrument bench and were not redrawn. Course indexes do not yet carry the full site header, because those links are root-relative and the lesson strip has to stay. A later pass can add a depth-aware header.

The homepage is still long below the fold because the study notes, the tool notes, and the laboratory index remain there so those public sentences stay on the page. Pathway purposes do not.

Studio at `studio.html` is unchanged.
