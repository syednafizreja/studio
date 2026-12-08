# Laboratory design standard

The laboratory is the Engineering instrument. The ground is the existing dark stage. The picture already drawn by that laboratory stays in the centre. The instrument does not replace the calculation and does not call a browser result a solver run.

## Three areas

1. Model. `.instrument-stage` holds the laboratory's own SVG, canvas, or WebGL view. On a wide screen it takes the remaining width. An SVG uses its viewBox. A canvas or WebGL view keeps a height of at least 16rem and at most 32rem. The page heading names the laboratory. A second label is not drawn over the figure.
2. Controls. `.instrument-rail` keeps the laboratory's own fields. A range shows its current value. If the page did not already provide a number field, the instrument adds one with the same minimum, maximum, and step. A typed value that is empty, not finite, or outside the range is refused. The previous value stays, and the field is marked `aria-invalid`.
3. Evidence. `.instrument-readout` is the laboratory's own result, with `aria-live="polite"`. `.instrument-limit` keeps the existing assumption or limit note.

Reset restores the defaults the page had when it opened, unless the page already has its own reset button.

## Sequence

The laboratory page still opens with its own question and stand. The instrument then shows the system, the controls, and the numbers. Prediction, where the lesson visual studio already asks for it, stays on lesson pages. A laboratory does not gain a second invented question.

## What a picture is allowed to be

A deformation, a contour, or a mesh is whatever that laboratory's script already computes. The instrument does not draw an extra deflected shape. If a laboratory exaggerates a curve, that sentence has to stay in the laboratory's own text.

Hand calculation, browser JavaScript, Python, CalculiX, and OpenSeesPy stay distinct. The instrument does not relabel them.

## Small screens

Below 860 px the stage is first and at least 52vh tall. Controls and the result follow. The desktop columns are not squeezed into a miniature row.

## Motion and input

There is no new looping animation. Reduced motion is already respected by the page CSS that the laboratories load. A range can be moved from the keyboard. The number field is the precise alternative. Drag is not required to change a slider.

Buttons and number fields use the existing minimum control height.
