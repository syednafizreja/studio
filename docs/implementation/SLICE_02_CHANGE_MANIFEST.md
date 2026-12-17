# Slice 02 change manifest

Base: `origin/main` at `af45ad161a0d76d58b67721c83847f8a2f7d57a0`.

Branch: `feature/beginner-foundations-01-02`.

Worktree: `C:\Users\ASUS\Research\studio-slice-02\workspace`.

The original checkout `C:\Users\ASUS\studio` was not edited.

## New modules

| Path | Role |
| --- | --- |
| `src/learn/beginner/dom.js` | Panel helpers: fields, status, axes, focus note |
| `src/learn/beginner/widgets.css` | Panel layout. Uses the existing colour tokens |
| `courses/01-engineering-foundations/js/teach.js` | Course 01 panels. Calls `foundations.js` |
| `courses/02-python-engineering/js/teach.js` | Course 02 panels. Calls `barbench.js` |
| `test/beginner.test.js` | Conversions, equilibrium, rejected rows, and panel presence |

## Wired pages

Course 01 `js/course.js` mounts a panel on each of the 9 lessons and on the vector laboratory.

Course 02 `js/course.js` mounts a panel on each of the 14 lessons. `js/labs.js` mounts a panel on each of the 8 laboratories.

Each page keeps its existing sections, checks, and progress key. The new markup is one sentence and one empty `div[data-beginner]`.

## Test repair

`test/learn.test.js` walks files inside `src/learn/`, including a new folder. The em dash and en dash assertions are unchanged. A folder no longer makes `readFileSync` throw.

## Left out on purpose

Test runs rewrote sample PDFs, `shell.svg`, `beam.svg`, `run_meta.json`, `results.json`, and `factors.json`. Those paths were restored to the merged commit and are not part of this slice.

No change to `src/calm.css`, `DESIGN.md`, `studio.html`, `src/site.css`, or `src/learn/laboratory.js`. Pull requests 2 and 4 are untouched.

No new course. The lesson counts stay 9 and 14.
