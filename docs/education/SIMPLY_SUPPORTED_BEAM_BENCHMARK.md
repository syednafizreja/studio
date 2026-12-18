# Shared simply supported beam

Courses 03 to 07 use one beam when they refer to the shared example. The numbers live in `src/mechanics/bench-beam.js`. Course 05 and Course 07 read the span, the intensity, the modulus, and the section from that file. They no longer keep a second copy.

## Parameters

| Quantity | Value |
| --- | --- |
| Span | 6 m |
| Supports | simple at each end |
| Load | 4 kN/m, uniform, downward |
| Modulus | 200 GPa |
| Section | 50 mm wide by 200 mm deep |
| Second moment | width times depth cubed, divided by 12 |

Course 03 still teaches a different integral, 12 kN/m on 4 m. That example is not this beam. The lesson says so.

## What each course does with it

| Course | Use | What it is not |
| --- | --- | --- |
| 03 | The total load is the integral of the constant intensity | A differential-equation solver |
| 04 | Two equilibrium equations for the two reactions | A stiffness matrix of a building |
| 05 | Shear, moment, and the elastic curve | A strength check |
| 06 | Equal stations along the curve | A Gmsh mesh |
| 07 | Beam elements compared with 5 w L^4 / (384 EI) | CalculiX, and not a test of a built beam |

## Closed form

Each reaction is w L / 2. Shear is that reaction minus w x. Moment is the reaction times x minus w x squared over 2. Downward deflection is w x (L cubed minus 2 L x squared plus x cubed) / (24 EI). Midspan is 5 w L^4 / (384 EI).

A transfer item changes only the intensity, to 2.5 kN/m. Deflection scales with the intensity because the span and EI stay fixed. The panel on the lessons shows the 4 kN/m beam, not the transfer load.

## Finite elements

Course 07's Euler-Bernoulli element uses Hermite cubics, the consistent uniform load, and simple supports that fix end displacement only. The exact deflection of this load is a quartic. For two or more equal elements the midspan node matches 10.125 mm. The cubic between the nodes does not. The panel integrates that gap over the whole span. One element, which has no midspan node, reads 8.100 mm at 3 m. Eight elements do not certify another mesh. The comparison is not a measurement.

The curvature error falls more slowly than the displacement error. The moment recovered from element curvature at 3 m is 12, 21, 18.75, and 18.1875 kN m on 1, 2, 4, and 8 elements. The analytical moment is 18 kN m. A matching node is not a matching moment.

`courses/07-finite-element-methods/python/bench_beam.py` prints the analytical section, reaction, shear, moment, midspan deflection, and the 2.5 kN/m midspan. It checks the end deflections and the symmetry of the slope, and it rejects a station outside the span. It does not assemble an element. The page does not run the file.

The closed-form field errors, the quadrature, and the practice targets are in `COURSES_03_07_QUALITY_PASS.md`.

## Different problems that share a number

Course 03's worked integral is 12 kN/m on 4 m, resultant 48 kN. Course 05's point load is 12 kN at 2 m, with reactions 8 kN and 4 kN. Each support of the uniform beam is also 12 kN. That match is a coincidence of the two examples, not one load written twice.
