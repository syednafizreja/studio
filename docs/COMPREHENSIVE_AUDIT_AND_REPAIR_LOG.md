# Audit and repair log

This file records defects found in the Computational Engineering Academy and what was done about each one. A row is not resolved until the check named in it has been run again. Skipped checks are not listed as passed.

## AUD-001 — Pathways 03 to 12 were called complete

- Severity: P1
- Affected: `src/learn/map.js`, `index.html`, `courses.html`, course indexes and generators, `README.md`, `assets/hero.svg`, `assets/pieces.svg`, `assets/limits.svg`, `src/learn/view.js`
- Description: The registry marked all 12 pathways `available`, and the pages said a published course was the whole path. Pathways 01 and 02 are the paths a learner can begin. Pathways 03 to 12 have published courses and still leave design-code checks, research campaigns, and professional practice outside the course.
- Evidence: Before the edit, pathway purposes in `map.js` ended with "is the whole path", and the homepage status for pathways 03 to 12 was "Available now". `assets/limits.svg` still said two paths had no open module, which was false once Courses 15 and 16 existed.
- Root cause: Commit `39a5007` treated "the published course is the whole path" as the meaning of available. Courses 15 and 16 were then given the same status.
- Correction: Pathways 01 and 02 stay `available`. Pathways 03 to 12 are `partial` ("Partly open") and keep their course links. Planned was not used, because a planned path has no open module. The sentence "a command runs the whole path" in Course 14 was left as a pipeline description.
- Test: `node --test` on catalogue, learn, progress, home, pathways 11–12, and course tests 05 to 14. 123 tests, 120 passed, 3 failed. Two failures are AUD-002. The third was `test/course14.test.js` still requiring `data-state="now"` on pathways 09 to 12. That assertion was updated to `partial`. A second run of `test/course14.test.js` and `test/catalogue.test.js` passed 11 of 11.
- Verification: passed for this wording change on 8 Dec 2026, local Node. The full `node --test` suite was not re-run. The live site was not republished in this step.
- Remaining limitation: The homepage still lists every pathway. A shorter first screen is a separate change.

## AUD-002 — Course 12 pymoo import on Python 3.15

- Severity: P1 for a local Python 3.15 run. Not a new defect.
- Affected: `courses/12-engineering-optimisation/project/run_project.py`, `notebooks/surrogate_case.ipynb`
- Description: `import pymoo` fails on the default local interpreter, Python 3.15. The GitHub workflow pins Python 3.12, where pymoo 0.6.2 is installed.
- Evidence: The 8 Dec 2026 run printed `ModuleNotFoundError: No module named 'pymoo'` from `academy_opt/multiobjective.py`.
- Root cause: pymoo has no Windows wheel for Python 3.15. The tests were not changed to skip or hide the failure.
- Correction: none in this step.
- Test: the same `node --test` run as AUD-001.
- Verification: still failing on Python 3.15. Not claimed as passed.
- Remaining limitation: Use the Course 12 environment on Python 3.12 when those two checks must pass locally. Do not describe the 3.15 failure as a pass.

## AUD-003 — Homepage still carries the full curriculum

- Severity: P2
- Affected: `index.html`
- Description: The first page still lists all 12 pathways, the method, the laboratories, and the research figures. A new visitor can find a start, and the page is longer than a first screen.
- Evidence: The pathway section and the research figures remain below the hero. Tests in `test/home.test.js`, `test/catalogue.test.js`, and `test/research.test.js` require those sentences on `index.html`.
- Root cause: The page was built as one long editorial document, and the tests read that document.
- Correction: The hero now says the pages are free, who they are for, and that a figure is checked against a hand value. The three doors are Course 01, continue from this browser, and the catalogue. Studio remains the Enter Studio control.
- Test: `node --test test/home.test.js test/catalogue.test.js test/research.test.js test/course.test.js test/progress.test.js` on 8 Dec 2026. 46 passed, 0 failed.
- Verification: passed for the first-screen wording. The long lists below the hero were not removed.
- Remaining limitation: The lists below the hero are still on the homepage. Moving them means pointing the same assertions at `courses.html` and `research.html`, not deleting the claims.

## AUD-004 — Release gates are not closed

- Severity: note, not a defect in the pathway wording
- Description: Gates for a full laboratory audit, a 40-room Studio pass, accessibility at every listed width, and a verified live deployment were not run in this step.
- Evidence: No browser pass and no push were part of AUD-001.
- Correction: none yet.
- Test: not started.
- Verification: open. Do not read this log as a release report.
