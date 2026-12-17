# Slice 02 report

Courses 01 and 02 now carry a guided panel on every lesson and on every laboratory in those two courses. The reading, the checks, the progress keys, and the colour tokens are the ones already on `main`.

## What was implemented

A learner can sort the washing-line story, convert units, move a vector, predict and then resolve components, explore a cable joint that is not the hidden example, step through two JavaScript traces of the Python files, diagnose the degree bug, and use a project rubric that does not mark an oral defence.

Course 02 adds panels for the environment, types, load-case flow, `barReport`, member rows, failures, a CSV, array shape, a misleading axis scale, bisection, a table that drops a blank, an assertion, git order, and a study packing list. The axial bar stays the Course 02 example.

The numbers come from `foundations.js` and `barbench.js`. The pages say when a picture is a JavaScript twin.

## Lesson coverage

Course 01 lessons 00 to 08, the vector laboratory, Course 02 lessons 00 to 13, and the eight Course 02 laboratories each have one panel. The panel name is in `docs/education/COURSE_01_BEGINNER_TEACHING_STANDARD.md` and `docs/education/COURSE_02_PROGRAMMING_TEACHING_STANDARD.md`.

## Mathematical checks

- 1 m is 1000 mm and 1 kN is 1000 N. Weight is mass times 9.81.
- A 6 kN and 8 kN component pair has magnitude 10.
- `Fx = F cos theta` and `Fy = F sin theta` at 0, 90, 180, and 360 degrees match `components2d`.
- The explorer joint, 6 kN at 20 and 50 degrees, has a residual under 1e-9 and is not the worked joint.
- The worked joint remains 7.321 kN and 8.966 kN.
- Passing degrees into cosine does not reproduce that joint.
- A blank CSV force is excluded from the mean. A zero area is not reported as zero stress.
- Bisection of x squared minus 2 finishes within 1e-4 of the square root of 2.

## What this slice does not claim

Reaching lesson 08 or lesson 13 is not mastery. A browser mark is not an oral defence. A JavaScript panel is not a Python process and not a statement that a structure is safe.

The four reviews for this slice are the teaching standards, this report's module boundary, `docs/design/BEGINNER_LEARNING_UX.md`, and the shared use of `foundations.js` and `barbench.js` for the pictures and the readouts.
