# Curriculum and prerequisite audit

Working tree and published commit `e9c2e58c97f16a8236a95af8429126d0ce0477d6`. Counts come from `src/learn/map.js` and the lesson files on disk. They match: 16 courses, 264 lessons, 175 laboratories, 12 pathways, 7 research projects.

The registry field is `recommends`. Course index pages title that list “Prerequisites” and many add a sentence beginning “This course assumes.” Those are not the same speech act. A recommendation can be skipped. An assumption cannot. This audit separates them.

## How to read the table

“Index list” is the `<dt>Prerequisites</dt>` definition on the course index. “Assumes sentence” is the body sentence where one exists. “Registry” is `recommends` in `map.js`. “Minimal required” is a judgement from the lesson objectives actually used, not a second official list. It is the correction to adopt after review.

| Course | Lessons | Registry `recommends` | Index list | Assumes sentence | Minimal required for the stated classroom object | Recommended review |
| --- | --- | --- | --- | --- | --- | --- |
| 01 Foundations | 9 | none | None named | none | Arithmetic, a right angle | none |
| 02 Python | 14 | 01 | 01 | none on the index | 01 lessons 05–06, or equivalent first program | 01 equilibrium |
| 03 Calculus | 16 | 01, 02 | 01, 02 | none on the index | 01 quantities and graphs; 02 functions enough to plot | 01 vectors |
| 04 Linear algebra | 16 | 01–03 | 01–03 | 01, 02, and 03 only | 01 vectors; 03 derivative at the level of a slope; 02 arrays | Full Course 03 project |
| 05 Statics | 16 | 01–04 | 01–04 | 01–04 only | 01 equilibrium and components; 02 enough to read a script | 04 as a solver course, not as a statics prerequisite for the first beam |
| 06 Geometry | 16 | 01–05 | 01–05 | 01–05 only | 01 coordinates; 02 Python if the student runs the scripts; 05 only for the arch-as-structure lessons | 03–04 for curvature and transforms |
| 07 Finite elements | 17 | 01–06 | 01–06 | 01–06 | 05 bar, truss, and beam; 04 linear solve and residual; 02 Python to run the checks | 06 mesh lessons before the mesh laboratory, not before the bar element |
| 08 Simulation | 19 | 01–07 | 01–07 | 01–07 | 07 bar and assembly; 05 closed forms used as checks | 06 Gmsh only for the mesh lessons |
| 09 Dynamics | 21 | 01–08 | 01–08 | 01–08, and not a prior dynamics course | 03 second-order equations and the oscillator project; 04 eigenvalues for modes; 05 for the mass and stiffness story | 06–08 are not required to start the single oscillator |
| 10 Shells | 20 | 01–09 | 01–09 | 01–09 | 05 equilibrium; 06 curves and surfaces; 07 enough to know an element result is not the shell equation | 09 dynamics is a review, not the entry ticket |
| 11 Materials | 21 | 01–10 | 01–10 | 01–10 | 05 stress and strain; 07 constitutive lesson for plane stress | 08–10 for context, not for the one-dimensional return map |
| 12 Optimisation | 21 | 01, 02, 03, 04, 05, 07, 08 | Same as registry, omits 06, 09, 10, 11 | “Courses 01 to 11” | 03 derivative; 05 beam stress and deflection; 02 Python if the project is run | 07–08 to know a solver result from a surrogate; 09–11 only for the lessons that mention dynamics, shells, and the fuse |
| 13 Carbon | 21 | 01–12 | 01–12 | 01–12 | 01 units; 05 a member force; 12’s distinction between a lower number and a feasible design | 02–11 are not required to screen two synthetic members |
| 14 Research software | 21 | 01–13 | 01–13 | none | 02 files, tests, and git | 05–13 supply examples. They are not the subject |
| 15 Publication | 8 | 01, 02, 05, 14 | 01, 02, 05, 14 | none | 05 teaching beam; 14 the idea of a checkable file | 01–02 for the habit of units |
| 16 Specialisations | 8 | 09, 10, 11, 12, 13, 15 | Same | none | The classroom course named in each lesson, read as a limit | The whole chain is not required to read one dossier |

## Where the pages disagree

### Course 12, four lists

1. `map.js` `recommends`: 01, 02, 03, 04, 05, 07, 08.
2. Index definition list: the same seven courses.
3. Index paragraph: “This course assumes Courses 01 to 11.”
4. `courses/12-engineering-optimisation/prerequisites.html`: Courses 01–04 as a group, then 05, 07, 08, 09, 10, and 11. The same page says the analytical checks do not need scikit-learn or pymoo, and the project script needs both.

A student who trusts the definition list will skip Course 06, 09, 10, and 11 and then meet lessons that refer to shells, dynamics, and a material law. A student who trusts the assumes sentence will treat eleven courses as a gate for a classroom beam. The prerequisite page is the most precise of the four, and it is also the easiest to miss.

Correction. Required: Courses 03 and 05, plus Course 02 if the student will run the project. Review, named per lesson: 04 for the linear solve, 07–08 before any sentence about a solver, 09 before a dynamic comparison, 10 before a shell comparison, 11 before the fuse comparison. Drop “assumes Courses 01 to 11” or make the lesson list match it. Do not leave both.

### Course 13, two lists and a stand that matches neither

The definition list and the assumes sentence require Courses 01–12. The heading “Prerequisites” says statics, a beam check, and the Course 12 distinction. The stand still says life-cycle assessment and low-carbon structural design. The local outcome line says the factors are not EPDs and the course is not a building life-cycle assessment.

Correction. Required: Course 01 units and Course 05’s idea of a member, plus the Course 12 sentence that a smaller objective is not automatically an acceptable design. Everything else is review. Change the stand with the outcome line, in one edit.

### Courses 09 and 10, chain longer than the first lesson

Course 09’s first lesson is why a structure vibrates. The index requires Courses 01–08, including geometry, finite elements, and CalculiX. The oscillator project in Course 03 is the mathematical predecessor. Course 10 is grouped with Course 05 on pathway 04, and the index requires Courses 01–09, including earthquake engineering.

Correction. Required for Course 09’s oscillator: Course 03 and the force idea from Course 01 or 05. Required for Course 10’s curvature and force density: Courses 05 and 06, and the element idea from Course 07 before any mesh-to-shell laboratory. State Course 09 as review on the shell path, not as a gate.

### Pathway 01 skips the programming course it depends on

Pathway 01, “Engineering and mathematical foundations,” lists Courses 01, 03, and 04. Its purpose says Courses 03 and 04 are the mathematics opened from this path. Course 03’s index lists Course 02. Course 04’s assumes sentence lists Course 02. The pathway href is the Course 01 index, not lesson 00.

### Pathway 04 is not a walk from statics to shells

Pathway 04 lists Courses 05 and 10. Course 10 assumes Courses 01–09. The local Course 10 page even says the published pathway places it with Course 05, and that the educational shell does not replace those courses. The pathway status is still “available,” which a catalogue reader takes as self-contained.

### Pathways 02, 03, and 05 through 12

Each remaining pathway lists one course, or two in the case of pathway 05 (Courses 07 and 08). The href is that course’s index. None reads local progress. Pathway 11’s purpose says publication is not offered. Pathway 12’s purpose says the studies are not rerun. Neither names lesson 00 as the start, though the course indexes exist and are the right door.

`listedPathways` in `map.js` returns `publication: "planned"` for any pathway with `home: "linked"` when the caller passes false. Pathways 03–12 set `home: "linked"`. The working-tree homepage always passes true, so the map shows them available. The published `home.js` passed a DOM test instead. Availability on the map is therefore a function of the caller, not of whether the path can be followed.

## Sequence from mathematics to research

The course order 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10 → 11 → 12 → 13 → 14 → 15 → 16 is a possible spine. It is coherent only if each course may use what the previous course actually taught.

What the early courses do teach, from their lesson titles and the Course 01 and 05 pages read for this audit:

- Course 01 teaches quantities, components, one cable joint, a first Python file, and a residual. It does not teach calculus or matrices.
- Course 02 teaches Python, NumPy, plotting, SciPy, pandas, tests, and git, on an engineering bar. It does not teach mechanics beyond that bar.
- Course 03 teaches functions through a second-order oscillator and a numerical step. That oscillator is the honest predecessor of Course 09, and it currently sits behind a prerequisite wall of Courses 01–08.
- Course 04 teaches linear systems through a stiffness project. Course 05 then rebuilds statics from loads and supports. A student can meet a beam reaction in Course 05 without having used Gaussian elimination, and the first statics lessons should say so.
- Course 06 is geometry and a mesh. Course 07 is the bar, then assembly, then a triangle. Course 08 is decks and workflows. The browser does not become CalculiX.
- Courses 09–13 each contain a real classroom model and a set of lessons about a larger research object. The classroom model is teachable. The research object is a reading with a boundary.
- Courses 15 and 16 are short critical-reading modules (8 lessons, under 4,000 words each). They do not constitute a research apprenticeship.

## Terms, notation, and return

Course 01 lesson 00 defines exercise, verified computation, and research evidence, and it defines Σ when lesson 04 needs it. Lesson 04 states the sign convention before the equations. That is the pattern later courses should match when they introduce a new symbol.

Checks against that pattern, from the inventory rather than from a line reading of all 264 files:

- Every lesson has a check. 258 lessons have a numeric check, 197 have a choice check, 12 have an explain box. Two lesson files set `data-hide-expected`.
- The explain box does not test the content of the explanation.
- Mastery items exist for every lesson, as a second question in the bank. A second question on the same page’s relation is retrieval. It is not yet transfer to a new structure.
- Course 01 lesson 03 prints a rounded dot product that does not equal the product of the rounded factors it shows (10 × 8.660 written as 86.603). See the main audit.

Concepts that should return later, and where they already can:

| Idea first met | Where it should be used again | What the registry does now |
| --- | --- | --- |
| Components and ΣF = 0 | Course 05 free-body, Course 07 assembly, Course 14 invariant lab | Taught again in Course 05. The pathway does not force the return. |
| Residual near zero means the equations written were solved | Course 07, Course 08, Course 14 | Course 01 says this. Later courses repeat the refusal. The student is not asked to compute a residual on a new problem as a gate. |
| Oscillator | Course 09 | Course 03 ends with one. Course 09 requires eight earlier courses before the student may continue it. |
| 80 MPa bar | Course 07 and Course 08 | Reused. The solids differ. See the main audit. |
| Teaching beam | Course 12, Course 15 | Reused as a manuscript object. That is a sound return if the student still has to produce the number. |

## Projects and the promised outcome

Course indexes promise a project. For Courses 01–08 the repository contains Python the student can run locally, with the repeated caveat that the browser will not run it. For Courses 09–14 the pages name OpenSeesPy, CalculiX, pymoo, or a local script and also say the page does not run them. Course 15 has a manuscript exercise on the teaching beam, not a paper. Course 16 reads stored specialisations and says the studies are not rerun.

A project outcome is honest when the student can rebuild the classroom object from the repository and can say what was not rebuilt. It is not honest when the index stand names nonlinear seismic analysis, a finite-element shell programme, or a building life-cycle assessment. The local edits repair the first two stands and leave the third.

## Correction, in one place

Add two arrays to each course in `map.js`, `requires` and `reviews`. Render both on the index, on `prerequisites.html` where that file exists, and in the pathway card. Delete assumes-sentences that do not match `requires`. Set pathway membership equal to `requires` plus the courses the pathway claims to teach, or change the pathway sentence to “theme, not a route” and link lesson 00 of the entry course.

Do this before any new lesson is written. New lessons will otherwise cite whichever of the four Course 12 lists the author had open.
