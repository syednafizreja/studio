# Foundation learning and assessment manifest

Branch `feature/foundation-learning-assessment`, parent `ff37c02231dbf54b558ea48a4f9014316d3f2a3c`. One pull request. Not merged.

## Changed

| Path | Role |
| --- | --- |
| `src/learn/bank.js` | Optional item metadata, a near sentence on choices, stable ids on each pair |
| `src/learn/bank-01.js` | Independent follows, retrieval, Course 01 transfer |
| `src/learn/bank-02.js` | Independent follows, retrieval, Course 02 transfer |
| `src/learn/engine.js` | Third miss stays put. Explicit reveal. A stored miss count of 3 is kept |
| `src/learn/judge.js` | Fault notes that are discarded if they contain the formatted target |
| `src/learn/view.js` | Near-worked disclosure, reveal button, practice section, unscored textarea |
| `src/learn/course-boot.js` | Reveal action. Practice only on lesson 08 and lesson 13, in memory |
| `src/learn/learn.css` | Textarea uses the existing field colours |
| `test/learn.test.js` | Third miss expects `near`, then an explicit reveal |
| `test/foundation-practice.test.js` | Ids, hidden targets, diagnostics, equilibrium, bar cross-check, no new key |
| `docs/education/FOUNDATION_PRACTICE_AND_FEEDBACK_STANDARD.md` | Practice and feedback rules |
| `docs/education/FOUNDATION_ASSESSMENT_AND_TRANSFER_RUBRICS.md` | Records and the two rubrics |
| `docs/design/FOUNDATION_ASSESSMENT_UX.md` | Placement, keyboard, and the unscored box |
| `docs/implementation/FOUNDATION_LEARNING_ASSESSMENT_REPORT.md` | What shipped |
| `docs/implementation/FOUNDATION_LEARNING_ASSESSMENT_TEST_REPORT.md` | Suite and browser evidence |
| `docs/implementation/NEXT_IMPLEMENTATION_SEQUENCE.md` | Slice 04 is on this branch and is not merged |
| `courses/02-python-engineering/project/transfer/hanger_bars.csv` | Eight hangers, including a blank force, a zero width, and a blank modulus |
| `courses/02-python-engineering/project/transfer/study.py` | One command. It calls the two learner functions and stops cleanly while they are unfinished |
| `courses/02-python-engineering/project/transfer/test_hanger.py` | Starter checks, plus two tests that stay red until the functions exist |
| `courses/02-python-engineering/project/transfer/README.md` | Files and the exact commands |
| `courses/02-python-engineering/lessons/13-project.html` | Links the transfer files and says the page does not run them |
| `courses/02-python-engineering/exercises/RUN.md` | The same commands beside the existing install |
| `test/course02.test.js` | Runs the starter and the passing pytest selection |

## Not changed

`src/learn/map.js`, course counts, prerequisites, `src/calm.css`, `DESIGN.md`, `studio.html`, `src/site.css`, `src/learn/laboratory.js`, Courses 07 to 10, the homepage, and the banks for Courses 03 to 16. Pull requests 2 and 4 were not edited. `C:\Users\ASUS\studio` was not edited.

The full suite rewrites a few generated sample files while it runs. Those files were restored and are not part of this change. `git diff --check` is clean on the files that are committed.

Screenshots from the browser pass are outside the repository, in `C:\Users\ASUS\Research\studio-foundation-assessment\screenshots`.
