# Final release report

Date: 9 Dec 2026. Author: Syed Nafiz Reja Hasib.

Public repository: https://github.com/syednafizreja/studio

Public site: https://syednafizreja.github.io/studio/

This report is the evidence record. A line is included only where the check was run. Publication is claimed for the commits named in the deployment section. The HTML and scripts are `b437c74`. Pages has built the later documentation commits on top of that tree.

## Product

The Academy is a no-build static site. GitHub Pages serves the main branch root. `.nojekyll` is present so Jekyll does not process the tree.

The shell is the Living Engineering Atlas: porcelain learning pages, a night instrument for the homepage beam and the lesson figures, and the existing dark laboratories and Studio. One registry, `src/learn/map.js`, supplies courses, lessons, laboratories, and pathways.

## Inventory

16 courses, 264 lessons, 175 laboratories, 12 pathways, 7 research dossiers, 0 supplemental AI modules, 40 Studio rooms. Pathways 01 and 02 are available to begin. Pathways 03 to 12 are partly open. Research entries in the learn map stay `planned` because the interactive campaign is not a page on this site.

## Design features that shipped

- Homepage beam calls `repro.js`. It does not contain a second formula.
- Catalogue filters and a course map.
- Pathways page generated from the registry.
- Lesson visual on each of the 264 lesson pages, using the course module named in `src/atlas/visual/plan.js`. Shared scenes are topic clusters, not 264 separate simulations.
- Laboratory bench around the existing laboratory drawings. The drawing and the calculation stay in the course script.
- Studio map names on one line. Room order and `studio-arrows-cleared` unchanged. The hint in `src/app.js` is the only studio script edit.

## Coverage, stated as what was actually opened

Lesson visuals: every lesson has a plan and a mount. Browser interaction was done for Course 01 lesson 04, and earlier passes opened Course 05 lesson 06 and one lesson each in Courses 11 to 14. The other lessons were not each clicked.

Laboratories: 175 pages are in the registry and on disk. Browser interaction in this pass: Course 02 functions, Course 05 shear and moment, Course 07 mesh, Course 07 beam, Course 09 free vibration. The other laboratories were not clicked.

Studio: all 40 rooms were cleared through the Try button in headless Chrome, using vectors that `judge` accepts. The helper that set the vector was injected by the test server and is not in the shipped file.

Research: all seven dossiers opened. Stored ShellBench medians 0.0566346 and 0.143377 are still the figures on the page. In-sample language, synthetic labels, and screening limits were present. They were not recomputed.

## Tests and versions

| Check | Result |
| --- | --- |
| `node --test` on Node v26.13.0 | 213 tests, 210 passed, 3 failed |
| README CRLF assertion | failed, pre-existing, not edited |
| Course 12 on Python 3.15.0 | failed, no pymoo wheel, not edited |
| Course 12 pytest on Python 3.12.15, pymoo 0.6.2 | 20 passed in 10.25 s |
| Course 08 pytest, Python 3.15.0 | 3 passed, 7 skipped |
| Course 09 pytest, Python 3.15.0 | 13 passed, 1 skipped |
| Course 10 pytest, Python 3.15.0 | 5 passed, 3 skipped |
| Notebook syntax | 27 notebooks, 31 code cells, 0 syntax errors |
| Notebook execution | not run. Jupyter is not installed |
| Chrome | 158.0.8127.108, headless, local |

The GitHub workflow pins Node 22 and Python 3.12. This machine ran Node 26 and Python 3.15, plus the Course 12 environment on 3.12. The Actions run is recorded in the deployment section only after it is seen.

Skipped solver tests: CalculiX `ccx` is not installed (Course 08, six tests; Course 10, three tests). OpenSeesPy does not import (Course 08, one test; Course 09, one test).

## Accessibility and performance

Recorded in `docs/FINAL_PLATFORM_QA.md`. Short form: homepage contrast about 14.12 to 1, skip link and solid focus outlines, no empty link names on the homepage sample, no heading jumps on the 1440 px sample. A screen reader was not used. Largest Contentful Paint was not captured. The local homepage load event was 109 ms in headless Chrome. That number is synthetic. It is not field data.

## Unresolved limitations

- Python 3.15 cannot import pymoo. The two Course 12 checks fail locally and pass in the 3.12 environment.
- The README assertion fails on CRLF. Line endings were not changed.
- CalculiX and OpenSeesPy were not available, so those tests stayed skipped.
- Notebooks were not executed.
- Not every lesson and not every laboratory was clicked.
- Screen reader behaviour was not tested.
- The homepage remains long because the existing tests require those sections.

## Files not staged

- `docs/SOURCE_AND_EVIDENCE_REGISTER.md`
- Untracked planning notes already in `docs/` (`ACADEMY_VISION.md` and the other planning files, including `docs/project-deep-dives/`)
- `courses/02-python-engineering/samples/tie_response.pdf`
- `courses/02-python-engineering/samples/tie_stress.pdf`
- `courses/06-computational-geometry/samples/shell.svg`
- The nested `studio/` directory in the checkout
- Screenshot folders under `docs/design/review`

## File-level manifest

Compared with the checkout at `bc9706deac961323140ea88dea36253de03cad15`, the integration tree had 318 changed files and 38 new files, excluding the three sample artifacts above and excluding `docs/studio` from that automatic count because the comparison skipped a directory named studio. `docs/studio/STUDIO_INTERACTION_AUDIT.md` and `docs/studio/STUDIO_VISUAL_DESIGN.md` are part of the release.

New paths:

- `.nojekyll`
- `learning.html`, `pathways.html`
- `docs/design/` direction, system, catalogue, architecture, phase 1 report, phase 3 report, change manifest
- `docs/laboratories/` design standard and inventory
- `docs/visual-learning/` map, coverage, component notes, teaching standard, phase 2 report
- `docs/studio/` interaction audit and visual design
- `docs/FINAL_DESIGN_REVIEW.md`, `docs/FINAL_PLATFORM_QA.md`, `docs/FINAL_RELEASE_REPORT.md`
- `docs/COMPREHENSIVE_AUDIT_AND_REPAIR_LOG.md` updated
- `docs/decisions.md` updated
- `src/atlas/` tokens, atlas CSS, visual CSS, beam model, beam stage, figures, meta, and `visual/` kit, mount, plan, scenes
- `scripts/assemble_atlas.mjs`, `atlas_courses.mjs`, `review-atlas.mjs`, `wire_visual.mjs`, `write_lab_inventory.mjs`, `write_visual_map.mjs`
- `test/atlas.test.js`, `test/visual.test.js`

Changed, in addition to the lesson and laboratory HTML that received the visual mount or the stylesheet repair: `index.html`, `courses.html`, `research.html`, the seven research dossier pages, `src/app.js`, `src/learn/` (catalogue, home, laboratory, course-boot, learn.css, view or the research writer, as listed by the commit), course CSS and course scripts touched by the bench or the Course 15 readout, and the tests that moved pathway assertions onto `pathways.html`.

The commit's own name list is the authoritative manifest. If a path above is absent from `git show --name-only` for the release commit, the commit wins.

## Deployment

Base before this release: `bc9706deac961323140ea88dea36253de03cad15` on `main` and on `origin/main`. The fetch before the commit found no newer remote commit.

Remote: `https://github.com/syednafizreja/studio.git`

Site files: `b437c74f921b41a2fe18e7e1115c13ec4a1904be`

That commit changes 359 files, 11091 insertions and 364 deletions, on top of `bc9706d`. It is the commit that contains the pages. This paragraph is a documentation commit on top of it and does not change HTML, CSS, or JavaScript.

Push: `bc9706d..7917ef3` to `origin/main`. No force push.

Actions: test run [48114639763](https://github.com/syednafizreja/studio/actions/runs/48114639763) completed with success on `7917ef3dc5d84e94a948d6e17be2ac3de43eacb5`. Pages run [48114638247](https://github.com/syednafizreja/studio/actions/runs/48114638247) completed with success on the same SHA.

Pages API: status `built`, commit `7917ef3dc5d84e94a948d6e17be2ac3de43eacb5`, error null, duration 33387 ms. Created 2026-12-08T17:08:31Z.

Live check after that build: `https://syednafizreja.github.io/studio/` returned 200 and contains "Understand the forces" and `beam-stage`. `courses.html`, `pathways.html`, Course 01 lesson 04, the shear laboratory, `studio.html`, and the ShellBench dossier returned 200. Lesson 04 links `atlas/visual/mount.js` and `atlas/visual.css`. ShellBench still shows `0.0566346` and the word screening. `src/atlas/visual/mount.js` returned 200 and contains `visual-studio`.

A second documentation commit, `609f58634b9d8976e5f95eb1fa427b5a7f7c1f76`, records the check above. Test run [48115561216](https://github.com/syednafizreja/studio/actions/runs/48115561216) succeeded. Pages run [48115559228](https://github.com/syednafizreja/studio/actions/runs/48115559228) built that SHA. The Pages API reported status `built` and error null.

Recheck on 9 Dec 2026, with `origin/main` at `609f586`: the homepage, catalogue, pathways, learning page, research hub, Course 01 lesson, shear laboratory, Studio, ShellBench, Course 12, Course 14 invariants laboratory, Course 15 lesson 00, and Course 16 count laboratory returned 200. Course 15 lesson 00 links `../css/course.css`, and that file returned 200. Lesson 06 links `labs/beam.html` and does not link `labs/limits.html`. Geist returned 200. `git pull` was already up to date. No force push.

The HTML and scripts remain `b437c74f921b41a2fe18e7e1115c13ec4a1904be`. This sentence does not change them.
