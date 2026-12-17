# Slice 01 implementation report

Isolated workspace: `C:\Users\ASUS\Research\studio-implementation-2026-12-17\workspace`

Detached HEAD: `e9c2e58c97f16a8236a95af8429126d0ce0477d6`

Original checkout: `C:\Users\ASUS\studio`, still at that commit, still with 140 porcelain entries, and not edited by this slice. Nothing was committed, pushed, or deployed.

## Where else the repository might have been

`E:\` is present (volume "Daily Life"). Its top level is `$RECYCLE.BIN`, an empty `qwen` directory, and `Researcher007` (Obsidian notes, no `.git`). No directory named `studio` and no Studio `.git` were found. There is no second Studio checkout on E: to merge.

GitHub `main` is `e9c2e58c97f16a8236a95af8429126d0ce0477d6`. Other branches:

| Branch | SHA | Relation to main |
| --- | --- | --- |
| `cursor/studio-room-card-5343` | `e7bfc143324ca89dd73a79264292db8ee767b5e9` | Open pull request 4. Touches `studio.html`, `src/site.css`, `src/learn/laboratory.js`. Not merged. |
| `cursor/homepage-serif-tokens-fe22` | `339757103bac8dae5d7b9648dc779818b90b187e` | Open pull request 2. Touches `DESIGN.md` and `src/calm.css`. Not merged. |
| `cursor/calm-site-chrome-5343` | `85704466800452b6fa1044edfa534d77cae71981` | Pull request 3, already merged as the current main. |
| `cursor/studio-academic-shell-fe22` | `2ba8266b8fb7ef0e3f4f942f8cf099517941cca7` | Pull request 1, already merged. |

Latest Actions on main: the test workflow and the Pages deployment for `e9c2e58` both succeeded on 16 Dec 2026. Pages status is `built` from `main` at `/`. Those open pull requests are interface work and were left untouched. This slice does not change colour or type.

## Traceability

| Finding | Source evidence | Correction | Files | Verification |
| --- | --- | --- | --- | --- |
| ED-1 Course 09 overclaim | Live stand "nonlinear seismic analysis of structural systems". Lessons include one oscillator, modes, a spectrum, hysteresis, and a small OpenSeesPy history. | Lead, stand, catalogue row, and README name that classroom scope and keep the exclusions. | `map.js`, Course 09 index, `courses.html`, `README.md`, visual-map lead line | `slice01` lead test. The hysteresis lesson title is unchanged. |
| ED-1 Course 10 overclaim | Live stand "finite element shell analysis and buckling". Lessons run from curvature and force density through linear buckling and a geometric nonlinear lesson. CalculiX is a local deck. | Lead names those topics and says a local CalculiX run is not a design-code check and not ShellForm. | `map.js`, Course 10 index, catalogue, README, visual-map lead | `slice01` lead test. |
| ED-2 Course 13 overclaim | Stand promised life-cycle assessment and low-carbon structural design. The project is a synthetic member screen. | Lead, stand, and "you will be able to" say teaching factors, not EPDs, and not a building life-cycle assessment. | `map.js`, Course 13 index, catalogue, visual-map lead | `slice01` lead test. The factors paragraph on the index remains. |
| ED-3 Contradictory prerequisites | Course 12 had four lists. Course 15's lesson said Courses 01 to 14 while the registry said 01, 02, 05, 14. Course 16's lesson said 09 to 15 while the registry omitted 14. | `requiredPrerequisites`, `recommendedReview`, and `advancedContext` on every course. Indexes and first lessons use those strings. `recommends` equals the required ids only. | `map.js`, 16 indexes, 16 first lessons, four prerequisite pages | `slice01` graph test. No cycle. Course 12 required ids are 01, 03, 05. |
| ED-4 Pathways are not routes | Pathway 01 omitted Course 02. Pathway 04 paired Course 05 with Course 10. | Each pathway keeps its course list and gains `outsideScope` and `entryLesson`. The page says available is not complete coverage. | `map.js`, `pathways.html` | `slice01` pathway test. Pathway 01 external id is 02. |
| ED-5 Lesson 04 answer leak | 7.321, 8.966, and 3.536 were readable before the check. | Those tokens sit only in `<div id="worked-solution" hidden>`. A correct cable-B check or the Show button reveals it. Try again hides it and clears the forms. The miss text still withholds the value. | Lesson 04 HTML, Course 01 `course.js` | Existing lesson 04 order test, plus `slice01` visibility test. `workedJoint()` unchanged. |
| ED-8 Dossiers marked planned | `RESEARCH` dropped the href and set `planned`, while `research.html` publishes seven studies. | Dossiers are `available` with `research/<slug>/index.html`. `CAMPAIGNS` is a separate `planned` list with no link. The learning map links dossiers and labels campaigns as not a reproduction. | `map.js`, `view.js`, `home.js`, `test/research.test.js` | Research test and `slice01` dossier test. Research numbers were not edited. |
| README destinations | The autolink sentence could be read as "The Academy is at." with the URL stripped. | Explicit Markdown links for the site, Studio, pathways, the learning record, and the research hub. | `README.md` | `slice01` README assertions. |
| Assessment truth | Courses 15 and 16 said the oral defence is the prose in the last lesson. Explain boxes pass on length and do not gate the mark. | Those two sentences now say the box is a short written response and is not an oral defence. The course panel and the README say the same. No new grade was added. | Two `assessment.html` files, `view.js`, `README.md` | Wording is in the files. The character-count grader was not changed. |

## Prerequisite decisions that are judgements

Course 09 does not require Course 07 to begin. The first derivation is Newton's second law on one mass. Course 07 is review before the multi-degree lessons. The first lesson was rewritten to say that, so it no longer lists Course 07 as required previous knowledge.

Course 05 does require Course 04. The first statics lesson asks for two equations for two reactions. Courses 02 and 03 stay as review.

Course 16 requires only Course 15 to open lesson 00. Courses 09 to 13 are review before the lesson that reads each of them. That is narrower than "Courses 09 to 15", and it is the reading the lesson actually does on the first page.

## Behaviour checked

On Python 3.15, `node --test` was 237 passed and 2 failed. Both failures were Course 12 importing pymoo. That result is not a pass.

On Python 3.12.15, in `C:\Users\ASUS\Research\studio-implementation-2026-12-17\py312-test`, with pymoo 0.6.2, `node --test` was 239 passed and 0 failed, in about 350 seconds. See `SLICE_01_TEST_REPORT.md`.

Lesson 04 was not clicked in a browser during this review. The hidden attribute and the reveal and reset functions are covered by `test/slice01.test.js`.

## Independent review

`git apply --check` and `git apply --check --whitespace=error` of `SLICE-01.patch`, run from `C:\Users\ASUS\studio`, both exited 0. The original checkout stayed at 140 porcelain lines. The checkpoint hash stayed `7b79e7c7c70e6ed4a193db2c2efa614ab6fc1aa5d7da3092998c24e553d8d3f7`.

Course 09, 10, and 13 stands match their lesson lists. Required, review, and later lists agree between the registry, the index, and lesson 00. The required graph has no cycle. All twelve pathways remain available. Research numbers were not edited. Lesson 04 keeps the three tensions inside the hidden solution.

One wording fix was made during review. Pathway rows said "Begin at the first lesson" and linked that path's own first lesson, including Course 06. The link target is unchanged. The label is now "Open this path's first lesson". The hero still starts a new student at Course 01.

The test run rewrote two Course 02 PDFs and `courses/06` `shell.svg`. Those bytes were copied back from the original checkout. `__pycache__` directories from the run were deleted.

## Patch

`deliverables/SLICE-01.patch` is the pre-review checkpoint. It was not overwritten.

`deliverables/SLICE-01-reviewed.patch` is the diff from the original checkout's working tree to this workspace after the review. `deliverables/inherited-tracked.patch` remains the older 131-file tree against `e9c2e58`. Apply the inherited state first, then the reviewed patch. Do not apply either patch onto the original checkout until that checkout is chosen as the integration target.
