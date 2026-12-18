# Courses 03 to 07

One release. The lessons already on main stay. The new thread is the simply supported beam in `src/mechanics/bench-beam.js`: 6 m, 4 kN/m, 50 mm by 200 mm, 200 GPa.

Course 05 and Course 07 take the span, the intensity, the modulus, and the section from that file. Course 03 meets it as an integral, and the lesson says the older 12 kN/m on 4 m example is a different load. Course 04 solves the two reaction equations with the existing elimination. Course 06 samples the elastic curve as four equal stations and says that polyline is not a Gmsh mesh. Course 07 compares 1, 2, 4, and 8 beam elements with 5 w L^4 / (384 EI).

The last lesson of each course has a retrieval item and a transfer item. The transfer load is 2.5 kN/m on the same span, except Course 06, which changes the segment count to 5. Revealing a mastery answer still does not count as mastery. The written lines are not scored and are not an oral defence.

`python/bench_beam.py` prints the analytical reaction, midspan moment, and midspan deflection. It does not assemble an element. The panels do not run Python or CalculiX.

What this release does not do: it does not add a course or a laboratory, it does not change prerequisites or colours, and it does not rebuild Courses 08 to 16. A smaller element error is not a measurement of a built beam.

The branch is `feature/mathematics-to-computational-mechanics`, based on merge `eda0004c9e78b0aef675f3893aae45323c0e1026`. It is not merged.
