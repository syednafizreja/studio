# Courses 03 to 07

One release. The lessons already on main stay. The new thread is the simply supported beam in `src/mechanics/bench-beam.js`: 6 m, 4 kN/m, 50 mm by 200 mm, 200 GPa.

Course 05 and Course 07 take the span, the intensity, the modulus, and the section from that file. Course 03 meets it as an integral, and the lesson says the older 12 kN/m on 4 m example is a different load. Course 04 solves the two reaction equations with the existing elimination. Course 06 samples the elastic curve as four equal stations and says that polyline is not a Gmsh mesh. Course 07 compares 1, 2, 4, and 8 beam elements with the analytical quartic. The midspan node matches from two elements upward. The relative L2 error of the Hermite field does not. That error, and the slower curvature error, are computed from the solved field. See `docs/education/COURSES_03_07_QUALITY_PASS.md`.

The last lesson of each course has a retrieval item and a transfer item. The transfers ask for an accumulated force to 2 m, the moment equation's right-hand side, the moment at 2 m, a station coordinate, and the one-element midspan. They are not the 4 kN/m result scaled by 2.5/4. Revealing a mastery answer still does not count as mastery. The written lines are not scored and are not an oral defence.

`python/bench_beam.py` prints the analytical section, reaction, shear, moment, and midspan deflection. It does not assemble an element. The panels do not run Python or CalculiX.

What this release does not do: it does not add a course or a laboratory, it does not change prerequisites or colours, and it does not rebuild Courses 08 to 16. A smaller element error is not a measurement of a built beam, and eight elements are not a general accuracy claim.

The branch is `feature/mathematics-to-computational-mechanics`, based on merge `eda0004c9e78b0aef675f3893aae45323c0e1026`. It is not merged.
