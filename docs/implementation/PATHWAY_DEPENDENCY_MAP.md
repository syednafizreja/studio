# Pathway dependency map

All twelve pathways stay `publication: "available"`. Available means the pages exist and can be opened. It does not mean the path contains every course its own courses require, and it does not mean the path is a complete programme.

External requirements below are the required courses of the pathway's own courses that are not themselves on the pathway. Each of those courses has entry conditions of its own, listed on its page. They are not added to `path.courses`, because putting them there would pretend they are part of the specialisation.

| Path | Main courses | First lesson | Required courses outside the path | What it does not include |
| --- | --- | --- | --- | --- |
| 01 Foundations | 01, 03, 04 | Course 01 lesson 00 | 02 | Programming. Course 02 is required before 03 and 04. |
| 02 Programming | 02 | Course 02 lesson 00 | 01 | Equilibrium. |
| 03 Geometry | 06 | Course 06 lesson 00 | 01, 05 | ShellForm, and a finite-element analysis. |
| 04 Mechanics | 05, 10 | Course 05 lesson 00 | 01, 04, 06, 07 | A design-code shell. Course 10 is an educational shell. |
| 05 Finite elements | 07, 08 | Course 07 lesson 00 | 04, 05, 06 | A design-code shell. The browser does not run CalculiX or OpenSeesPy. |
| 06 Materials | 11 | Course 11 lesson 00 | 05 | A validated alloy, and the diagrid fuse. |
| 07 Seismic | 09 | Course 09 lesson 00 | 03, 05 | A design-code check, a multi-record campaign, and a fibre-section building. Hysteresis stays a teaching model. |
| 08 Optimisation | 12 | Course 12 lesson 00 | 01, 03, 05 | A rerun of the diagrid campaign. The page does not run pymoo. |
| 09 Carbon | 13 | Course 13 lesson 00 | 05, 12 | A building life-cycle assessment and a third-party EPD. |
| 10 Reproducibility | 14 | Course 14 lesson 00 | 02, 05 | A claim that every later project is reproducible. |
| 11 Publication | 15 | Course 15 lesson 00 | 05, 14 | Publication. |
| 12 Specialisations | 16 | Course 16 lesson 00 | 15 | A rerun of any study. Courses 09 to 13 are review before the matching lesson, not a gate on lesson 00. |

`pathways.html` prints `outsideScope` and a link to `entryLesson` on every row. The catalogue sentence says that available does not mean the path contains every course it depends on.

`test/slice01.test.js` checks that every entry file exists, that every external required id is absent from that path's `courses` array, and that the page contains the scope sentence. Pathway 01's external list is exactly Course 02. Pathway 04's external list includes Course 07.
