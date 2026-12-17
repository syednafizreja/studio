# Course 01 beginner teaching standard

Course 01 is the first engineering experience. The learner is assumed to know elementary arithmetic and a right angle, and not to know trigonometry, vectors, free-body diagrams, or programming.

The existing lesson prose stays the reading. Each lesson adds one panel. The panel is a JavaScript teaching model. It uses `js/foundations.js`. It does not run Python.

## Sequence

Use the sequence as the lesson needs it, not as nine mandatory boxes on every page.

1. Understand. The opening paragraphs name the idea in ordinary language.
2. See. A figure or a panel shows the same object.
3. Follow. A worked example, or a line-by-line trace, says why each step is there.
4. Predict. The learner states what should happen before the numbers appear.
5. Explore. A few controls change one physical quantity.
6. Complete. The learner supplies a missing conversion, layer, or diagnosis.
7. Solve. A later check uses a different number from the one just explored.
8. Explain. The viva and the project rubric ask for the limit of the result.

## Lesson contract

| Lesson | Panel | What the learner does |
| --- | --- | --- |
| 00 | Sort the washing line | Place each sentence in the physical system, the model, the computation, or the evidence |
| 01 | Units | Convert metres, kilonewtons, and a weight, and diagnose 5 m added to 200 mm |
| 02 | Arrow | Move a vector and read magnitude and direction |
| 03 | Components | Predict Fx from 0 to 90 degrees, then read Fx = F cos theta and Fy = F sin theta |
| 04 | Joint | Attempt the hidden check first. Then change a different joint. Residual, arrows, and tensions share one function |
| 05 | Trace | Step a first program. Download the Python file and run it locally |
| 06 | Trace | Step the cable joint from the load to the residual |
| 07 | Mistake | Name the degree bug and predict the direction of the tensions |
| 08 | Rubric | Work a new joint and separate guided help from independent work |

## Rules that stay in force

- Angle is from the positive x-axis, anticlockwise, in degrees when spoken. Cosine and sine in a program receive radians.
- Positive x is right. Positive y is up.
- The worked tensions 7.321 kN and 8.966 kN stay inside the hidden solution until a correct cable-B check or the Show button.
- The project joint is 8 kN, 140 degrees, and 60 degrees. Its tensions are not printed on the page.
- A browser mark records that the numeric and choice checks passed in this browser. It is not an oral defence and not a statement that a structure is safe.
- `workedJoint()` is unchanged.
