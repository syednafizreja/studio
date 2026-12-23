# Next implementation sequence

## Status after the NiTi structural branch

Pull request 11 is merged. The merge commit on `main` is `1ff6a5a588d1e957a3179f70a672817c413f56b1`. Its parents are `80d32fbd1e80da8abcd15b049e829aaa532a8290` and `2bc94a60e10baefcdc9bacdf2fa58804a8d04324`. The tree is `8f7e46c63b5b850be3a47d7ee64e8afed95e4d89`. Pages run 50271623679 succeeded for that merge.

The next branch is `feature/niti-opensees-nonlinear-structural-mechanics`. It keeps the existing `niti_update` and places that update in a geometrically linear braced truss, with a C++ adapter for an OpenSees Tcl interpreter built from v3.8.0. It does not add a course, a lesson, or a laboratory. It does not claim a three-dimensional law, a fatigue life, or an experimental validation. The pull request for this branch is not merged by this note.

## Status after Courses 11 and 12 identification

Pull request 10 is merged. The next open work is the branch `feature/nonlinear-constitutive-and-robust-identification-11-12`. It keeps the existing `niti_update` and adds synthetic holdout calibration, a Jacobian singular-value check, a whole-history noise envelope, and a one-dimensional wire search. It does not add a course, a lesson, or a laboratory. It does not claim a coupon, a fatigue life, or a solver material card.

## Status

Recorded after the merge. Slice 01 is on `main` through pull request 5, merge commit `af45ad161a0d76d58b67721c83847f8a2f7d57a0`. Slice 02 is on `main` through pull request 6. The merge commit is `9530753b5c72eb63e7e5e95e06634d8e46afe5ff`. Its second parent is the Slice 02 feature commit `2ba18fbd5ef90690a9ff50217f1cdd87d3ef3e4a`. Pages run `50115337391` succeeded for the merge commit. Pull request 6 is merged. It is not open, and it does not need to be left unmerged.

The original Slice 02 scope below, Course 01 lessons 00 to 04 only, was superseded by the broader work that pull request 6 put on `main`. The decisions in the original sections are kept. They are not a new course list and not an instruction to start another slice.

On `main`, and deployed:

- Course 01 lessons 00 to 08 each have one guided panel.
- The Course 01 vector laboratory has one guided panel.
- Course 02 lessons 00 to 13 each have one guided panel.
- All eight Course 02 laboratories have one guided panel.

The deployed panels are JavaScript teaching twins of `foundations.js` and `barbench.js`. They do not execute Python, NumPy, SciPy, pandas, pytest, or git. A browser mark is not an oral defence. Reaching the last lesson does not establish mastery, and it does not establish professional engineering competence.

The closeout on that merge corrected the lesson 03 dot product so that 10 × 8.660 is not written as 86.603, and it ran the lesson 04 wrong-attempt, correct-attempt, retry, and explicit-reveal sequence in a browser.

Still outstanding. None of these is resolved by the merge:

- A screen-reader pass has not been performed.
- Browser testing of every slider at its minimum and its maximum is incomplete. The calculation tests cover those bounds.
- Lessons 01 to 03 still print worked numbers in the reading. The original plan to hide every earlier check until an attempt, using the lesson 04 pattern, was not what pull request 6 did.
- No new theme, no new font, and no change to the course counts.

## Original plan, written before pull request 6

The paragraphs below are the plan as it stood after Slice 01. The palette, type, and light-versus-dark split stay as they are. See `docs/design/EDUCATIONAL_UX_ACCEPTANCE_STANDARD.md` and `docs/implementation/ACADEMY_ARCHITECTURE_AND_UX_REVIEW.md`.

The learner for this sequence has arithmetic and a right angle, no programming, and no statics course. The standard does not drop. A day of reading is still a first exposure.

## Slice 02. Course 01, lessons 00 to 04

Superseded as a work package by the broader pull request 6, which also covered lessons 05 to 08, Course 02, and the laboratories. The dot-product sentence and the lesson 04 browser sequence named here are the two items this closeout finishes. The rest of this list is historical.

Problem. The first equilibrium lesson is the first place a new student can fail, and several earlier checks can still be copied from the page.

Work, in this order:

1. Lesson 00. Keep the washing line, the three meanings of a number, and the statement that a Studio room is not a lesson. Confirm the `sag` scene matches that paragraph.
2. Lessons 01 to 03. Units, coordinates, and components. Each check's target stays off the normal page until a correct attempt or an explicit reveal, using the lesson 04 pattern. Fix the printed dot product in lesson 03 so `10 × 8.660` is not written as `86.603`.
3. Lesson 04. Keep the hidden solution. In a browser, submit a wrong cable-B value, confirm the status text has no tension, submit the correct value, confirm the solution appears, then reset and confirm it is hidden again.
4. Do not retune colours. If a figure is wrong, change the scene id or the caption, not the theme.

Architecture. Stay on `map.js` for the course's required line (arithmetic and a right angle). Reuse `revealWorkedSolution` only if it can live in one shared module without a second progress key. Otherwise keep it in Course 01 until a second course needs it.

UX. One action on the page: compute cable B. The Show and Try again controls keep their current words. Keyboard and a finger must both reach them.

## Slice 03. Course 01, lessons 05 to 08, then Course 02 lesson 00

Absorbed into Slice 02. This heading is the original work package, not a separate upcoming task, and it is not renumbered. Pull request 6 already put guided panels on these lessons and on the rest of Course 02, and that work is on `main`. Do not rebuild it from this heading.

Problem. Python is introduced twice, and a student who has never opened a terminal cannot tell the browser page from a program.

Work:

1. Lesson 05 is the first program, from a blank file, a prompt, and one printed force. No NumPy.
2. Lesson 06 runs the joint only after lesson 04's tensions are allowed to be visible, because they are now a check value, not a puzzle.
3. Course 02 lesson 00 assumes Course 01's first file. Say that in the first paragraph, which Slice 01 already does, and make the terminal steps something the student can follow on Windows without a new design.
4. The first Course 02 laboratory keeps the sentence that the page does not run Python.

Architecture. Course 02's required prerequisite stays Course 01. Do not add a package install to lesson 00 beyond the existing `requirements.txt` pointer.

## Slice 04. Feedback, practice, and transfer inside Courses 01 and 02

Implemented on `feature/foundation-learning-assessment`, which starts from `ff37c02231dbf54b558ea48a4f9014316d3f2a3c`. This branch is not merged. `main` and the live site stay where pull request 7 left them until this pull request is merged. The historical number stays Slice 04. The paragraph below is the original problem statement.

Problem. A passed check is not yet a second problem, and an explain box is not a defence.

Work:

1. After each worked check, one new number the page does not print in advance.
2. Miss text names the unit or the sign, and does not name the target.
3. One transfer item per course: a different load or a different section, still the same relation.
4. The oral prompt stays a question for a person. The textarea remains a written response and does not gate the mark until a real rubric is scored by hand.

Architecture. The mastery bank in `src/learn/bank-01.js` and `bank-02.js` is the place for the second item. Do not invent a new storage key.

## What this sequence will not do

- No new theme, no new font, no homepage restyle.
- No split of `sceneFor` for Courses 07 to 10. That is a later slice, after the beginner pages do not leak answers.
- No pathway rewrite beyond the labels Slice 01 already corrected.
- No claim that finishing Course 02 makes the student ready for a solver.

## Entry

Pull request 8 is merged. The merge commit on `main` is `eda0004c9e78b0aef675f3893aae45323c0e1026`. Slice 04, including the hanger transfer, is the public baseline. Courses 08 to 16 were not part of that release.

Pull request 9 is merged. The merge commit on `main` is `43bbba9619199625fc39cab11a4bbcf7a85d3808`. Its parents are `eda0004c9e78b0aef675f3893aae45323c0e1026` and `fb7f90a2f6f4a6e847aa3072fbf1f9c3055f0616`. Pages run 50232404914 succeeded for that commit.

The next release is Courses 07 to 10 on `feature/real-structural-simulation-08-10`. It is not merged. It keeps the lesson lists and adds local Gmsh, CalculiX, and OpenSeesPy project commands. It does not add a course, a laboratory, or a storage key. Leave `C:\Users\ASUS\studio` and pull requests 2 and 4 alone.
