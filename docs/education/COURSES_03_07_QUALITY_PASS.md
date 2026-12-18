# Courses 03 to 07 quality pass

This note records the verification pass on pull request 9. It does not replace the first-release report. The beam, the element, and the practice items below were checked against formulas written outside the functions that return them.

## Numerical register

Shared inputs, from `src/mechanics/bench-beam.js`, with the same numbers repeated in `courses/07-finite-element-methods/python/bench_beam.py` so that program does not import JavaScript:

| Quantity | Value | Check |
| --- | --- | --- |
| Span | 6 m | simple supports, v(0) = v(L) = 0 |
| Intensity | 4000 N/m downward | not the 12 kN/m load on 4 m in Course 03 |
| Section | 50 mm by 200 mm | 0.05 m by 0.20 m |
| Second moment | b h^3 / 12 = 1/30000 m^4 | width and depth converted before the product |
| Modulus | 200 GPa | 2e11 Pa |
| Flexural rigidity | 2e11 / 30000 N m^2 | constant EI |
| Total load | 24000 N | integral of the intensity, not the intensity |
| Each reaction | 12000 N | w L / 2, from vertical force and from moment about the left end |
| Shear | 12000 - 4000 x N | 0 at midspan, -12000 N at x = 6 m |
| Moment | 12000 x - 2000 x^2 N m | 0 at both ends, 18000 N m at midspan |
| Downward deflection | w x (L^3 - 2 L x^2 + x^3) / (24 EI) | quartic |
| End slope | plus or minus 0.0054 rad | opposite signs, zero slope at midspan |
| Midspan deflection | 5 w L^4 / (384 EI) = 0.010125 m | 10.125 mm |

The 12 kN point load at 2 m is a different problem on the same span and the same section. Its reactions are 8 kN and 4 kN. One of those reactions is not the 12 kN reaction of the uniform beam, and the point load itself is 12 kN only by coincidence with that reaction.

At 2500 N/m the reaction, the moment, and the deflection scale by 2500/4000 because the beam is linear and EI does not change. Midspan deflection is 6.328125 mm. The practice items no longer ask only for that scaled total.

## Finite-element formulation

The element is Euler-Bernoulli. Shear deformation is not included. Degrees of freedom on an element are [v1, theta1, v2, theta2], with v positive upward and theta positive anticlockwise. A downward uniform load is the consistent vector for q = -w:

q L [1/2, L/12, 1/2, -L/12]

The stiffness is the standard constant-EI matrix (EI / L^3) times [[12, 6L, -12, 6L], [6L, 4 L^2, -6L, 2 L^2], [-12, -6L, 12, -6L], [6L, 2 L^2, -6L, 4 L^2]]. It is symmetric. The rows have units N/m, N, N/m, N in the first row, and N m on the rotation diagonal.

Simply supported boundary conditions fix the end displacements and leave the end rotations free. On 1, 2, 4, and 8 equal elements the support reactions are 12000 N upward at each end, the free-degree residual is below 0.001 N, and the end displacements are the prescribed zeros. Displacement and slope are continuous at the interior node of the two-element mesh.

## Field error and convergence

For two or more equal elements the midspan is a node. The nodal displacement there matches the quartic. The cubic between the nodes does not. One element has no midspan node: the sample at 3 m is 0.0081 m, not 0.010125 m.

The relative L2 error is

sqrt( integral (w_h - w_exact)^2 dx / integral w_exact^2 dx )

w_h is the Hermite field of the solved element, not a straight line through the nodes. On each element the squared gap is a polynomial of degree 8. Five-point Gauss-Legendre integrates polynomials through degree 9 exactly, so that rule is exact for this gap. The solver does not insert the percentages below. They are what the quadrature returns.

An independent reduction, using the interpolation error c (x - a)^2 (x - b)^2 on each equal element and integrating it in closed form, is 1 / (n^4 sqrt(31)). The solved field matches that expression. A 400-panel Simpson rule on the same solved field matches it as well.

| Elements | Nodal midspan | Relative L2 | Relative curvature error |
| --- | --- | --- | --- |
| 1 | 8.100 mm | 17.960530% | 40.824829% |
| 2 | 10.125 mm | 1.122533% | 10.206207% |
| 4 | 10.125 mm | 0.070158% | 2.551552% |
| 8 | 10.125 mm | 0.004385% | 0.637888% |

The curvature error is sqrt( integral (kappa_h - kappa_exact)^2 dx / integral kappa_exact^2 dx ). For this quartic and these equal elements it is 1 / (n^2 sqrt(6)). Halving the element length divides the L2 error by 16 and the curvature error by 4. That rate belongs to this smooth beam and this element. It is not a certificate for another mesh, another element, or a built beam.

The moment recovered from element curvature at midspan is not 18 kN m, even when the node matches:

| Elements | Recovered moment at 3 m |
| --- | --- |
| 1 | 12.000 kN m, because 3 m is inside the element |
| 2 | 21.000 kN m |
| 4 | 18.750 kN m |
| 8 | 18.1875 kN m |

For an equal mesh with a node at midspan, the element that ends there reads 18000 + w h^2 / 12 newton-metres. Exact displacement and slope at a node do not restore the exact curvature.

Lesson 14 had said that a uniform load has a cubic solution and that four elements therefore match the field. The uniform-load solution is the quartic above. The end-loaded cantilever is the cubic. Lesson 14, the beam lesson, and question 21 of the Course 07 bank now say so. The station values 0.006075 m, 0.0070875 m, and 0.0072140625 m at x = 1.5 m stay. They are one station. At four elements that station is a node.

## Practice matrix

Retrieval stays on the last lesson. Revealing an answer sets `revealed` and does not award mastery. A later correct answer is `revealed-advance`, still without mastery. The written rubric is not marked and is not an oral defence. Storage remains `academy-learn-v1`. The transfer ids changed because the questions changed, and this branch is not on main.

| Course | Retrieval | Transfer | Target | What would be mere substitution |
| --- | --- | --- | --- | --- |
| 03 | total load of 4 kN/m over 6 m, 24 kN | force accumulated to x = 2 m at 2.5 kN/m | 5 kN | the whole-span 15 kN, or 2.5 itself |
| 04 | one reaction, 12 kN | right-hand side of the moment equation at 2.5 kN/m | 45 kN m | the 7.5 kN reaction, or the 15 kN total |
| 05 | midspan moment, 18 kN m | sagging moment at x = 2 m at 2.5 kN/m | 10 kN m | the new midspan moment 11.25 kN m |
| 06 | one of 4 segments, 1.5 m | x of the station two segments along a 5-segment sample | 2.4 m | the single segment 1.2 m |
| 07 | analytical midspan, 10.125 mm, and a choice that a nodal match is not a measurement | one-element midspan displacement | 8.100 mm | the analytical 10.125 mm |

## Visual map

Only these lessons grew a picture in this release. The other lessons keep the pictures they already had.

| Lesson | Picture | What it is not |
| --- | --- | --- |
| Course 03 lesson 07 | shaded running integral of 4 kN/m | the 12 kN/m example on 4 m |
| Course 04 lesson 03 | the 2 by 2 equilibrium table | a stiffness matrix |
| Course 05 lesson 10 | shear diagram and sagging-moment diagram | the 12 kN point-load curve |
| Course 06 lesson 10 | analytical curve, straight chords, five station dots | a Gmsh mesh |
| Course 07 lesson 08 | analytical quartic, dashed Hermite field, node dots, element-count buttons | a CalculiX plot, and not nodal values joined by straight lines |

The five pictures share the beam sentence, the station slider, and the reset button. They do not share one drawing. Axes that are drawn are labelled in metres, millimetres, kilonewtons, or kilonewton-metres. The numbers in the live text are the same functions that draw the curves.

## Accessibility

The station control is a labelled range, 0 to 6 m, step 0.1 m, with `aria-valuetext`. The element count is a group of buttons with `aria-pressed`. Reset is a button. The live region is `#bench-status`. Figures have an accessible name that states the solid curve, the dashed curve, and the field error. The equilibrium table uses header cells. Focus uses the existing accent outline. The panel does not animate.

Edge 159.0.4402.55, keyboard only, on all five stages: ArrowRight moved the station from 3 m to 3.1 m, the ends read 0 m and 6 m, Tab reached Reset position, the outline was solid, and Enter restored midspan. The same pages were opened at 360, 390, 414, 768, 1024, 1280, 1440, and 1920 px with no horizontal overflow and no console error. Narrator was not run. This is not a screen-reader pass.

## Architecture decisions

- The field error is integrated from the solved Hermite field. The closed form 1/(n^4 sqrt(31)) is the regression check, not a value typed into the panel.
- The curvature error is the one extra metric. It is the quantity a moment diagram actually needs, and one line is enough.
- Course 05 Python and Course 07 `materials.py` still repeat the span, the intensity, and the section. `bench_beam.py` repeats them too, on purpose. A test fails if those copies drift. They were not folded into one import, because Course 05 should not import a Course 07 module to obtain a number the analytical check is supposed to hold independently.
- No course, laboratory, prerequisite, colour token, storage key, or homepage change.
