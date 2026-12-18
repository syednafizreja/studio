# Foundation assessment and transfer rubrics

Three different records exist. They are not interchangeable.

| Record | What it stores | What it does not claim |
| --- | --- | --- |
| Lesson mark | The numeric and choice checks already on the page passed in this browser | Mastery, a defence, or a safe design |
| Mastery pair | The worked item and then an independent item, both accepted without using the revealed value | Professional competence |
| Retrieval and transfer | One response during this page view | A stored grade, an oral defence, or a change to the lesson mark |

The explain boxes already on the lessons remain length gates. They do not gate the lesson mark. The transfer textarea is the same kind of evidence: written, unscored, and gone when the page closes.

## Course 01 transfer

The case is not the worked joint and not the mini-project. A 12 kN load points downward. Cable A rises 25 degrees above the negative horizontal. Cable B rises 55 degrees above the positive horizontal. The checked number is the tension in cable B.

Assumptions stated on the item: the cables carry tension only, the joint is a particle, the load is vertical, and cosine and sine use angles from the positive x-axis.

An independent expansion of the same equilibrium equations agrees with `jointFromWords` and leaves a residual under 1e-9. Both tensions are positive. The prompt does not print either tension.

The seven written lines ask for the physical system, a free-body diagram with coordinates, the unknowns and their units, both equilibrium equations, the numerical solution, the residual, and the assumptions and limits. The page does not score those lines.

Written rubric, not scored by the page:

1. Describe the physical system: which members meet, and which way the 12 kN load acts.
2. Sketch a free-body diagram. Put +x to the right and +y up, and mark both cable angles from the positive x-axis.
3. Name the two unknown tensions and the known load, each with a unit.
4. Write the horizontal equilibrium equation and the vertical equilibrium equation before any arithmetic.
5. Solve for the tension in cable B and keep the unit.
6. Substitute both tensions back and state the equilibrium residual.
7. State the assumptions you used. Say that the residual does not establish strength, a site measurement, or a safe structure.

A residual near zero means those two equations were solved. It is not validation against a measurement.

## Course 02 transfer

The local project is `courses/02-python-engineering/project/transfer/`. The table is eight hangers, not T1 and not `data/bars.csv`. H6 has no force, H7 has a zero width, and H8 has no modulus. `study.py` loads that file, prints the table, and names those rows. It does not calculate the accepted rows and it does not write zero into a blank. The learner writes `member_report` and `save_stress_plot`. `test_hanger.py` checks the rejection, the axis labels, and one locked hand value with a tolerance.

The browser check asks for the axial stress in hanger H3. That number is not printed on the lesson. The page does not run `study.py`, pandas, Matplotlib, or pytest, and it does not score the written lines.

Written rubric, not scored by the page:

1. Load `hanger_bars.csv` and record the row count, the column names, and which cells are blank.
2. Validate length, both section dimensions, force, and modulus. Keep a blank cell blank.
3. Report H6, H7, and H8 by name. Do not replace a missing force, a zero width, or a missing modulus with zero.
4. Calculate area, axial stress, and elongation for each accepted row, with consistent units.
5. Point at the automated test that locks H1 with a tolerance. This page does not run pytest.
6. Save a plot of stress against force, with units on both axes, the axis starting at zero, and 250 MPa labelled as a classroom limit.
7. State what the stresses do not establish: a measured bar, a code check, or a safe member.
8. Name `study.py` and the pytest command a classmate runs from `courses/02-python-engineering`. This page does not run that command.

The 250 MPa line is the course's steel classroom limit. It is not an allowable stress for the aluminium hangers and it is not a code clause.

## How a person would score the writing later

The lines above are the rubric. A later human reading can mark each line present or absent. The browser does not do that. A full set of written lines plus a matching stress or tension is still not an oral defence, because nobody heard the learner answer a question.

## Coverage

Every published lesson in Courses 01 and 02 has a follow item whose inputs differ from the primary item by more than the tolerance. Where the old follow repeated a number printed on that lesson, the follow now uses a different load, angle, section, or table entry. The matrix is in `docs/implementation/FOUNDATION_LEARNING_ASSESSMENT_REPORT.md`.
