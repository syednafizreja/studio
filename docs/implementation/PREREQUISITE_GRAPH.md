# Prerequisite graph

Slice 01 registry. Source: `src/learn/map.js` in the isolated workspace. Each item is a course id plus the competency the later course actually uses. A course id of `null` is knowledge that is not a course.

`recommends` is now exactly the list of required course ids. It is no longer a cumulative "everything earlier" list. Review items are not copied into `recommends`.

Required means the first lesson uses that competency. Review means a later lesson in the same course uses it, and skipping it does not block the first lesson. Later means a subsequent course, not an entry ticket.

## Direct requirements

| Course | Required | Review | Later |
| --- | --- | --- | --- |
| 01 | Arithmetic and a right angle | none | 02, 05 |
| 02 | 01: units, a force that is not a measurement, and the first Python file | none | 03 |
| 03 | 01: force, length, linear algebra. 02: a function that returns a number | none | 04, 09 |
| 04 | 01: particle equilibrium. 03: rearranging one equation and a slope | 02: Python before the project | 05, 07 |
| 05 | 01: the cable joint. 04: two equations for two reactions | 02: the Python twin. 03: integration before deflection | 07 |
| 06 | 01: coordinates. 05: a free-body diagram | 02, 03, 04 before the Python, curvature, and matrix lessons | 07, 10 |
| 07 | 04: a linear system and a residual. 05: bar, truss, and beam. 06: a mesh as geometry | 02, 03 before scripts and quadrature | 08 |
| 08 | 07: the bar element and K u = F | 05: closed-form checks. 02: a local solver run | 09, 10 |
| 09 | 03: the oscillator. 05: a free-body and Newton's second law | 01, 04, 07, 08 before units, modes, multi-degree systems, and OpenSeesPy | 16 |
| 10 | 05: resultants. 06: a surface. 07: bar, beam, and triangle as idealisations | 04, 08 before the residual and the CalculiX deck | 16 |
| 11 | 05: stress, strain, and a tensile bar | 03, 04, 07 before rates, the tangent, and a structural response | 16 |
| 12 | 01: units. 03: a derivative. 05: beam stress and deflection | 02, 04, 07, 08, 11 before the project, a solver comparison, and the fuse | 13, 16 |
| 13 | 05: a member and a stress check. 12: a lower objective outside the feasible set is not a design | 01, 02 | 16 |
| 14 | 02: a test that can fail. 05: beam equilibrium as the invariant | 01 | 15 |
| 15 | 05: the teaching beam. 14: a passing test is not validation | 01, 02 | 16 |
| 16 | 15: name the object, and do not call a manuscript a publication | 09, 10, 11, 12, 13 before the matching lesson. 14: a manifest is not a rerun | The source repositories, which are not rerun |

## Why these are not the old cumulative lists

Course 12's index said Courses 01, 02, 03, 04, 05, 07, and 08. Its first lesson said Courses 01 to 11, then said a beam stress and a carbon factor are enough to begin. The beam formula is Course 05. The derivative used by the gradient lessons is Course 03. Units are Course 01. Courses 07, 08, and 11 are named when the lesson compares a surrogate with a solver or a fuse. They are review. Course 13's fuller inventory is later. The project script needs Python and pymoo on the student's machine. That is a tool requirement, recorded as review of Course 02, not as a course that must be finished before lesson 00.

Course 15's first lesson said Courses 01 to 14. The lesson computes one simply supported beam and refuses to treat a passing test as validation. Those are Courses 05 and 14.

Course 16's first lesson said Courses 09 to 15, which silently included Course 14. The lesson's own task is to separate a course from a repository and to refuse a finished-specialist claim. That habit is Course 15. Courses 09 to 13 are review before the lesson that reads each one. Course 14 is review because a manifest is not a rerun.

Course 09's first lesson cited Courses 03, 05, and 07, then derived `m u_ddot + c u_dot + k u = F(t)` from Newton's second law. The matrix stiffness is described as a later replacement of the scalar spring. Course 07 is review before the multi-degree lessons, not a gate on lesson 00. Course 08 is review before the OpenSeesPy lessons. The hysteresis lesson remains in the course. It is a teaching loop, not a reason to require the whole finite-element sequence before the first oscillator.

Course 05's first lesson asks for the cable joint and for two equations for two reactions. Courses 02 and 03 are used later, for the Python twin and for deflection. They are review.

## Cycles

`test/slice01.test.js` walks `requiredPrerequisites` and fails if a course appears twice on one path. The walk completed with no cycle.

## What a page must show

The course index uses three definition-list rows: Required to begin, Helpful review, Later connection. The old single Prerequisites row and the sentence "This course assumes ..." were removed so they cannot disagree with the registry. The first lesson's "Required previous knowledge" paragraph repeats the same competency strings. Courses 09 to 12 keep their longer prerequisite notes, with a sentence at the top that says which of those notes are review rather than a second entry list.
