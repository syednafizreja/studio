# Foundation learning and assessment

Courses 01 and 02 now ask for a second problem after the worked check, name a recognisable mistake without printing the target, and, on the last lesson of each course, add retrieval items and one transfer challenge. The work is on `feature/foundation-learning-assessment`. It is not merged.

Baseline commit: `ff37c02231dbf54b558ea48a4f9014316d3f2a3c`. That commit is the pull request 7 merge. The branch had no upstream after it was created, so a later push cannot follow `main` by accident.

## What changed

The mastery pair stays the system of record. `pair` gives every side a stable id, `<lessonId>:primary` or `<lessonId>:follow`. A third miss used to open the worked number and move on. It now stays on the same item and opens a near-worked structure. Show the worked solution is a separate button, available after a miss. A correct entry after that reveal does not count as mastery.

`judgeSide` can attach a fault note when the entry matches a known confusion. The note is dropped if it contains the formatted target. Sign errors and factor-of-1000 errors still come from `judgeNumeric`, and those messages do not contain the target either.

Retrieval and transfer render on Course 01 lesson 08 and Course 02 lesson 13. Their answers and the written reasoning live in the page only. They do not write `academy-learn-v1` and they do not change the lesson mark. The scheduled review already stored in that key is still the persistent reminder.

The same miss rule applies to later courses, because they share `applyAttempt`. Their banks were not rewritten. A third miss there no longer reveals the number either. The default near sentence does not contain a target.

## Coverage

Worked primaries still use the lesson's own example. Follows that repeated a number printed on that lesson now use different inputs. Choice follows that were already a different case were left as choices.

| Course | Lesson | Follow now asks for |
| --- | --- | --- |
| 01 | 00 | Whether a residual near zero means the equations were solved |
| 01 | 01 | 3750 mm in metres |
| 01 | 02 | Magnitude of 4, 4, and 7 kN |
| 01 | 03 | Fy of 12 kN at 25 degrees |
| 01 | 04 | Cable A at 7 kN, 160 degrees, and 40 degrees |
| 01 | 05 | Weight of 20 kg |
| 01 | 06 | Cable B of 6 kN, rising 25 and 50 degrees |
| 01 | 07 | Cable A of 15 kN, rising 40 and 50 degrees |
| 01 | 08 | Cable B of 11 kN, rising 35 and 55 degrees |
| 02 | 00 | Where a trusted calculation must live |
| 02 | 01 | Area of a 16 mm by 32 mm section |
| 02 | 02 | Stress of 22 mm by 28 mm at 11 kN |
| 02 | 03 | Elongation of 1.8 m, 15 mm by 30 mm, 18 kN, 200 GPa |
| 02 | 04 | Mass of T1 at 7850 kg/m³, which that lesson does not print |
| 02 | 05 | A tolerance comparison, as a choice |
| 02 | 06 | Interpolation of the tie table at 15 kN |
| 02 | 07 | Condition number of 150000 N/m and 250000 N/m |
| 02 | 08 | How a zoomed axis should be named |
| 02 | 09 | u2 of 120000 N/m, 180000 N/m, 360 N, and 240 N |
| 02 | 10 | Stress of 26 mm by 26 mm at 13 kN |
| 02 | 11 | Stress a test would lock for 19 mm by 27 mm at 8 kN |
| 02 | 12 | What a classmate must rerun |
| 02 | 13 | Elongation of 1.7 m, 25 mm by 20 mm, 9 kN, 200 GPa |

Course 01 retrieval on lesson 08: 850 mm in metres, magnitude of 9, 12, and 0 kN, Fx of one 8 kN force at 200 degrees, and cable A of a 4 kN joint rising 20 and 70 degrees. Course 02 retrieval on lesson 13: a loop that prints five lines for six loads, area of 19 mm by 21 mm, interpolation at 12 kN, a blank force cell, and stress of 13 mm by 17 mm at 6 kN.

## Transfer

Course 01: 12 kN down, cable A 25 degrees above the negative horizontal, cable B 55 degrees above the positive horizontal. The checked value is cable B. Both tensions are positive and the residual is under 1e-9, by `jointFromWords` and by a separate expansion of the same equilibrium equations. The written lines ask for the physical system, a free-body diagram with coordinates, the unknowns and units, both equilibrium equations, the solution, the residual, and the assumptions and limits. The page does not score that writing.

Course 02, first pass: one bar, 1.5 m, 18 mm by 36 mm, 16 kN, 200 GPa. The quality pass below replaces that single stress check with a local project.

The rubrics are in `docs/education/FOUNDATION_ASSESSMENT_AND_TRANSFER_RUBRICS.md`. The textarea is not scored.

## Quality pass

The Course 02 transfer is now a local Python project at `courses/02-python-engineering/project/transfer/`. The dataset `hanger_bars.csv` has eight hangers written for the lesson, not T1 and not measurements. H6 has no force, H7 has a width of zero, and H8 has no modulus. `study.py` loads the file with pandas, prints the shape and the cells, and classifies the rows with the course check. It does not calculate the accepted rows and it does not fill a blank with zero. The learner writes `member_report` and `save_stress_plot`. `test_hanger.py` checks the rejection, the axis labels, and locks H1 at 25.462963 MPa and 0.203704 mm with a tolerance. That hand test fails until the function exists. The run commands are in the project brief, in `exercises/RUN.md`, and on lesson 13.

The browser item now asks for hanger H3. The lesson does not print that stress. The page remains a JavaScript model and does not run `study.py`.

The third-miss rule was already shared. A new test walks hint, step, near, explicit reveal, and a correct entry after reveal on the first item of every bank from Course 01 through Course 16, and asserts that entry is not mastery. Course 03 lesson 00 and Course 10 lesson 00 were exercised in the browser the same way. Their lesson text and question banks were not edited.

## Execution workflow

`study.py` now has one command for both states. Before the learner writes the two functions, it prints the table and the row classes, then stops on `NotImplementedError` without a stress table or a figure. After `member_report` and `save_stress_plot` exist, the same command prints the result table with units and saves `project/transfer/samples/hanger_stress.png`. `main` does not calculate the stress itself. The axis helper draws from 0 to 280 MPa so the 250 MPa classroom line is on the figure. The two `once_you_write` tests stay red until those functions exist. The other hanger tests pass on the starter.

## Diagnostic examples

- 3750 left as millimetres, or 850 left as millimetres, is a factor-of-1000 partial. The message names the factor and not the metre value.
- Fy answered with the cosine component says to use sine.
- Fy answered with `Math.sin` of the degree number says the angle was treated as radians.
- Fx at 200 degrees with the sign dropped is a sign partial.
- A cable answer that matches the other cable, or that repeats the load, says so.
- An area reported in square metres, a stress reported in pascals, and a copied T1 or printed-mean value are named as those mistakes.

## What this does not claim

A browser pass is one response. Mastery of a pair is not professional competence and not an oral defence. A residual near zero does not show that a joint is safe. A screen reader was not run. Courses 03 to 16 did not receive new follow items. The guided panels still show their own live numbers, which is why the 12 kN follow uses 25 degrees rather than 20: the lesson 04 panel's default joint already displays 4.104 kN for a different question.

## Merge class

Two-way door. Revert restores the old third-miss behaviour. No schema migration, no new key, no accounts, no change to course counts, prerequisites, or colour tokens. Blast radius is medium because every course shares the miss rule. Runtime proof is the suite and the browser pass in `docs/implementation/FOUNDATION_LEARNING_ASSESSMENT_TEST_REPORT.md`.
