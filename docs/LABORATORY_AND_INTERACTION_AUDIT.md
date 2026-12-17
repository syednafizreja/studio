# Laboratory and interaction audit

175 laboratory HTML files are registered in `src/learn/map.js` and present on disk. None is extra. This audit separates three machines that the pages must not blur:

1. A browser teaching model. JavaScript evaluates a closed form or a small algorithm and draws it.
2. A local Python program. It runs only when the student executes it, and only if that interpreter and the libraries are installed.
3. An external solver. CalculiX, OpenSeesPy, Gmsh, and pymoo are not running inside the page.

A drawing produced by the first machine is not a finite-element solution. The better laboratory pages already say this in a callout. The audit’s job is to see whether the controls and the words match that sentence.

## Method

- Every laboratory file was scanned for `input`, `select`, `textarea`, `button`, and `type="range"`.
- Course 06 was read as the exception: the twelve HTML files contain an empty `<form id="controls">` and no input. `arch.html` states that the page does not run Python and that the picture is not a finite-element analysis. Controls are created in script.
- The published Course 05 support laboratory was fetched from GitHub Pages (`supports.html`, HTTP 200). It loads `../js/labs.js` and contains no `<input>`.
- The working tree adds `<input id="load" type="range" min="0" max="24" value="12" step="0.5">` to that page and to the other Course 05 laboratories listed in the uncommitted diff.
- No slider was moved in a browser in this pass. A control that appears only after script runs is not visible in the raw HTML. Claims about dragging are limited to what the source computes when the control is present.

## Control census, working tree

| Course | Labs | HTML controls present | Notes |
| --- | --- | --- | --- |
| 01 | 1 | 1 | Vector laboratory |
| 02 | 8 | 8 | Includes width and root-target sliders added in the working tree |
| 03 | 10 | 10 | Time-step control added in the working tree |
| 04 | 12 | 12 | Stiffness, digits, and column-scale controls added in the working tree |
| 05 | 14 | 14 | Load and station controls added in the working tree. Published `supports.html` has none |
| 06 | 12 | 0 in HTML | Script fills `#controls`. Not evidence of a dead page |
| 07 | 12 | 12 | Tip-force slider on stiffness, discrete, assembly, and boundary in the working tree |
| 08 | 12 | 12 | Deck page selects a whitelist of input files and does not solve them |
| 09 | 16 | 16 | OpenSees page is an analytical period slider plus an instruction to run a local script |
| 10 | 14 | 14 | Browser shell teaching models |
| 11 | 14 | 14 | Browser constitutive models |
| 12 | 14 | 14 | NSGA page selects a stored front |
| 13 | 14 | 14 | Synthetic inventory |
| 14 | 14 | 14 | Git and hash pages use text areas and buttons |
| 15 | 4 | 4 | Manuscript beam, figure, citation, doubled load |
| 16 | 4 | 4 | Selects over stored claims |

## Published versus working tree

The live site is the commit, not the working tree. On the fetched `supports.html` the student sees a support drawing, a readout element, the Python disclaimer, and no range control. The committed `labs.js` draws that page from `drawSupports(svg)` without a load argument, and it attaches listeners only to inputs that already exist. With no input in the HTML, the published support page does not offer a load to change.

The working tree’s Course 05 script reads `#load`, clamps it to 0–24 kN, and defaults to 12 kN. At that default the pin is 8 kN upward and the roller is 4 kN upward for the beam those functions encode. That behaviour is in the uncommitted `labs.js`. It is not what the public URL serves.

Same split for the Course 02, 03, 04, 07, and 09 laboratory diffs: the public pages are the versions without those new controls, unless the committed HTML already had them. The diff stat shows the control markup arriving in this uncommitted set. Do not describe the live laboratories as interactive on the strength of the working tree.

## Pages that are honest about the machine

These were opened.

- Course 06 `labs/arch.html`. Callout: JavaScript, same relations as `python/geometry.py`, not a finite-element analysis, not a form-found shell. Lengths in metres. Cyan parabola and sand circular arc.
- Course 12 `labs/nsga.html`. The stand says the seed control selects a front stored in `project/results.json`. The callout says the page does not run pymoo, OpenSees, scikit-learn, or CalculiX. The range is `min="0" max="2"`. If the file is missing, the page says no front is drawn and that absence is not a result.
- Course 05 published `supports.html`. Callout: JavaScript, same relations as `python/statics.py`, teaching model, not a finite-element analysis, not a building. The honesty of the words is ahead of the interactivity of the published file.
- Course 08 deck laboratory, from the working-tree diff and the course tests that mention it: a select limited to named `.inp` files, keywords and counts listed, `singular.inp` excluded, no solve.

## Relation to the lesson

A laboratory earns its place when it computes the relation the lesson just asked the student to write, on a range the lesson stated, in the lesson’s units.

| Laboratory | Lesson relation | Risk if the picture is read alone |
| --- | --- | --- |
| Course 05 supports, equilibrium, shear-moment | Beam reactions, shear, moment | Published page fixes 12 kN in the script’s text. A student cannot see the reaction change with the load. |
| Course 07 stiffness and assembly | Bar tip `PL/EA` | Must stay labelled as the closed form, not as CalculiX. |
| Course 08 deck and buckle | File inspection; Euler load as the analytical check | A buckling factor from one CalculiX build must not be drawn as the laboratory output. Lesson 09 already keeps the Euler load as the check. |
| Course 09 OpenSees page | Analytical period | The period slider is not an OpenSees run. The page tells the student to run the local script and not to invent a displacement if OpenSeesPy is missing. |
| Course 12 NSGA | Stored fronts | Seed 0, 1, or 2 is a file index. It is not an optimisation. |
| Course 15 defence laboratory | Doubled load on the teaching beam | A new load is a transfer check only if the original numbers are not the thing being scaled in view. |
| Course 16 count and boundary | Stored carbon marks and closed doors | Selecting a sentence is a reading activity. It is not a new life-cycle model. |

## Invariants worth locking when a control exists

These are the checks a later browser pass should perform. They are already the numbers the course scripts and tests name. This audit did not re-execute them in a page.

- Course 05 at 12 kN on the simply supported beam used by the lab: vertical reactions 8 kN and 4 kN, moment at the load 16 kN·m, shear jump equal to the load.
- Course 05 axial bar at 40 kN and 500 mm²: 80 MPa and 0.80 mm extension.
- Course 05 bending at 16 kN·m on the 50 mm by 200 mm rectangle: 48 MPa at the outer fibre.
- Course 02 tie at 20 mm by 40 mm and 25 kN: 31.25 MPa.
- Course 07 and the shared axial check: 40 kN, 2 m, 200 GPa, 500 mm², tip 0.0008 m, stress 80 MPa.
- Course 09 default oscillator: period about 0.1987 s at 1000 kg and 1×10⁶ N/m.
- Course 12 NSGA: three stored fronts, no change in a front when the solver is absent, because the solver is not called.

Reset and error behaviour, from the source rather than from a click: Course 12 says a missing results file draws nothing. Course 05’s working-tree reader clamps the load into 0–24 kN. Out-of-range typing on a range input is limited by the control. Text inputs on Course 14 need an empty-state sentence if the hash or the commit button is pressed on an empty box. That empty state was not clicked in this pass.

## Accessibility

The pages use a skip link, `lang="en-GB"`, and `aria-label` on several figures. Range inputs in the working tree have visible labels (“Load at 2 m, in kN”). The published support page has no control to label. Readout elements use `aria-live` on the NSGA page and a `pre` on the support page. A full keyboard and screen-reader pass was not done. The next laboratory slice should tab from the control to the readout and confirm the live region updates when the value changes.

## What to change first

1. Land the working-tree controls for Course 05 as their own change, with the 12 kN hand check above, and with the existing disclaimer left in place.
2. Do the same for Courses 02, 03, 04, 07, and 09, one course at a time, each with the number already in that course’s test.
3. Leave Course 06’s script-built forms alone unless a browser pass shows a form that stays empty.
4. Keep the NSGA, deck, OpenSees, and Course 16 pages as inspectors of stored or external work. Do not add a button that pretends to run pymoo or CalculiX in the browser.
