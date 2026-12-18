# Foundation learning and assessment test report

Python 3.12.15 and pymoo 0.6.2. The interpreter is the virtual environment at `C:\Users\ASUS\Research\studio-implementation-2026-12-17\py312-test`. The Windows Store `python.exe` stub was not used.

## Node suite

`node --test` on the final tree: 251 passed, 0 failed, 74.7 s.

The previous baseline on this commit's parent was 246 passed. The count rose by 5 because `test/foundation-practice.test.js` added five tests. No earlier test was deleted. The mastery-walk test in `test/learn.test.js` was updated because a third miss no longer reveals the answer. It now expects kind `near`, then `revealCheck`, then `revealed-advance` with mastery still false.

The five new tests check:

- every Course 01 and Course 02 side, retrieval item, and transfer item has a unique id, a finite result, and a string unit when it is numeric;
- prompt, hint, step, near sentence, worked explanation, and fault text do not contain the formatted target;
- the follow value is absent from that lesson's HTML;
- a wrong choice message does not contain the correct option's label;
- a stored miss count of 3 survives `normaliseState`, and reveal does not grant mastery;
- sine/cosine, radians, sign, factor of 1000, square metres, and a loop diagnosis;
- six joints have positive tensions and a residual under 1e-9, matching a separate trigonometric expansion;
- three bar stresses match force over area written beside `barReport`;
- the new spring condition number matches the eigenvalue ratio;
- lesson 08's bank JSON still does not contain 4.062 or 6.223;
- the practice submit path does not call `saveLearn`, and the sources do not call `eval`.

Running the suite also rewrites generated sample plots and tables. Those paths were restored with `git restore` and are not in the diff. `git diff --check` reports no conflict markers and no trailing whitespace on the committed files.

## Browser

Microsoft Edge 159.0.4402.55, Playwright, headless, reduced motion, light scheme. A local static server on 127.0.0.1:8773 served this worktree.

32 foundation pages (Course 01 lessons 00 to 08, the vector laboratory, Course 02 lessons 00 to 13, and the eight Course 02 laboratories) at 360, 390, 414, 768, 1024, 1280, 1440, and 1920 px. No document overflow, no panel past the viewport edge, no console or page error, and lesson 04's worked solution stayed hidden at every width. 44 range inputs had a minimum below the maximum, and each one accepted both endpoints.

Practice, by keyboard, on lesson 03 at 1280 px:

- three wrong entries on the worked component did not show -8.660;
- the status walked hint, step, then near-worked structure;
- Show the worked solution, activated from the keyboard, then showed -8.660;
- entering that value did not mark mastery and opened the 12 kN, 25 degree follow;
- three further misses did not show 5.071;
- the sine hint was present;
- an explicit reveal then showed 5.071.

Lesson 08: five practice headings. A wrong length did not show 0.8500. 0.85 m reported that the lesson mark was unchanged. The transfer box kept its writing after a wrong tension, and that miss did not show 11.043. The transfer field's accessible name was "Answer, in kN", described by the prompt. Lesson 13 showed six practice headings and the sentence that the page does not run Python.

Screenshots, not committed: `lesson03-miss-1280.png`, `lesson03-reveal-1280.png`, `lesson08-practice-1280.png`, `lesson13-practice-390.png`, `lesson04-panel-360.png`, under `C:\Users\ASUS\Research\studio-foundation-assessment\screenshots`.

## Accessibility limit

The checks above use the accessibility tree (names, descriptions, live status, focus, slider minimum and maximum) and the keyboard. A screen reader is not installed here, so this is not a screen-reader pass.

## Numerical spot values

These are the accepted results from the course functions. The lesson HTML does not contain the follow values. Joints were also expanded by hand. Bars were also computed as force over area.

| Item | Accepted result |
| --- | --- |
| 12 kN at 25 degrees, Fy | 5.071 kN |
| 7 kN, 160 and 40 degrees, cable A | 6.192 kN |
| 6 kN, rises 25 and 50, cable B | 5.630 kN |
| 15 kN, rises 40 and 50, cable A | 9.642 kN |
| 11 kN, rises 35 and 55, cable B | 9.011 kN |
| 4 kN, rises 20 and 70, cable A | 1.368 kN |
| 8 kN at 200 degrees, Fx | -7.518 kN |
| 12 kN, rises 25 and 55, cable B | 11.043 kN |
| 16 mm by 32 mm area | 512 mm2 |
| 22 mm by 28 mm at 11 kN | 17.86 MPa |
| 1.8 m, 15 by 30 mm, 18 kN | 0.360 mm |
| Tie table at 15 kN | 0.225 mm |
| Springs 150000 and 250000 N/m | condition number 9.16 |
| Chain 120000, 180000, 360 N, 240 N, u2 | 6.333 mm |
| 26 mm by 26 mm at 13 kN | 19.23 MPa |
| 19 mm by 27 mm at 8 kN | 15.59 MPa |
| 1.7 m, 25 by 20 mm, 9 kN | 0.153 mm |
| 19 mm by 21 mm area | 399 mm2 |
| Tie table at 12 kN | 0.180 mm |
| 13 mm by 17 mm at 6 kN | 27.15 MPa |
| 1.5 m, 18 by 36 mm, 16 kN | 24.69 MPa |

Agreement of a code test with these figures is not a measurement of a built member.

## Quality pass

The 251-pass run above is the baseline for this pull request. It was not discarded. The quality pass added two tests and ran the suite again.

`node --test` with Python 3.12.15 and pymoo 0.6.2: **253 passed, 0 failed, 97.5 s**. The two new tests are the shared-engine reveal walk for Courses 01 to 16, and the local hanger project.

The hanger check runs `project/transfer/study.py`, which exits 0, names H6, H7, and H8, and does not print a stress. `pytest project/transfer/test_hanger.py -k "not hand"` passes: the blank and zero-width rows stay out, and the plot axes read "Axial force (kN)" and "Axial stress (MPa)", start at 0, and label 250 MPa as a classroom limit. The hand test is present, locks 25.462963 MPa and 0.203704 mm with tolerances, and fails with `NotImplementedError` until the learner writes `member_report`. An independent force-over-area calculation matches those locked figures. The lesson HTML does not contain them, and it does not contain H3's displayed stress 16.41 MPa.

Edge 159.0.4402.55 again. Lesson 13 at the eight widths did not overflow. Course 03 lesson 00 and Course 10 lesson 00, by keyboard: three misses did not show `10.0` or `0.2000`, the hint, step, and near-worked structure appeared in that order, the reveal showed the formatted value, and entering it did not award mastery. Lesson 13's practice miss for H3 did not show 16.41. A screen reader is still not installed, so that pass remains outstanding.

Screenshots for this pass, outside the repository: `lesson13-transfer-360.png`, `lesson13-transfer-1280.png`, `lesson13-practice-390.png`, `course03-reveal-1280.png`, `course10-reveal-1280.png`, and `lesson08-transfer-1280.png`.

## Workflow wiring

`main` now classifies every row, then calls `member_report` on the complete rows only and `save_stress_plot` on those reports. While either function still raises `NotImplementedError`, the command exits 0, prints that the function is still an exercise, and does not write `samples/hanger_stress.png` or a stress table.

Starter tests, `pytest project/transfer/test_hanger.py -k "not once_you_write"`: 5 passed. They cover the blank and rejected rows, the axis helper from 0 to 280 MPa, the stop before a calculation, and a monkeypatched run in which only H1 to H5 reach the calculation and the plot.

Learner tests, `-k once_you_write`: 2 failed with `NotImplementedError` on the published starter. They are `test_h1_hand_values_once_you_write_member_report` and `test_save_stress_plot_once_you_write_it`. A reference implementation that is not in the repository was substituted only long enough to run those two tests: both passed, and the saved file was a PNG of 20421 bytes whose vertical axis ran from 0 to 280, with five complete hangers and neither H6 nor H7. The independent H1 values remain 432 mm2, 25.46296296 MPa, and 0.20370370 mm.

`node --test` after this wiring, again on Python 3.12.15 and pymoo 0.6.2: **253 passed, 0 failed, 96.3 s**. The count is unchanged from the quality pass because the new hanger checks sit inside the existing test. The 251-pass run remains the baseline recorded above.
