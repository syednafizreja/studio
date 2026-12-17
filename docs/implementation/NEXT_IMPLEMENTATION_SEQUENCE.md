# Next implementation sequence

Slice 02 is not started. This is the order of the next teaching work, after Slice 01's registry is accepted. The palette, type, and light-versus-dark split stay as they are. See `docs/design/EDUCATIONAL_UX_ACCEPTANCE_STANDARD.md` and `docs/implementation/ACADEMY_ARCHITECTURE_AND_UX_REVIEW.md`.

The learner for this sequence has arithmetic and a right angle, no programming, and no statics course. The standard does not drop. A day of reading is still a first exposure.

## Slice 02. Course 01, lessons 00 to 04

Problem. The first equilibrium lesson is the first place a new student can fail, and several earlier checks can still be copied from the page.

Work, in this order:

1. Lesson 00. Keep the washing line, the three meanings of a number, and the statement that a Studio room is not a lesson. Confirm the `sag` scene matches that paragraph.
2. Lessons 01 to 03. Units, coordinates, and components. Each check's target stays off the normal page until a correct attempt or an explicit reveal, using the lesson 04 pattern. Fix the printed dot product in lesson 03 so `10 × 8.660` is not written as `86.603`.
3. Lesson 04. Keep the hidden solution. In a browser, submit a wrong cable-B value, confirm the status text has no tension, submit the correct value, confirm the solution appears, then reset and confirm it is hidden again.
4. Do not retune colours. If a figure is wrong, change the scene id or the caption, not the theme.

Architecture. Stay on `map.js` for the course's required line (arithmetic and a right angle). Reuse `revealWorkedSolution` only if it can live in one shared module without a second progress key. Otherwise keep it in Course 01 until a second course needs it.

UX. One action on the page: compute cable B. The Show and Try again controls keep their current words. Keyboard and a finger must both reach them.

## Slice 03. Course 01, lessons 05 to 08, then Course 02 lesson 00

Problem. Python is introduced twice, and a student who has never opened a terminal cannot tell the browser page from a program.

Work:

1. Lesson 05 is the first program, from a blank file, a prompt, and one printed force. No NumPy.
2. Lesson 06 runs the joint only after lesson 04's tensions are allowed to be visible, because they are now a check value, not a puzzle.
3. Course 02 lesson 00 assumes Course 01's first file. Say that in the first paragraph, which Slice 01 already does, and make the terminal steps something the student can follow on Windows without a new design.
4. The first Course 02 laboratory keeps the sentence that the page does not run Python.

Architecture. Course 02's required prerequisite stays Course 01. Do not add a package install to lesson 00 beyond the existing `requirements.txt` pointer.

## Slice 04. Feedback, practice, and transfer inside Courses 01 and 02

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

## Entry to the sequence

Start Slice 02 only on a new worktree, after this verification is accepted. Follow `docs/DEVELOPMENT_WORKFLOW.md`. Leave `C:\Users\ASUS\studio` and the open pull requests alone.
