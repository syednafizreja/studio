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

## AUD-005 — Courses 15 and 16 missed their stylesheet

- Severity: P0
- Affected: 24 lesson and laboratory pages under Courses 15 and 16
- Description: Those pages linked `css/course.css`. From `lessons/` and `labs/` that path does not exist. The indexes at the course root were already correct.
- Evidence: The link walk on 9 Dec 2026 listed each nested page as missing `css/course.css`. `courses/15-scientific-research-publication/css/course.css` exists and imports the shared course sheet.
- Root cause: The generator wrote a root-relative stylesheet href into nested pages.
- Correction: Nested pages now use `../css/course.css`.
- Test: A later browser open of Course 15 lesson 00 returned no failed stylesheet response.
- Verification: passed for the path. The full visual of every Course 15 and 16 page was not re-shot.
- Remaining limitation: none for this path.

## AUD-006 — Course 15 linked a laboratory that does not exist

- Severity: P1
- Affected: `courses/15-scientific-research-publication/lessons/06-limitations.html`, `js/labs.js`
- Description: The lesson linked `../labs/limits.html`. The course has beam, figure, citation, and defence laboratories only.
- Evidence: The link walk reported the missing file. The beam laboratory already prints the numbers.
- Root cause: The sentence named a laboratory the registry does not have.
- Correction: The link is `../labs/beam.html`. The readout also states that shear deformation, a material limit, and a code check are omitted, which the lesson already required beside the numbers.
- Test: Not a separate browser click of that sentence. The file target exists.
- Verification: the href resolves. The readout text was not re-opened in a browser after the sentence change.
- Remaining limitation: The beam laboratory was not clicked again after the sentence edit.

## AUD-007 — Course 04 linked a directory

- Severity: P2
- Affected: `courses/04-linear-algebra-numerical-methods/lessons/15-project.html`
- Description: The lesson linked `../samples/`, which has no index page.
- Evidence: The link walk could not open that path as a file. `samples/chain_displacement.png` is in the folder.
- Correction: The link is the displacement figure.
- Verification: the file exists. It was not opened in a browser.

## AUD-008 — The laboratory stage was an empty dark box with a label on the drawing

- Severity: P2
- Affected: `src/learn/laboratory.js`, `courses/01-engineering-foundations/css/course.css`
- Description: Every laboratory drew the words "Engineering instrument" over the figure, and the stage min-height of 68vh left empty space under an SVG. Canvas views were also forced to `height: auto`.
- Evidence: The shear laboratory at 1440 px, after the repair, shows the curves at the size of the SVG and the result beside them. The name overlay is gone.
- Correction: The page heading names the laboratory. SVG keeps its viewBox. Canvas and WebGL keep a height from 16rem to 32rem. On a narrow screen the lead sits above the result.
- Test: Shear station 2 m reads 8.00 kN and 16.00 kN m. Station 4 m reads -4.00 kN and 8.00 kN m. Reset returns the station to 2.
- Verification: passed for that laboratory on 9 Dec 2026 in headless Chrome.
- Remaining limitation: The other 174 laboratories were not each clicked.

## AUD-009 — Lesson progress sat on top of the figure and repeated Continue

- Severity: P1
- Affected: `src/learn/course-boot.js`
- Description: The progress block was inserted between the stand and the figure, and it repeated the header Continue control.
- Evidence: The 1440 px shot of lesson 04, before the repair, showed two Continue controls and the figure below the progress text.
- Correction: If the visual is already in the article, the progress block follows it. The article does not add a second Continue link. The header link remains.
- Test: The later 390 px shot shows the joint figure directly under the stand.
- Verification: passed for that lesson. Not re-shot for all 264 lessons.

## AUD-010 — Studio map names wrapped inside a number cell

- Severity: P1
- Affected: `src/learn/learn.css`
- Description: `repeat(auto-fill, minmax(2.4rem, 1fr))` left eight room names in cells about 2.4rem wide, so "push" broke across two lines.
- Evidence: `studio-1440.png` before the repair. `studio-map-after-scrolled.png` after it.
- Correction: A row that contains `.studio-room` is a wrapping flex row. The name does not wrap.
- Verification: the later screenshot shows push, still, match, slant, two, weight, shove, and joint on one line each.

## AUD-011 — Lesson number fields used the light input colour on the night figure

- Severity: P2
- Affected: `courses/01-engineering-foundations/css/course.css`, `src/atlas/visual.css`
- Description: The course rule painted inputs with the light elevated background, including the number field inside `.visual-side`.
- Evidence: Computed style after the repair is background rgb(16, 22, 28) and colour rgb(231, 238, 243).
- Correction: Inputs inside `.visual-side` use those colours. The side sets `color-scheme: dark`.
- Verification: computed style on lesson 04. Contrast of that pair is the night text pair, about 15.5 to 1.

## AUD-012 — Lesson pages were 6 px wider than the viewport

- Severity: P2
- Affected: `courses/01-engineering-foundations/css/course.css`
- Description: Below 1180 px, `main` and `.lesson-outline` reported a scroll width 6 px above the client width. No element border box crossed the viewport.
- Evidence: At 768 px, scroll width 774 and client width 768 before the repair, then both 768.
- Correction: The outline clips horizontal overflow below 1180 px.
- Verification: the 768 px measurement after the repair. Checked on lesson 04, not on every lesson.

## AUD-013 — Course 12 pymoo import on Python 3.15

- Severity: P1 for a local Python 3.15 run. Not a new defect. Same as AUD-002.
- Evidence: `node --test` on 9 Dec 2026, after the repairs, still fails `course Python files run` and `the notebooks execute away from the Academy page` with `ModuleNotFoundError: No module named 'pymoo'`.
- Correction: none. The tests were not weakened.
- Test: The Course 12 virtual environment, Python 3.12.15 with pymoo 0.6.2, ran `pytest -q` in the integration tree: 20 passed in 10.25 s.
- Verification: the 3.15 failure remains. The 3.12 run passed. GitHub Actions pins Python 3.12 and was not re-run from this machine before the push.

## AUD-014 — README line endings fail one assertion

- Severity: P3. Pre-existing.
- Description: `test/balance.test.js` expects the README to start with a line feed. The file starts with a carriage return plus line feed.
- Evidence: The same `node --test` run fails `the readme boards quote the count the rooms state`.
- Correction: none. The line endings were not rewritten to satisfy the assertion.
- Verification: still failing. Not treated as a pass.

## AUD-015 — No supplemental AI module is in this repository

- Severity: note
- Description: The release was asked to count supplemental AI learning modules. A file-name search found none. The future-readiness package was not copied in.
- Verification: inventory is zero. A hosted model is not claimed.

## AUD-016 — Solver tests that cannot run here

- Severity: note
- Evidence: Course 08 pytest on Python 3.15: 3 passed, 7 skipped. Six skips are "CalculiX ccx is not installed". One is missing `openseespy`. Course 09: 13 passed, 1 skipped, missing `openseespy`. Course 10: 5 passed, 3 skipped, CalculiX ccx is not installed. `ccx` is not on PATH.
- Correction: none. A missing solver is a skip, not a pass and not a formula change.

## AUD-020 — Pathways 03 to 12 were labelled partly open after their courses were published

- Severity: P1
- Affected: `src/learn/map.js`, homepage, catalogue, pathway page, course pages, README, and the pathway badges
- Description: The registry kept `publication: "partial"` for pathways 03 to 12. The pages repeated "partly open". The courses on those pathways are published and each pathway has a destination.
- Correction: All twelve pathways are `available`. Badges say "Pathway status: Available now". Scope limits stay in the purpose text. They are not a closed-pathway badge.
- Test: `node --test` on status, catalogue, home, learn, progress, and courses 05, 08, and 14. 72 passed.

## AUD-018 — Pathway status was read as the course status

- Severity: P1
- Affected: `courses.html`, `pathways.html`, `index.html`, `README.md`
- Description: Catalogue groups and the course map used the pathway badge "Partly open" above courses whose own publication is available. Pathways 11 and 12 are partial in `map.js`, with hrefs to Courses 15 and 16. They are not planned. The registry was not rewritten to match a table that disagreed with the file.
- Correction: Course badges say "Course status: Available now". Pathway badges say "Pathway status: Available now" or "Pathway status: Partly open". The course filter no longer offers a pathway value.
- Test: `node --test test/status.test.js test/catalogue.test.js test/home.test.js` after the edit. The status file passed. Catalogue and home passed in the same run as the course 05 and 08 files.
- Remaining limitation: Not every lesson was re-opened in a browser after the badge change.

## AUD-019 — Display headings used a line-height below 1

- Severity: P1
- Affected: `src/atlas/atlas.css`
- Description: `.atlas-display` used line-height 0.98 and letter-spacing -0.03em. Pathway rows used an auto column that could collide with a long title.
- Correction: Line-height 1.12, letter-spacing -0.015em, and a wrapping grid column. No overflow hidden.
- Remaining limitation: Eight widths were not re-shot for all 264 lessons in this pass.

## AUD-017 — Notebooks were parsed and not executed

- Severity: note
- Evidence: 27 notebooks, 31 code cells, 0 syntax errors under Python `ast`. Jupyter, nbclient, and IPython are not installed in the default interpreter or the Course 12 environment. The Course 12 notebook execution inside `node --test` is the pymoo failure in AUD-013.
- Verification: syntax only, except where `node --test` already tried to execute a notebook.
