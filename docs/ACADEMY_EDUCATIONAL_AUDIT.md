# Academy educational audit

Read-only audit of the Computational Engineering Academy. No course, laboratory, style, or script file was edited for this report. Nothing was committed, pushed, or deployed.

Two copies are in scope, and they are not the same object.

| Copy | Identity | What a student meets |
| --- | --- | --- |
| Published site | `main` at `e9c2e58c97f16a8236a95af8429126d0ce0477d6` | https://syednafizreja.github.io/studio/ |
| Local working tree | Same commit, plus uncommitted edits | `C:\Users\ASUS\studio` |

GitHub Pages source is branch `main`, path `/`, status `built`. The latest Pages deployment recorded here is environment `github-pages`, id `8609121401`, created `2026-12-16T18:17:42Z`, sha `e9c2e58c97f16a8236a95af8429126d0ce0477d6`. `git ls-remote origin HEAD` returned that same sha. Local `HEAD` matches `origin/main`. The clone is shallow (one commit in `.git/shallow`). Ahead/behind against the fetched `origin/main` is `0 0`.

## Baseline that must not be overwritten

Recorded before any audit file was added:

- Branch `main`, tracking `origin/main`.
- Remote: `https://github.com/syednafizreja/studio.git` (fetch and push).
- Staged diff: empty.
- Unstaged: 131 tracked files, `+797 / −318` (`git diff --stat`).
- Untracked: `src/learn/check-gate.js` only.
- No stash entries were applied or dropped.

Recoverable snapshot, outside the repository:

- Dangling stash object `e0a019dd7b4476543a56bb13f862a7c228731c1a`, also stored as `refs/backup/pre-audit-2026-12-17`. `git stash create` does not change the index or the working files. It does not include the untracked gate file.
- Copies and manifests: `C:\Users\ASUS\Research\studio-audit-2026-12-17\` (`SNAPSHOT.txt`, `status.porcelain.txt`, `diff.stat.txt`, `working-tree-blobs.sha1.txt`, `check-gate.js`, `inventory.json`, and `live\` HTML from the public site).

The uncommitted tree is prior teaching work. This audit does not revert it and does not publish it.

## Recounted inventory

Counted from `src/learn/map.js`, `src/learn/research.js`, `src/rooms.js`, and the files on disk in the working tree. Registry and disk agree.

| Object | Count |
| --- | --- |
| Courses, all `publication: "available"` | 16 |
| Lessons | 264 |
| Laboratories | 175 |
| Pathways, all `publication: "available"` | 12 |
| Research projects in `PROJECTS` | 7 |
| Studio rooms | 40, in 5 chapters |

No registered lesson or laboratory file is missing. No extra lesson or laboratory HTML sits outside the registry. Every lesson file contains at least one `data-check`. A mastery-bank pair exists for every lesson id (`src/learn/bank-01.js` through `bank-16.js`).

Stripped visible words, tags and scripts removed: 271,688 in lessons and 19,500 in laboratories.

## What already works

These are worth keeping. They are evidence about the current text, not a claim that a graduate can practise.

- Course 01 states its entry knowledge as ordinary arithmetic and a right angle (`courses/01-engineering-foundations/lessons/00-entering.html`). It separates physical behaviour, a mathematical model, and a computer result, and it says a Studio room does not finish a lesson.
- Lesson pages use a repeated shape: objectives, required previous knowledge, an intuitive case, a formulation, a worked case, a check. That shape matches the evidence on worked examples for novices, cited below.
- Later course bodies, especially 09–16, already refuse several overclaims in prose: the browser does not run OpenSees, CalculiX, or pymoo; a passing check is not a certificate; the seven research records were not rerun.
- Course 05 distinguishes support, truss, shear and moment, axial bar, torsion, bending, and deflection as separate visual scenes (`src/atlas/visual/plan.js`).
- Numerical marking can recognise a reversed sign and a factor-of-1000 unit error (`src/learn/judge.js`).
- Progress stores a visit, a mark, and a mastery check as different states (`src/learn/progress.js`, `src/learn/view.js`).
- The forty rooms remain a separate gallery. Room guides point at lessons; they do not write lesson completion.
- Colour, type, and the editorial-versus-lab theme were not part of this audit and should stay as they are.

## What the published site still tells a new student

Fetched on 17 Dec 2026. Every URL below returned HTTP 200. Fetches confirm text. They do not move a slider.

| Journey | URL fetched | What the HTML shows |
| --- | --- | --- |
| Beginner home | `/studio/` | Page opens. |
| Catalogue and pathways | `courses.html`, `pathways.html` | Pages open. |
| Empty progress | `learning.html` | Page opens. |
| Research | `research.html` | Seven dossiers are linked. The page says the studies were not rerun and that none includes a shake-table test. |
| Studio | `studio.html` | Page opens. |
| Course 01 lesson 00 | `.../00-entering.html` | Entry lesson is on the live site. |
| Course 01 lesson 04 | `.../04-equilibrium.html` | Determinant and the values 7.321 kN and 8.966 kN appear before the only numeric check. That check is the symmetric joint, and the same page prints `= 3.536 kN`. There is no `data-hide-expected`. |
| Python, calculus, FEM indexes | Course 02, 03, and 07 indexes | Pages open. |
| Statics laboratory | `.../labs/supports.html` | Disclaimer says the page does not run Python. The HTML has no `<input>`. `labs.js` is loaded. |
| Dynamics, shells, carbon, specialisation | Course 09, 10, 13, 16 indexes | See headline findings below. |

The local lesson 04 inserts a cable-B check before the word determinant, with `data-hide-expected="1"`. That improvement is not on the public site. After that check, the local page still prints 7.321 kN, 8.966 kN, and, later, 3.536 kN.

## Findings

Severity is educational impact on a student with arithmetic and a right angle, not a count of pages.

### ED-1. The public headlines for Courses 09 and 10 promise a different course from the one the lessons teach

- Evidence. Live Course 09 stand: “From a vibrating mass to nonlinear seismic analysis of structural systems.” Live “You will be able to” is the stub “The lesson list on this page is the sequence. This overview does not add outcomes the course page does not state.” The same page’s body says the browser does not run OpenSeesPy. Live Course 10 stand: “From curved geometry and force-density form-finding to finite element shell analysis and buckling.”
- Working tree. Those two stands and the registry `lead` strings have been rewritten locally to a checked oscillator and an educational shell that is not ShellForm. The rewrite is uncommitted, so the live site still shows the broad claim.
- Impact. High. A new student, and a reviewer, will believe the course delivers nonlinear seismic analysis or a finite-element shell study.
- Correction. Publish the narrower stand only after the lesson text is checked against it. Do not leave the title “Earthquake Engineering” or “Structural Stability” to do work the stand has given up. The title can stay if the first paragraph states the classroom object in the same words.

### ED-2. Course 13 still introduces itself as a life-cycle assessment

- Evidence. Live and working tree share the stand “From material quantities and environmental product declarations to life-cycle assessment and low-carbon structural design.” The working tree changes “You will be able to” to “Screen synthetic members inside a stated boundary. The factors are not EPDs, and this is not a building life-cycle assessment.” The project link title changes locally to “a synthetic member carbon screen.” The stand does not change.
- Impact. High. The first sentence and the capability sentence disagree.
- Correction. Rewrite the stand and the “Why it matters” line so they name the synthetic member screen. Keep the refusal of a building LCA next to that sentence.

### ED-3. Prerequisite statements contradict each other

- Evidence. `map.js` stores `recommends`, and the course pages label the same lists “Prerequisites” and often “assumes.” Course 12 has four lists. The registry recommends 01, 02, 03, 04, 05, 07, 08. The index definition list matches that and omits 06, 09, 10, and 11. The following paragraph says “This course assumes Courses 01 to 11.” `prerequisites.html` lists 01–11, including 06, 09, 10, and 11, and then says the project script needs scikit-learn and pymoo. Course 13’s definition list requires Courses 01–12, while the heading “Prerequisites” says “Statics, a beam check, and the Course 12 distinction between a lower objective and a feasible design.”
- Impact. Critical for sequencing. A student cannot tell what is required from what is a review, and a pathway can be read as permission to skip.
- Correction. One required set and one recommended-review set, written once and rendered everywhere. Details are in `docs/CURRICULUM_AND_PREREQUISITE_AUDIT.md`.

### ED-4. A pathway marked available is a label, not a route a beginner can walk

- Evidence. All twelve pathways are `publication: "available"` and link to a course index. Pathway 01 lists Courses 01, 03, and 04 and does not list Course 02, which Courses 03 and 04 name as prerequisite. Pathway 04 lists Courses 05 and 10. Course 10’s index says it assumes Courses 01–09. Pathway pages do not read this browser’s progress and do not name a first lesson. `listedPathways` can relabel a pathway “planned” when `home === "linked"` and the caller passes false. The working tree’s `home.js` always passes true.
- Impact. High. “Available now” is being read as “you can start here and the path contains what it needs.”
- Correction. Either include every required course in the pathway, or name the pathway as a theme and show the real first lesson plus the courses that must come first. Do not count a pathway click as progress.

### ED-5. The published cable-joint check can be copied from the paragraph above it

- Evidence. Live lesson 04 prints 7.321 kN and 8.966 kN, then prints “Each is 5 / (2 sin 45°) = 3.536 kN”, then asks for that symmetric tension. The local file asks for cable B first and hides the expected value on a miss (`courses/01-engineering-foundations/js/course.js` with `src/learn/check-gate.js`). The local page still shows 7.321, 8.966, and 3.536 further down the same scroll.
- Impact. High for the first real equilibrium problem. The student who is stuck can satisfy the check without finishing the algebra.
- Correction. Keep the attempt before the printed solution. Move the worked numbers below the check, or behind an explicit reveal after a miss that still does not contain the target. Keep the miss text free of the target value.

### ED-6. Twelve “explain” checks pass on length, and they do not gate the lesson mark

- Evidence. `gradeExplain` in `courses/01-engineering-foundations/js/course.js` passes when the trimmed text reaches `data-min` (80, 90, 100, or 120) and then unhides `.model`. The status text is “There is no automatic mark for prose.” `checksPassed` in `src/learn/check-gate.js` inspects only `data-check="numeric"` and `data-check="choice"`. Twelve lessons carry an explain form. The scanner found `data-hide-expected` on two lesson files.
- Impact. High if these boxes are treated as an oral defence. They record that the student typed enough characters.
- Correction. Keep them as a prompt to write, and say so on the page. Do not describe a passed explain box as a defence. A defence worth recording needs a human, or a check that scores a claim the page did not already print. The proposed rubric is in `docs/ASSESSMENT_AND_COMPETENCE_FRAMEWORK.md`.

### ED-7. Several courses mount one scene on every lesson

- Evidence. `sceneFor` in `src/atlas/visual/plan.js`. Course 02: `code-force` on all 14 lessons. Course 07: `fem-bar` on all 17. Course 08: `pipeline` on all 19. Course 09: `oscillator-09` on all 21. Course 10: `shell-beam` on all 20. Course 15: `repro-beam` on all 8. Course 16: `reading` on all 8. Course 05 uses distinct scenes for the axial bar, torsion, bending, deflection, energy, and combined stress. Course 01 lesson 00 uses `sag`, which matches the washing-line paragraph in that lesson.
- Impact. High where the scene’s object is not the lesson’s object. A bar-element scene on a constant-strain-triangle lesson teaches the wrong system. Reuse of one component is fine. Reuse of one situation is not.
- Correction. See `docs/VISUAL_LEARNING_AUDIT.md`. Add scenes by splitting `sceneFor`, using the existing slider pattern in `src/atlas/visual/scenes.js`. Do not commission 264 unrelated models.

### ED-8. The learning map marks the seven research dossiers as planned

- Evidence. `RESEARCH` in `src/learn/map.js` maps every project to `{ title, publication: "planned" }` and drops the href. `renderAcademyMap` in `src/learn/view.js` prints the title and the status “Planned” and does not link the dossier. `research.html` on the live site links the seven studies and is explicit about what was not recomputed. This mapping is outside the uncommitted `map.js` hunks, so it is on the published commit as well as in the working tree.
- Impact. Medium. A student who trusts the learning map will think the research records are unpublished. The records themselves are careful.
- Correction. Point the map at the dossier pages and use the publication state those pages already earn. Keep the sentence that the studies are not rerun.

### ED-9. One day per course is a first reading, not durable competence

- Evidence. About 291,000 stripped words of lesson and laboratory text. At a novice rate of 100 words a minute, reading alone is about 49 hours. That omits deriving the checks, installing Python, running a solver when a page asks for one, the mastery bank, and any defence. Courses 15 and 16 are 3,780 and 3,513 lesson words. Courses 09–14 are a full reading load and still tell the student that the browser will not run the named solver.
- Impact. High if the schedule is published as mastery. The 8–10 hour day can be an honest first pass through a course’s pages.
- Correction. Publish two clocks with the same competence standard: a first-exposure pass, and a foundation pass in which the student can derive, implement, check, and explain. Details are in `docs/LEARNING_TIME_AND_PATHWAY_PLAN.md`.

### ED-10. A displayed product and the rounded factors disagree in Course 01 lesson 03

- Evidence. `03-components.html` states “10 × 8.660 + 0 × 5 = 86.603 kN²” and, in the next clause, “100 × √3 / 2 = 86.603 kN².” Ten times the three-decimal factor 8.660 is 86.600. The exact product rounds to 86.603. The page equates the rounded multiplication with the exact value.
- Impact. Medium in the course that is teaching significant figures. The exact line is the right one to keep.
- Correction. Show 10 × 8.660 = 86.600, and show the exact product separately as 86.603. Say which figure the check accepts.

### ED-11. The Course 07 patch and the Course 08 patch are the same axial stress and different solids

- Evidence. Course 07 lesson 11 and `data/cst_patch.json`: 2 m by 0.02 m, thickness 0.025 m. Course 08 `project/README.md`: 2 m by 0.2 m, thickness 0.0025 m. Both cross-sectional areas are 5×10⁻⁴ m², so 40 kN still gives 80 MPa. Lateral displacement is −ν ε h. With ν = 0.3 and ε = 0.0004, the Course 07 height gives −2.4×10⁻⁶ m and the Course 08 height gives −2.4×10⁻⁵ m. Course 08’s own questions page states the 0.2 m figure.
- Impact. Medium if a later page calls them one shared check. Axial stress can be compared. The lateral displacement cannot.
- Correction. Name both geometries wherever the 80 MPa check is reused, and attach the lateral figure to the height that produced it.

### ED-12. The CalculiX buckling factor is already disclosed, and it is not the Euler load

- Evidence. Course 08 lesson 09 and `questions.html` state that Windows CalculiX 2.22 printed a first factor 732.8435 on a 1000 N reference, that this is not the Euler load of about 1.028×10⁶ N, and that Ubuntu 2.21 parsed a non-finite first factor for the same deck. The page check stays with the Euler load.
- Impact. Low as a hidden error, because the page says the two numbers differ. High if a summary ever quotes 732.8435 as the critical load.
- Correction. Leave the disclosure in the lesson. Do not promote 732.8435 into a headline result.

## What this pass did not do

- No slider was dragged in a rendering engine. Laboratory behaviour is taken from HTML, from `labs.js`, and from the live `supports.html` source. A control that script injects after load, as in the Course 06 laboratories, is invisible to a search for `<input>` in the raw HTML.
- Not every one of the 264 lessons was read line by line. Every lesson and laboratory was counted, hashed into the inventory, and classified for checks, word count, scene id, and HTML controls. The findings above are the ones opened in source or on the live site.
- `node --test` was not re-run for this audit. Prior local notes say two Course 12 tests fail when pymoo is absent. That was not reproduced in this pass, so it is not entered as a new failure.
- Browser console errors, keyboard order, and screen-reader names were not exercised.

## Teaching evidence used to judge the sequence

Peer-reviewed results and product ideas are kept apart. The Academy’s own proposed twelve-part lesson shape is a design choice. It is not a finding that twelve headings raise learning.

- Worked examples in mathematics: medium average effect, g = 0.48, across 55 studies (Educational Psychology Review, 2023, “A Meta-analysis of the Worked Examples Effect on Mathematics Performance”). Correct examples outperformed incorrect examples in that review. For a student who has never met equilibrium, a completed solution before an independent problem is the supported order.
- Minimally guided discovery is a poor default for novices (Kirschner, Sweller, and Clark, Educational Psychologist, 2006). Exploration belongs after the student has a schema. Course 01’s “required previous knowledge: arithmetic and a right angle” is the right kind of sentence. A pathway that opens Course 10 from Course 05 is not.
- Fading solution steps can reduce unproductive struggle (Renkl and Atkinson, Instructional Science, 2004). A later synthesis of computer-based scaffolds did not find fading superior to scaffolds that stay available. The practical rule here is to fade the algebra, and to leave the units, the sign convention, and the “what this number is not” sentence in place.
- Experts sort mechanics problems by the principle; novices sort them by the surface story (Chi, Feltovich, and Glaser, Cognitive Science, 1981). One reused picture for a whole course trains the surface story.
- Multiple representations help when the student is shown how the diagram, the equation, and the number are the same object (Ainsworth, Learning and Instruction, 2006). An extra picture that is a different object adds load.
- Interactive simulations, defined as a model the student can change, improved science achievement against instruction without simulations (g+ = 0.62 in the SRI review reported by D’Angelo, Rutten, and Harris). The same review did not find a reliable gain for inquiry skill, and the mathematics subset was too small to lean on. A slider that changes the load and the residual is in scope. A decorative scene is a visualisation, and the review does not credit it with that effect.
- Practice tests beat restudy (g = 0.51; Adesope, Trevisan, and Sundararajan, Review of Educational Research, 2017). A 2026 Educational Psychology Review meta-analysis of classroom studies reported average effects of about g = 0.37 for retrieval, g = 0.20 for spacing, and g = 0.40 for interleaving, with moderators that mean the strategies work when the task actually requires recall. Copying a number printed above the box is not retrieval.
- Engineering problem-based programmes need assessments other than a unit test, including oral reports, and the review literature does not yet show which of those assessment designs work (NSF PAR systematic review of PBL design, facilitation, and assessment). Mathematical-modelling competence is discussed as several sub-competencies and is usually measured with non-standard tasks (Educational Studies in Mathematics, 2021, review of 75 studies). A review of modelling in undergraduate engineering argues for judging the process as well as the final number (International Journal of Engineering Education). None of these sources says that an 80-character textarea is a viva.

## Order of work after this audit is reviewed

Do not open with a visual redesign. The identity in the existing editorial theme stays.

1. Publish, as its own small change, the headline corrections already written for Courses 09 and 10, and finish Course 13’s stand so it matches the synthetic-member outcome. Include the registry `lead` strings in that same change.
2. Replace the four Course 12 prerequisite texts with one required list and one review list. Do the same for Course 13’s definition list versus its “Prerequisites” heading. Then make every pathway either contain its required courses or announce itself as a theme with an entry lesson.
3. Put the cable-B attempt first on the published lesson 04, and stop printing the check’s target above the box.
4. Stop calling an explain box a defence. Wire the mark so a length pass cannot stand in for a numeric or choice check. Write the rubric in the assessment document into the oral pages that already exist.
5. Split `sceneFor` for Courses 02, 07, 08, 09, 10, 15, and 16 so the mounted system is the system named in that lesson’s objective. Start with Course 07, where one bar scene currently covers the triangle lesson.
6. Give published laboratories that only draw a fixed case a control whose range is the range the lesson already uses. Keep the sentence that the page is not a solver.
7. Only then revise pacing copy: first exposure versus foundation, with the same standard for what “can do” means.

Each of those is a separate, testable slice. Mixing them into one rewrite would make the uncommitted tree even harder to review. The current dirty tree should be understood and committed, or explicitly held, before new slices land on top of it.
