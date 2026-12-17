# Academy architecture and UX review

Reviewed 17 Dec 2026 from the Slice 01 workspace, after reading the registry, the lesson boot path, the visual plan, the laboratory boundary, and the page shell. No palette, type, or layout change is proposed here. This note is the baseline later slices must extend.

## 1. Canonical data ownership

`src/learn/map.js` owns the public catalogue: courses, lessons, laboratories, pathways, dossier links, and the planned interactive campaigns. Course prose lives in static HTML. Numerical teaching models live in each course's `js/` module and, where a local check exists, in a Python twin. Research numbers live in `src/learn/research.js` and the dossier pages. They are copied, not recomputed, by the Academy.

A sentence that learners see must be generated from `map.js` or tested against it. Slice 01 did the second. The index HTML is still hand-maintained. The next risk is a lead edited in one place and not the other. A later slice should render the three knowledge rows from the registry, and keep the HTML as the no-JavaScript copy only if a test still compares them.

## 2. Registry and routes

There is no build and no router. GitHub Pages serves the files.

| Surface | File | Data |
| --- | --- | --- |
| Home | `index.html` | Static, plus `src/learn/home.js` for the record |
| Catalogue | `courses.html` | Static rows that must match `COURSES` |
| Pathways | `pathways.html` | Static rows that must match `PATHWAYS` |
| Course | `courses/<folder>/index.html` | Static, plus `course-boot.js` for progress |
| Lesson | `courses/<folder>/lessons/*.html` | Static, plus the course `course.js` and `mount.js` |
| Laboratory | `courses/<folder>/labs/*.html` | Static shell, behaviour in `labs.js` |
| Research | `research.html` and `research/<slug>/` | Generated or checked by `research-html.js` against `PROJECTS` |
| Studio | `studio.html` | `src/rooms.js`, `src/stage.js`, `src/balance.js` |
| Learning record | `learning.html` | `src/learn/home.js`, `view.js`, `engine.js` |

`pathwayOf` assigns each course to exactly one pathway. That is a catalogue fact, not a claim that the pathway contains the course's prerequisites.

## 3. Data structures

A course has `id`, `folder`, `title`, `lead`, `publication`, optional `home`, `recommends`, `requiredPrerequisites`, `recommendedReview`, `advancedContext`, and `lessons`. `recommends` is the required course ids only. Each knowledge item is `{ course, competency }` where `course` may be null for arithmetic.

A pathway has `id`, `title`, `publication`, `href`, `courses`, `purpose`, `entryLesson`, `outsideScope`, and `nextStep`. Publication `available` means the pages exist.

`RESEARCH` entries are published dossiers: `id`, `title`, `href`, `publication: "available"`, `kind: "dossier"`. `CAMPAIGNS` entries are the same studies with `publication: "planned"`, `kind: "campaign"`, and no `href`.

## 4. Prerequisite and competency representation

The three lists are the competency model. They are not enforced as locks. `view.js` and `course-boot.js` say the lesson stays open if the learner skips ahead. That is deliberate. The page's job is to name the missing competency, not to hide the lesson.

`externalRequiredIds` derives the courses a pathway depends on but does not list. The pathway page prints that sentence. It does not insert those courses into `path.courses`.

## 5. Visual scene selection

`src/atlas/visual/mount.js` inserts one `section.visual-studio` on a lesson. `sceneFor` in `src/atlas/visual/plan.js` maps `(courseId, lessonId)` to a scene id. `scenes.js` draws it. The panel does not mark the lesson.

Slice 01 did not change `sceneFor`. Courses 02, 07, 08, 09, 10, 15, and 16 still share one scene across lessons whose objects differ. That remains the main visual-architecture debt. New scenes should be new ids in `sceneFor`, reusing the existing slider and readout, not a new library.

## 6. Laboratory boundary

A laboratory page is one of three machines, and the callout must say which:

1. Browser JavaScript evaluates a closed form or a small algorithm.
2. A Python file runs only when the student executes it.
3. CalculiX, OpenSeesPy, Gmsh, and pymoo are not running in the page.

`node --test` does not move a slider. A laboratory change is unfinished until a test or a recorded browser action checks the number the readout shows.

## 7. Page shell and navigation

Editorial pages are light. Laboratories and `studio.html` are dark. Homepage tokens live on `body.calm` in `src/calm.css`: paper `#f6f1e7`, ink `#1c1917`, accent `#0056d2`, Geist for sans, a serif stack for display. Course pages use `src/style.css` and `courses/<folder>/css/course.css`. Do not add a second palette.

The site header repeats Home, Courses, Learning paths, Laboratories, Your learning, Studio, Research, About. "Laboratories" in that header points at `studio.html`, which is the forty-room gallery, not the course laboratories. That name collision is a navigation defect to fix in a later slice by wording, not by a new visual system.

Slice 01 added pathway sentences inside the existing list. It did not add a stylesheet. The new paragraphs inherit the sheet type. The link that used to say "Begin at the first lesson" now says "Open this path's first lesson", because several of those lessons are not where a new student should start. The hero still points at Course 01.

## 8. Progress and learner state

All of this stays in the browser.

| Key | Meaning |
| --- | --- |
| `academy-course-01` through `academy-course-16` | Lesson ids marked complete |
| `academy-learn-v1` | Visits, mastery, review queue |
| `studio-arrows-cleared` | Cleared Studio rooms |
| IndexedDB `academy-record` | A mirror, not an account |

A mark requires numeric and choice checks to pass (`src/learn/check-gate.js`). Explain boxes do not gate the mark. A Studio clear does not mark a lesson. There is no server grade.

## 9. Assessment and feedback

`judgeNumeric` accepts a tolerance, a reversed sign, and a factor-of-1000 unit error. A miss on a hidden check must not print the expected value. Lesson 04 now keeps 7.321 kN, 8.966 kN, and 3.536 kN inside `<div id="worked-solution" hidden>` until a correct cable-B check or the Show button. Reset hides that block and clears the forms. The equilibrium function was not edited.

An explain box still passes on character count. The course panel and the README say that this is a written response, not an oral defence. The rubric for a defence is in `docs/ASSESSMENT_AND_COMPETENCE_FRAMEWORK.md` and is not yet an instrument the site scores.

## 10. Reuse

Reuse these, rather than adding parallel copies:

- `know(course, competency)` and the three lists in `map.js`.
- `mount.js` plus a new scene id.
- The laboratory callout sentence and `labs.js` boot keyed by `data-lab`.
- `judgeNumeric` / `missWithoutAnswer`.
- The light editorial shell and the dark laboratory shell.

Do not create a second course registry, a second progress key, or a second research number store.

## 11. Accessibility and responsive layout

Skip links and `lang="en-GB"` are already on the pages. Range inputs in the working tree have visible labels. `hidden` removes the worked solution from the accessibility tree until reveal. Several stylesheets already have `prefers-reduced-motion: reduce` and breakpoints around 640 to 800 px. A new control must be reachable by keyboard, usable with a finger, and still readable when motion is reduced. Slice 01 did not add animation.

## 12. Performance and dependencies

The site has no build. three.js and Geist are vendored. The browser does not download pymoo. CI (`.github/workflows/test.yml`) uses Node 22 and Python 3.12, installs every course `requirements.txt`, and also installs `openseespy` and CalculiX. pymoo is declared as `pymoo>=0.6.1.5` in Course 12. It is not pinned to 0.6.2 in that file. Python 3.15 has no Windows wheel for pymoo. That is an environment fact, not a reason to drop the test.

## 13. Risks for later slices

- Editing a lead in HTML and not in `map.js`, or the reverse.
- Treating `recommends` again as "every earlier course".
- Mounting one scene on a lesson whose object is different.
- A laboratory button that claims to run CalculiX or pymoo in the browser.
- A mark, an explain box, or a cleared room described as a qualification.
- A pathway "start" link that skips Course 01.
- A pull request that restyles `calm.css` while a curriculum slice is open. Pull request 2 is that kind of branch. It was not merged.

## 14. Evolution sequence

1. Keep Slice 01's registry as the source of truth. Do not add a second prerequisite file.
2. Courses 01 and 02: zero-knowledge lessons, one scene per new object, checks that do not show the target first.
3. Render the knowledge rows from `map.js` so the HTML cannot drift.
4. Split `sceneFor` for Course 07, then 08, 09, and 10.
5. Give published laboratories a control only where the lesson already states a range, and test the readout.
6. Only after those, decide whether the header word "Laboratories" should say "Studio" so it is not confused with course laboratories.

Each of those is a separate slice. None of them replaces the palette.
