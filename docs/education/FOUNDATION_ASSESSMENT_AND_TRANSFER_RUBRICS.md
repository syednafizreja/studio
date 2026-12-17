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

Written rubric, not scored by the page:

1. State what meets at the joint and which way the load points.
2. Sketch the two cables and the downward load, with angles from the positive x-axis.
3. Name the two unknown tensions and the known load, with units.
4. Write the horizontal equilibrium equation and the vertical equilibrium equation before calculating.
5. Compute cable B and keep the unit.
6. Substitute both tensions back and say whether the residual is about zero.
7. Say what the result does not establish: strength, a site measurement, or a safe structure.

A residual near zero means those two equations were solved. It is not validation against a measurement.

## Course 02 transfer

The case is not T1. The bar is 1.5 m long, 18 mm by 36 mm, 16 kN, 200 GPa. The checked number is the axial stress in MPa. Force over area, computed again outside `barReport`, matches the item.

Assumptions: a prismatic bar, an axial force, a linear elastic modulus, and a rectangular section.

The page does not run Python, NumPy, pandas, pytest, or git.

Written rubric, not scored by the page:

1. Name the inputs: length, both section dimensions, force, and modulus, each with a unit.
2. State the checks that reject a non-positive area or a non-positive modulus, without replacing the result by zero.
3. Compute the axial stress in MPa from force over area.
4. Name an assertion that would lock that stress, including a tolerance.
5. Say what a stress plot must include if a limit is being compared, and that a zoom needs a caption.
6. State what the number does not establish: a measured bar, a code check, or a safe member.
7. Name the file and the command a classmate would rerun. This page does not run that command.

## How a person would score the writing later

The seven lines are the rubric. A later human reading can mark each line present or absent. The browser does not do that. A full set of written lines plus a matching stress or tension is still not an oral defence, because nobody heard the learner answer a question.

## Coverage

Every published lesson in Courses 01 and 02 has a follow item whose inputs differ from the primary item by more than the tolerance. Where the old follow repeated a number printed on that lesson, the follow now uses a different load, angle, section, or table entry. The matrix is in `docs/implementation/FOUNDATION_LEARNING_ASSESSMENT_REPORT.md`.
