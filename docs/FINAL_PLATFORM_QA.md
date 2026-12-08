# Final platform QA

Checked on 9 Dec 2026 against the integration tree. Counts come from `src/learn/map.js`, `src/learn/research.js`, and `src/rooms.js`, then from the files on disk.

## Inventory

| Item | Count | Source |
| --- | --- | --- |
| Courses | 16, all `available` | `COURSES` |
| Lessons | 264 files, none missing, none extra | lesson `href` against `courses/*/lessons/*.html` |
| Laboratories | 175 files, none missing, none extra | `LABS` against `courses/*/labs/*.html` |
| Pathways | 12. 01 and 02 `available`. 03 to 12 `partial`. Each has an href. | `PATHWAYS` |
| Research projects | 7 pages and 7 `PROJECTS` | `research/*/index.html` |
| Research publication in the learn map | `planned` for each study | `RESEARCH` in `map.js` |
| Supplemental AI modules | 0 | no matching files |
| Studio rooms | 40, in 5 chapters of 8 | `src/rooms.js` |

Lesson counts by course: 01:9, 02:14, 03:16, 04:16, 05:16, 06:16, 07:17, 08:19, 09:21, 10:20, 11:21, 12:21, 13:21, 14:21, 15:8, 16:8.

Laboratory counts: 01:1, 02:8, 03:10, 04:12, 05:14, 06:12, 07:12, 08:12, 09:16, 10:14, 11:14, 12:14, 13:14, 14:14, 15:4, 16:4.

`src/learn/map.js` is the curriculum and pathway source. Pathway pages are generated from it. A second status list is not maintained.

## Links and assets

518 HTML files were walked. After the Course 15 and 16 stylesheet repair, the Course 04 figure link, and the Course 15 beam link, the remaining unresolved references are template strings inside `scripts/write_pathways_11_12.mjs`. Those strings are not pages.

No site-root links such as `/courses.html` were found. Those would miss the GitHub Pages project path.

Shell pages (home, catalogue, pathways, learning, research) each contain the links to courses, pathways, learning, Studio, and research.

Geist is the vendored file `vendor/fonts/geist.woff2` (about 30 KB on the local load). Palatino Linotype, Consolas, and Cambria are named as local faces and are not downloaded.

No secret pattern was found in HTML, CSS, JS, Python, YAML, Markdown, or JSON outside `docs/`. No temporary machine path was found in shipped source outside `docs/` and `scripts/`.

## Learner journeys

Headless Chrome, local static server, 9 Dec 2026. A page load alone is not counted as success.

1. Homepage control "Start from the beginning" opened Course 01.
2. Lesson 04 hid the readout until a prediction. After the choice the readout was tension A 7.321 kN, tension B 8.966 kN, residual 0 kN. The assumption line says a zero residual is not a safety proof. Those tensions are the Course 01 worked joint.
3. Course 02 functions laboratory: Run the function at 25 kN gave 31.250 MPa and 0.3750 mm. At 40 kN it gave 50.000 MPa and 0.6000 mm. The page says it does not run Python. The same values come from `barReport` by hand: 25 kN and 40 kN on an 800 mm2 bar.
4. Shear laboratory: station 2.00 m is shear 8.00 kN and moment 16.00 kN m. Station 4.00 m is shear -4.00 kN and moment 8.00 kN m. Reset returns the station to 2.
5. Mesh laboratory: 2 columns gave 6 nodes and 4 triangles. 4 columns gave 10 nodes and 8 triangles. The page says this is not a Gmsh count. The beam laboratory tip stayed 0.004800 m at 2 elements and at 4 elements, with upward reaction 12000.0000 N.
6. Free-vibration laboratory: mass 1000 kg, stiffness 1.0e6 N/m, period 0.198692 s, circular frequency 31.622777 rad/s. Mass 2000 kg moved the period to 0.280993 s and the frequency to 22.360680 rad/s. That is `sqrt(k/m)` and `2 pi / omega`.
7. Pathways opened Course 05 from the statics pathway link.
8. All seven dossiers opened with no failed response. Each page has a limitation, synthetic, screening, or "not" sentence. ShellBench still shows 0.0566346 and 0.143377.
9. `academy-learn-v1` with lesson 01:04 in progress was still on the learning page after reload. The dashboard named "Vector addition and engineering equilibrium".
10. All 40 Studio rooms were cleared by pressing Try. A test-only hook, not present in the shipped `src/app.js`, set a vector that `judge` already accepted, then the page Try button ran. The cleared list reached 40. WebGL started. The room order was not edited.

## Calculations checked against the formulas, not the page text

Course 14 at 8 m and 12000 N/m: reaction 48000 N, moment 96000 N m, stress 72 MPa, deflection 0.015238095238095238 m, which is 8/525 m. Course 15 `deflectionM` matches that deflection. Course 05 reactions at 2 m are 8000 N and 4000 N, and at 4 m the left reaction is 4000 N. Course 04 chain displacements are 0.1 m and 0.2 m. Course 07 bar tip is 0.0008 m for one element and for four. Course 11 `nitiUpdate` at strain 0.001 from z = 0 returns 40 MPa, which is the classroom modulus times strain, not that value divided by 1e6. Course 12 `teachingGp(0.32)` absolute error is about 8.6e-9, and 3 of the 9 grid points are dominated. Course 13 A1-A3 is 423.9 at 80 km and at 800 km. A4 rises from 2.0754144 to 20.754144.

## Accessibility

Sampled on the homepage after a lesson visit, so Continue was present.

- Skip link is first in the tab order and shows a solid outline.
- Following stops: Academy, Continue, Home, Courses, Learning paths. Outlines were solid.
- Homepage images without an alt attribute: 0. Buttons and links with an empty accessible name: 0.
- A `main` landmark was present on the measured pages.
- Heading level jumps at 1440 px: none on the measured set.
- Body text on the homepage at 1440 px: contrast about 14.12 to 1.
- `prefers-reduced-motion: reduce` left root `scroll-behavior` at `auto`.
- Night figure text rgb(231, 238, 243) on rgb(16, 22, 28) is the pair already checked at about 15.5 to 1.

Not done: a screen reader pass, an automated WCAG scanner such as axe on every template, contrast of every muted caption, and keyboard completion of all 40 rooms without the test hook. The hook used the same `judge` as Try. It did not replace the button.

## Performance

Local headless Chrome, one navigation of the homepage. This is not field Core Web Vitals and not a CrUX report.

- DOM content loaded and load event: 109 ms.
- Navigation transfer size reported by the browser: 55353 bytes.
- Largest resources: `map.js` 61513, `research.js` 36567, `rooms.js` 36495, `geist.woff2` 29700, `home.css` 20202.
- Largest Contentful Paint was not recorded. The observer had no buffered entry.
- No page errors and no HTTP responses at 400 or above on the measured pages.

## Tests

Local Node v26.13.0, `node --test`, after the repairs: 213 tests, 210 passed, 3 failed.

Failures, not weakened:

- README boards quote: the file uses CRLF. The assertion expects LF. Pre-existing.
- Course 12 Python files and the Course 12 notebook: `ModuleNotFoundError: No module named 'pymoo'` on Python 3.15.0. Pre-existing. The workflow pins Python 3.12.

Course 12 on Python 3.12.15 with pymoo 0.6.2: pytest 20 passed.

Course 08 on Python 3.15: pytest 3 passed, 7 skipped (six CalculiX, one OpenSeesPy). Course 09: 13 passed, 1 skipped (OpenSeesPy). Course 10: 5 passed, 3 skipped (CalculiX). `ccx` is not on PATH. OpenSeesPy does not import.

Notebooks: 27 files, 31 code cells, 0 syntax errors. They were not executed. Jupyter is not installed.

## Browser console

No `pageerror` on the measured pages. No failed asset responses after the stylesheet repair.
