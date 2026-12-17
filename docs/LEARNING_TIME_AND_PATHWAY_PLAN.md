# Learning time and pathway plan

The competence standard does not change with the calendar. A student who spends one day on a course has had a first exposure. A student who can satisfy rows A–E of the assessment rubric on that course’s project, and row F at 1 or better, has a foundation pass. The Academy still does not certify professional practice or research independence.

Times below are planning estimates from the working-tree word counts. They are not measurements of students. Stripped visible words were counted by removing tags and scripts. A formula counts as a few words and takes longer than that to read. The estimates use 100 words a minute for a novice reading technical prose, and they add a separate block for doing the problem rather than reading it.

## Load on the page

| Course | Lesson words | Lab words | Reading hours at 100 wpm | Lessons | Labs |
| --- | --- | --- | --- | --- | --- |
| 01 Foundations | 17,201 | 432 | 2.9 | 9 | 1 |
| 02 Python | 22,904 | 1,020 | 4.0 | 14 | 8 |
| 03 Calculus | 16,139 | 1,256 | 2.9 | 16 | 10 |
| 04 Linear algebra | 19,323 | 1,647 | 3.5 | 16 | 12 |
| 05 Statics | 19,694 | 1,523 | 3.5 | 16 | 14 |
| 06 Geometry | 16,975 | 1,340 | 3.1 | 16 | 12 |
| 07 Finite elements | 20,058 | 1,413 | 3.6 | 17 | 12 |
| 08 Simulation | 16,047 | 1,004 | 2.8 | 19 | 12 |
| 09 Dynamics | 21,628 | 1,789 | 3.9 | 21 | 16 |
| 10 Shells | 18,801 | 1,485 | 3.4 | 20 | 14 |
| 11 Materials | 14,813 | 1,506 | 2.7 | 21 | 14 |
| 12 Optimisation | 19,723 | 1,835 | 3.6 | 21 | 14 |
| 13 Carbon | 14,218 | 1,059 | 2.5 | 21 | 14 |
| 14 Research software | 26,871 | 1,652 | 4.8 | 21 | 14 |
| 15 Publication | 3,780 | 255 | 0.7 | 8 | 4 |
| 16 Specialisations | 3,513 | 284 | 0.6 | 8 | 4 |
| Total | 271,688 | 19,500 | 48.5 | 264 | 175 |

Reading the whole Academy once is about 49 hours. An intensive day of 8–10 hours can cover the reading of a long course with time left over. That leftover is not enough for the work the course asks for if the student actually does it.

Additional load, not in the word count:

- Installing Python and running the first file. For a student who has never used a terminal, budget half a day on Course 01–02, not ten minutes.
- CalculiX, OpenSeesPy, Gmsh, and pymoo. The pages tell the student the browser will not run them. Installing any one of them is a separate session, and several course tests already record that a solver can be missing or can disagree across builds. A first-exposure pass does not require the install. A foundation pass on Course 08 requires the student to run the deck the lesson names, or to stop and say the solver was not run.
- Doing the checks. If each of 264 lessons takes twenty minutes of arithmetic beyond reading, that is about 88 hours. Many lessons are shorter. The early equilibrium and beam lessons are not.
- Mastery items. One extra item per lesson, on a later day, is on the order of another 20–40 hours if they are treated as retrieval and not as a second copy from the page.
- Projects. Courses 01–08 have local Python projects. Rebuilding one teaching project and writing the limit is a half-day to a day once the student can run Python. Courses 09–16 include projects whose full research object is explicitly not rerun. The foundation pass there is the classroom object plus a correct refusal, not a new campaign.
- Defence. Six short orals of the kind in the assessment document are about half an hour each plus preparation. They need another person.

## Two clocks

### First exposure

About one course per day at 8–10 hours, sixteen days for a student who already reads quickly and who uses the worked numbers on the page. Honest description: the student has seen the sequence, can repeat the definitions that were on the page, and has not yet shown rows D–F.

This pace is appropriate as a map of the subject before a term starts. It is a poor claim to put on a pathway labelled available.

### Foundation

Same rubric. More days. Planning ranges for a student whose entry knowledge is arithmetic and a right angle:

| Block | Courses | Foundation time | Why it is longer than one day |
| --- | --- | --- | --- |
| Entry | 01 and 02 | 8–12 days | First algebra in components, first terminal, first test |
| Calculus and linear algebra | 03 and 04 | 10–16 days | The amount of new mathematics, spaced rather than read once |
| Statics | 05 | 6–10 days | Every new diagram is a new relation to derive |
| Geometry and finite elements | 06 and 07 | 10–14 days | Mesh ideas plus the bar and the triangle, with hand checks |
| Solver literacy | 08 | 4–8 days | Includes one real local run or an explicit stop |
| One advanced course | 09 or 10 or 11 or 12 or 13 | 6–10 days each | Classroom model plus the refusal of the research object |
| Reading courses | 14, then 15 and 16 | 4–6 days for 14; 2 days each for 15 and 16 | 14 is the longest text. 15 and 16 are short and should stay short |

A foundation pass through Courses 01–08 is on the order of two to three months at a serious daily rate, not sixteen days. Courses 09–16 are selections after that, not the next sixteen mornings.

## Routes

Each route uses the required set from the curriculum audit, not the current pathway membership. Until `requires` exists in the registry, these routes are the ones a tutor should hand out. They do not lower the rubric.

### 1. Complete beginner

Course 01 lesson 00, in order through Course 01, then Course 02, then Course 03. Stop for a foundation check on the cable joint and on one Python file before Course 04. Studio rooms may be opened from the lesson that names them. Clearing a room is optional practice.

### 2. Mathematics learner

Course 01 lessons 00–04, then Course 03, with Course 02 taken before any lesson that says “run this file.” Course 04 after the derivative is fluent. Do not open Course 04 from pathway 01 while Course 02 is still missing.

### 3. Python beginner

Course 01 lessons 05–06 are the start only if lessons 00–04 are done or the student can already resolve the cable joint on paper. Course 02 follows. A programming background does not skip units and equilibrium.

### 4. Structural mechanics learner

Courses 01 and 05, with Course 02 in parallel so the scripts run. Course 04 is review for the first beams and required before the student trusts a matrix solution. Pathway 04’s jump to Course 10 is not this route.

### 5. Finite-element learner

After the foundation pass on Courses 01, 02, 04, 05, and 07. Course 06 before mesh lessons. Course 08 after the bar and the triangle can be checked by hand.

### 6. Structural dynamics learner

After Course 03’s oscillator and Course 05’s idea of mass and stiffness. Course 04 before modes. Courses 06–08 are not a gate for the single oscillator. They are required before any lesson that shows a deck or a frame model.

### 7. Materials or shell learner

Shell route: Courses 05, 06, and 07, then Course 10. Materials route: Course 05 stress and strain, Course 07’s elastic law, then Course 11. Course 09 is review unless the lesson is about dynamics.

### 8. Research-oriented learner

A foundation pass on the classroom course that the dossier cites, then Course 14, then Course 15, then the single Course 16 lesson that matches the dossier. The dossier is read as a record with a boundary. The route does not include rerunning ShellForm, the diagrid search, the ribs study, or ShellBench.

### 9. Returning learner

`learning.html` already looks for a local record and can name a next lesson when a record exists. An empty browser is sent to the catalogue. On return, the next action should be the first lesson that is not marked, inside the route above, plus one mastery item from an earlier course. A completed mark from a previous visit is not re-trusted as a foundation pass.

### 10. Studio-first learner

The forty rooms stay in five chapters: arrows, members, shape, thickness, and count. Use them as the physical picture for Course 01 (force and joint), Course 05 (rope, bar, pin, roller), Courses 06 and 10 (curve and shell as a picture only), and Course 16 (the stored count). The count chapter is not a beginner activity. The room page should keep its link to the lesson, and the lesson mark should keep ignoring the room.

## What the current twelve pathways should say until they are rebuilt

| Pathway | Say this now | Do not say |
| --- | --- | --- |
| 01 Foundations | Start at Course 01 lesson 00. Course 02 sits between Course 01 and Courses 03 and 04. | That 01, 03, and 04 are a closed path |
| 02 Programming | Start at Course 02 only after Course 01’s first program, or take them in order | That programming begins with no quantities |
| 03 Geometry | Course 06 after coordinates and, for the scripts, after Course 02 | That a mesh is a shell analysis |
| 04 Mechanics | Course 05 after Course 01. Course 10 is a later course with its own requirements | That 05 and 10 are one available path |
| 05 Finite elements | Courses 07 and 08 after 04, 05, and the mesh lessons of 06 | That the path is a design-code shell |
| 06 Materials | Course 11 after 05 and 07 | That the return map is a validated alloy or the OpenSees fuse |
| 07 Seismic | Course 09’s oscillator after Course 03. The rest of the chain before any campaign language | That the course is nonlinear seismic analysis of buildings |
| 08 Optimisation | The prerequisite page’s lesson-by-lesson list, not “assumes 01 to 11” and not the short definition list alone | That pymoo ran |
| 09 Carbon | The synthetic member screen after units and a member force | That the course is a building life-cycle assessment |
| 10 Reproducibility | Course 14 after Course 02 | That every later project is thereby reproducible |
| 11 Publication | Course 15 lesson 00 after the teaching beam and Course 14 | That a paper is offered |
| 12 Specialisations | Course 16 lesson 00, then the one lesson for the dossier being read | That the studies are rerun |

## First pacing slice

Change no lesson body. On `pathways.html` and the twelve pathway cards, add one sentence of the “say this now” column and link the entry lesson rather than only the course index. State, in that sentence, that one day is a first reading. Leave the competence rubric in the assessment document until a project page can point at it without calling a mark a qualification.
