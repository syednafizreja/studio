# Visual component library

The lesson text stays in the article. `src/atlas/visual/mount.js` adds one studio after the stand paragraph. Laboratories are unchanged. There is no new framework and no downloaded visualisation library.

| Component | Implementation |
| --- | --- |
| Concept canvas | `.visual-stage` holds one SVG. The drawing is rebuilt from the course function when a control changes. |
| Prediction panel | `.visual-predict`. The readout stays hidden until the learner chooses. The feedback names the equation, not only a colour. |
| Experiment controls | A range input and a number input share one value. Each has a label, a unit, and the current number. |
| Reset | The Reset button restores the teaching defaults and hides the readout again. |
| Invalid values | A number outside the teaching range is refused. The previous value stays, and a sentence names the bounds. |
| Equation explorer | `.visual-equation` names the course function and the symbols it uses. |
| Stepwise derivation | The long derivation stays in the lesson. The equation line names the step the figure evaluates. |
| Data and plot panel | Samples, modules, and gaps are written in `.visual-readout` and, where useful, as marks in the SVG. |
| Worked example | Course 01 still uses `workedJoint`. Course 14 compares the closed form with the integral of the same beam. |
| Knowledge check | `.visual-check` explains both the matching answer and the rejected one. It does not write `academy-learn-v1`. |
| Misconception | One sentence under the explanation. |
| Assumptions | One sentence naming the model, what is omitted, and which program did not run. |

Desktop uses two columns. The figure sticks while the opening explanation is in view and does not cover the rest of the lesson. Below 860 px the figure is first and the page is one column.

`prefers-reduced-motion: reduce` leaves the figure static. Nothing plays on its own. Keyboard users can move the range input, type the number, and activate Reset, Predict, and Check.
