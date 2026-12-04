# Tolerances

Educational text CC BY 4.0.

| Check | Tolerance | Meaning |
| --- | --- | --- |
| JavaScript snapshot against `python/check_course.py` | 1e-8 + 1e-9 times the larger absolute value | The two implementations of the classroom arithmetic agree. |
| Closed-form stress against M y / I | 1e-9 MPa in the unit test | The bending formula was rearranged, not replaced. |
| Central difference against the analytical depth slope | relative gap below 1e-6 at a step of 1e-4 m | The step is small enough for this smooth beam. It is not a universal step. |
| Objective-gradient cosine | absolute cosine below 0.98 at the reference section | Carbon and stress are not the same direction. |
| Classroom calibration gate | at least 200 samples and coverage within 0.02 of the claim | The 20-row table fails this gate. Passing it would still be a classroom rule, not a proof of calibration. |

These gates were not opened to hide a failed comparison.
