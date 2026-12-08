# Phase 2 report

Workspace: `C:\Users\ASUS\AppData\Local\Temp\studio-living-atlas-01`. The original checkout `C:\Users\ASUS\studio` was not edited. Nothing was published.

## Inventory

`src/learn/map.js` has 264 lessons in 16 courses. The older 248-lesson, 14-course figure is not this tree. `LESSON_VISUAL_MAP.md` has one entry per lesson. The objective is that lesson's stand paragraph. `COURSE_VISUAL_COVERAGE.md` names the scene on every lesson.

## What changed in this pass

Courses 11 to 14 no longer share one picture each.

- Course 11. Elastic line, plastic step, classroom return map, and a two-parameter comparison. The comparison changes E inside `nitiUpdate`. The caption says that is not a calibration, not a laboratory fit, and not the structural fuse.
- Course 12. Design breadth and depth, a stress slope, a seeded live-load sample, `teachingGp` beside `peakStressMPa`, and the nine-point `gridPoints` set. The surrogate gap keeps the beam value. The nine points are not the global front. pymoo does not run.
- Course 13. Member mass, the A1-A3 and A4 split, the module list, the steel and concrete responses, and a transport scenario. A1-A3 does not move when distance changes. None of these numbers is called a building life-cycle assessment. The factors are the course constants, not EPDs.
- Course 14. Workflow stages, configuration, seed, a teaching fingerprint, closed form against the integral, and a small manifest. The fingerprint is FNV-1a of the load string, not SHA-256. The page does not run Git or write a file.

Every lesson still loads `mount.js`. Reset, a typed number, and an out-of-range refusal were added to the shared controls. The range input remains for keyboard use. Nothing autoplays.

## Checks

`node --test test/visual.test.js` passed. It includes the two-spring displacements 0.1 m and 0.2 m, the Course 05 reactions summing to the load, equal bar tips for one and four elements, `teachingGp` at a training depth, the nine-point grid, the Course 13 module sum, and two different seeds.

Browser, headless Chrome, one lesson each:

| Lesson | Readout present | Invalid value | Overflow at 390 px | Page errors |
| --- | --- | --- | --- | --- |
| 11-16 identification | Classroom stress | Strain refused outside 0 to 0.05 | none | none |
| 12-12 Gaussian process | Surrogate mean | Depth refused outside 0.16 m to 0.55 m | none | none |
| 13-06 A1-A3 | A1-A3 | No free number. The modules are the course defaults. | none | none |
| 14-11 invariants | Closed form | Load refused outside 1000 to 30000 N/m | none | none |

The other 260 lessons were not each opened. The coverage table says so.

## Not done

Lesson prose was not rewritten. Laboratories and `studio.html` were not redrawn. No Three.js scene was added. A full keyboard and reduced-motion pass was not repeated on every lesson. The standard is that there is no autoplay, the controls are native inputs, and reduced motion removes transitions.
