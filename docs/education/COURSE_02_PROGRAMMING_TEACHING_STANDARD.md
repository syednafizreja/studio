# Course 02 programming teaching standard

Course 02 follows Course 01. The learner can run a small Python file and can say what a force and a unit are. The course teaches how to organise, check, and explain a scientific calculation. The running example remains the educational axial bar. It is not the Course 01 cable joint.

Every page that shows a calculation in the browser says that the page does not run Python. The browser picture is a JavaScript twin of `js/barbench.js`. The Python files, notebooks, and tests are what the learner runs locally.

## Lesson contract

| Lesson | Panel | Idea |
| --- | --- | --- |
| 00 | Environment | Computer, operating system, folder, terminal, interpreter, script, virtual environment, package, working directory |
| 01 | Types | A named engineering quantity. A number added to a number is not text glued to text |
| 02 | Flow | Each load case is force, then stress, then a comparison |
| 03 | Functions | `barReport` returns area, stress, and elongation. A zero width is rejected |
| 04 | Records | A member row is stored. A missing force is not filled with zero |
| 05 | Debug | Syntax, index, and zero-area failures stay failures |
| 06 | Files | CSV rows travel into a mean. A blank force is excluded |
| 07 | Array | Shape, index, slice, and elementwise doubling, labelled as not a NumPy run |
| 08 | Plot | The same stresses under two vertical scales |
| 09 | Root | Bisection of x squared minus 2, beside the spring chain. SciPy does not replace the equation |
| 10 | Table | Kept rows and rejected rows. No silent interpolation |
| 11 | Tests | An assertion can pass or fail. A pass is not a physical test of the bar |
| 12 | Git | Edit, stage, commit, push. No credential and no private machine path |
| 13 | Study | The packing list for a small computational study. Ticks are not an oral defence |

## Local environment

Python 3.12 or newer. On Windows, the installer option that adds Python to PATH, then a new terminal. `python -m venv .venv`, activate it, and install `requirements.txt`. The site does not create that environment for the learner.

## What a pass is

A pytest assertion checks the program against an expected number or a tolerance. It does not show that a bar, a joint, or a building was measured. Reaching lesson 13 does not establish mastery.
