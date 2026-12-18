# Courses 03 to 07 audit

The audit was read from the lessons, the course modules, and the mastery banks on the merged main that contains pull request 8. The release keeps those lessons. It does not replace them with a second course.

## What was already sound

Course 03 already derives rates, integrals, and the oscillator from named functions in `maths.js`. Course 04 already eliminates, factors, and solves the spring chain in `linalg.js`. Course 05 already draws reactions, shear, moment, and the point-load deflection from `statics.js`. Course 06 already separates a mesh from an analysis and names Gmsh as a local tool. Course 07 already has bar, truss, Euler-Bernoulli beam, and plane-stress triangle elements, with an analytical uniform-load deflection beside the element.

## Gaps this release closes

The 6 m, 4 kN/m beam was stated twice, once in Course 05 and once in Course 07. Those copies now read one module. A learner can meet that beam as an integral, as a 2 by 2 system, as shear and deflection, as a polyline, and as an element comparison. The final lesson of each of the five courses has a retrieval item and a transfer item on a 2.5 kN/m load, or on a different segment count. The written lines are not scored and are not an oral defence.

## What stays as it was

Lessons that already have a laboratory were not given a second widget. The oscillator project, the spring chain, the point-load beam, the shell mesh, and the plane-stress triangle stay their own examples. Prerequisites, course counts, and the colour tokens were not changed. Courses 08 to 16 were not edited except that the shared miss rule from pull request 8 already applies to them.

## Per course

| Course | Lessons | Added in this release |
| --- | --- | --- |
| 03 | 00 to 15 | Panel on lesson 07. Retrieval and transfer on lesson 15 |
| 04 | 00 to 15 | Panel on lesson 03. Retrieval and transfer on lesson 15. Reaction solve uses the existing elimination |
| 05 | 00 to 15 | Panel on lesson 10. Deflection of the uniform beam is the shared formula. Retrieval and transfer on lesson 15 |
| 06 | 00 to 15 | Panel on lesson 10. The stations are labelled as a teaching polyline. Retrieval and transfer on lesson 15 |
| 07 | 00 to 16 | Panel on lesson 08, with 1, 2, 4, and 8 elements against the analytical midspan. Retrieval and transfer on lesson 16. Standard-library analytical script |

A zero residual, a fine polyline, and a smaller element error each check a calculation. None of them shows that a built member is safe.

## Quality pass

The pass read the five host lessons, the beam and element modules, the five practice transfers, lesson 14, and the Course 07 question that described the uniform-load deflection as a cubic. That description was wrong. The exact field is a quartic. The correction is in lesson 08, lesson 14, the question bank, and the beam panel. The panel now draws the Hermite field and reports the relative L2 error from that field.

The other lessons in Courses 03 to 07 were not given new pictures. A search of those lessons found no second copy of the false cubic claim. Their existing examples, including the oscillator, the spring chain, the point-load beam, the shell mesh, the bar, the truss, and the triangle, stay their own examples. Lesson counts and prerequisites were not changed.

What the pass changed inside the existing release:

- accumulated force, equilibrium table, shear and moment diagrams, station chords, and the analytical-versus-element drawing, so the five stages are not one widget repeated;
- transfer questions that are not the previous number multiplied by 2.5/4;
- the analytical Python program now checks units, end conditions, slope symmetry, and a station outside the span;
- tests compare the solved field with the closed form 1/(n^4 sqrt(31)) and with a Simpson rule that does not use the element's Gauss points.

The register, the error table, the practice matrix, the picture map, and the architecture choices are in `COURSES_03_07_QUALITY_PASS.md`.
