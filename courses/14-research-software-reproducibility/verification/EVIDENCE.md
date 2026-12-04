# Verification evidence

Recorded on 4 December 2026 from this working tree, before the Course 14 commit. Python was 3.15.0. The Git revision visible to the manifest was `e5e588b9bc6d59cbb6bd3ad074068c1ada5aff36`, and the worktree was dirty because this course was not yet committed. That pair describes the run. It is not rewritten by a later commit.

## Package

From `courses/14-research-software-reproducibility`:

```text
python -m pytest -q
```

Result: `12 passed in 3.50s`.

The analytical expectations in `tests/test_repro.py` are written in the test: each reaction 48000 N, midspan moment 96000 N m, stress 72000000 Pa, and deflection `Fraction(8, 525)`. `solutions/hand_checks.py` derives the same fractions without importing the model.

## Repeated run

Two calls of `execute` on `data/beam.json`, into separate temporary directories, produced identical `results.json` (1494 bytes), `samples.csv` (2433 bytes), and `REPORT.md` (2353 bytes). The output hashes matched. The manifest clocks differed. The experiment identifier was `5881fd0e278626789ac1b56d9a2b39a77ccfea3dce3d3735acec3378695c26f0`.

## Commands that exited 0

`python -I solutions/hand_checks.py`, `python -I python/check_course.py`, and `python -I project/run_project.py` exited 0 under the Course 14 node test. The three notebooks' code cells also exited 0 under `python -I` with the working directory set to the course. The JavaScript snapshot matched `check_course.py` inside the tolerance `1e-8 + 1e-9 * abs(value)`.

## Browser

Playwright from `C:\Users\ASUS\syednafizreja.github.io\node_modules\playwright`, driving Chrome at `C:\Program Files\Google\Chrome\Application\chrome.exe`, opened all 14 laboratories at 390 by 844, 768 by 1024, and 1280 by 800. Each page had no horizontal overflow, a readable focus outline of 2px, a control that changed the readout, and no page error. Chrome DevTools MCP was not used.

## Academy suite

`node --test` in the repository: 155 passed, 2 failed. Both failures are Course 12 importing `pymoo`, which is not installed in this Python 3.15 environment. Course 12 already documents that pymoo 0.6.1.5 has no Windows wheel for Python 3.15. Those two failures are not a Course 14 calculation. Course 14's own tests passed inside that run.

## Not claimed

A passing suite is not physical validation. The beam was not measured. No container was built. The example workflow under `ci/example-test.yml` was not executed by GitHub.
