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

Course 07's Euler-Bernoulli element, with the consistent uniform load, is compared at midspan for 1, 2, 4, and 8 equal elements. The analytical value is the reference. A smaller difference is a check of that element. It is not a measurement.

`courses/07-finite-element-methods/python/bench_beam.py` prints the same analytical reaction, moment, and midspan deflection. It does not assemble an element. The page does not run the file.
