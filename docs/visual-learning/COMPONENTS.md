# Visual lesson components

The lesson text stays in the article. `src/atlas/visual/mount.js` adds one studio after the stand paragraph on each lesson page. Laboratories are not changed.

| Piece | Where it lives |
| --- | --- |
| Concept canvas | `.visual-stage` SVG |
| Prediction panel | `.visual-predict`. Numbers stay hidden until a choice. |
| Experiment controls | One or two range inputs with a unit and a live value. |
| Equation explorer | `.visual-equation` names the course function. |
| Stepwise derivation | Not a second copy of a long derivation. The lesson page keeps that text. The equation line points at the step the figure uses. |
| Data and plot panel | The curve scenes draw the course function. Readouts are `.visual-readout`. |
| Worked example | Course 01 lessons that follow the joint use `workedJoint`. |
| Knowledge check | `.visual-check`. It does not write `academy-learn-v1` and it is not a grade. |
| Misconception | The sentence under the explanation. |
| Model assumptions | The assumptions sentence, including what the page does not run. |

Desktop places the figure in a sticky column. Below 860 px the figure comes first and the column stacks. A fixed panel does not cover the lesson.

The plan for every lesson is `src/atlas/visual/plan.js`. The map is `LESSON_VISUAL_MAP.md`.
