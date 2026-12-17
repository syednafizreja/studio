# Visual learning audit

Scope: the scene mounted on each of the 264 lessons by `sceneFor` in `src/atlas/visual/plan.js`, and the way `src/atlas/visual/mount.js` inserts it. Laboratories are in the laboratory audit. This pass did not restyle anything. The editorial palette and the dark laboratory theme stay.

## How a lesson picture is chosen

`mount.js` runs on a lesson page, builds `section.visual-studio`, and calls `visualPlan(course.id, lesson)` then `mountScene`. A missing scene id falls through to `reading`. The picture is therefore a function of course id and lesson id, not of a tag inside the lesson HTML. Changing a lesson’s words does not change its picture until `sceneFor` changes.

`scenes.js` already has a slider pattern: one or two ranged inputs, a readout, sometimes a predict-choice, and an explain sentence. Several of those sentences already say the figure is not a measured truss or not a solver. That pattern is the right material to reuse.

The SRI simulation review used for the main audit counts an effect for tools that have an underlying model and that let the student change an input. A static diagram can still be the right picture. It does not inherit the simulation effect. Mounting a model of a different physical system does not inherit it either.

## Scene census

Lesson counts from the inventory script, which imported the working-tree `sceneFor`.

| Scene id | Lessons | Where |
| --- | --- | --- |
| oscillator-09 | 21 | all of Course 09 |
| shell-beam | 20 | all of Course 10 |
| pipeline | 19 | all of Course 08 |
| fem-bar | 17 | all of Course 07 |
| code-force | 14 | all of Course 02 |
| repro-beam | 8 | all of Course 15 |
| reading | 8 | all of Course 16 |
| repro-manifest | 8 | late Course 14 |
| elimination | 7 | Course 04 lessons 03–09 |
| derivative, chain, curve, elastic, identify | 6 each | blocks inside 03, 04, 06, 11 |
| area, oscillator, rotate, mesh-note, return-map, opt-space, lca-member, repro-flow | 5 each | blocks |
| joint-code | 4 | Course 01 lessons 05–08 |
| plus single-lesson scenes | 1 each | Course 01 units, joint; Course 05 axial, torsion, bending, deflection, energy, combined |

Forty scene ids cover 264 lessons. The compression is reasonable inside a block that is genuinely one system, such as Course 01 lessons 05–08 staying on the cable joint while the student learns to code it. It is not reasonable when the lesson objective changes system.

## Courses where one scene covers unrelated objectives

### Course 07, `fem-bar` on all 17 lessons

Lesson titles include the weak form, the bar, assembly, a beam element, quadrature, plane stress, the constant-strain triangle, mesh, and convergence. The mounted scene stays the bar. Lesson 11’s text is a 2 m by 0.02 m patch and a constant stress of 80 MPa. A bar slider does not show a triangle, a Jacobian, or a mesh.

Impact: high. This is the course in which students learn what an element is. The picture should be the element named in the heading.

Correction: keep `fem-bar` for the bar lessons. Add a triangle scene for the CST lesson using the patch already in `cst_patch.json`. Add a two-element assembly scene for the assembly lesson. Point mesh and convergence at a segment count, which `scenes.js` already knows how to draw for other courses.

### Course 09, `oscillator-09` on all 21 lessons

The honest classroom object is one oscillator. A single scene can serve the free-vibration and resonance lessons if the slider is mass, stiffness, or damping and the readout is period or amplitude. It cannot serve a ground-motion signal, a response spectrum, two degrees of freedom, modal combination, or a diaphragm idealisation. Those lesson titles are in the Course 09 index.

Impact: high. The live stand already overclaims nonlinear seismic analysis. A single oscillator picture on every lesson makes the overclaim look illustrated.

Correction: one oscillator scene for the single-degree lessons, with the controls the laboratory already uses. A two-mass scene for the two-degree lesson. A spectrum is a plot of a stored ordinate against period, labelled as stored, not as a new analysis. Do not draw a building and call it the oscillator.

### Course 10, `shell-beam` on all 20 lessons

Curvature, membrane versus bending, a funicular, force density, thickness, buckling, and a nonlinear path are different relations. One beam-like shell picture collapses them.

Impact: high, for the same reason as Course 07.

Correction: curvature and funicular can share the arch sampler already used in Course 06 if the caption says it is a curve, not a shell analysis. Thickness gets the thickness slider that already exists in `scenes.js`. Buckling gets a load factor and a statement that the picture is not CalculiX. Force density gets a network with a residual, which the Course 10 laboratory already computes.

### Course 08, `pipeline` on all 19 lessons

A workflow diagram is the right picture for the lesson about the workflow. It is the wrong picture for element choice, a Newton residual, a hysteresis loop, and a modal result. The pages already say the browser does not solve the deck.

Impact: medium. The risk is that a pipeline graphic is read as a solved model.

Correction: keep the pipeline for the workflow lesson. For the Newton lesson, plot residual against iteration from the JavaScript model the nonlinear laboratory already uses. Label every other panel with the file it is reading and the sentence “this page did not run the solver.”

### Course 02, `code-force` on all 14 lessons

Lessons move from the environment and types through NumPy, plots, tests, and git. A force diagram illustrates the bar those programs analyse. It does not illustrate a merge, a test failure, or a dataframe.

Impact: medium. The bar is a fair running example if the caption names the lesson’s actual topic. As the only picture, it hides the topic.

Correction: keep the bar where the lesson computes the bar. For tests, show a passing and a failing assertion. For git, show a three-commit line. Those can be small SVG scenes, not WebGL.

### Courses 15 and 16, one scene each

Course 15 is the teaching beam written as a manuscript. `repro-beam` fits that module if every lesson is about that beam. Course 16’s lessons are seismic models, shells, a return map, a non-dominated set, a carbon count, a pavement, and a next study. `reading` on all eight is a placeholder.

Impact: medium for Course 16, low for Course 15 if the beam caption stays tied to the manuscript’s limits.

Correction: Course 16 should mount the scene of the classroom course it is warning about, with the dossier’s limit in the caption. Reuse `oscillator-09`, `shell-beam`, `return-map`, `opt-pareto`, and the carbon scene. Do not draw the research geometry.

## Courses where the mapping is already specific enough to extend

Course 01. `sag` on lesson 00 matches the washing line in the text. `units`, `vector`, and `joint` match lessons 01–04. `joint-code` on lessons 05–08 is the same joint, now as a program. Keep that.

Course 05. Supports, truss, shear and moment, axial, torsion, bending, deflection, energy, and combined stress each have a scene. Lessons 13–15 fall back to `beam-support`, which is reasonable for a frame only if the caption says the picture is the beam’s support idea and not the frame. Check those three captions when the scene map is next edited.

Course 03. Derivative, then area, then oscillator follows the lesson blocks. Inside the derivative block, a limit lesson and a related-rates lesson share a picture. Acceptable if the slider is the same function the lesson differentiates.

Course 04. Matrix, elimination, then a spring chain. The chain is the right picture for assembly and the project. It is a weak picture for SVD. A 2-by-2 singular-value sketch is enough.

Course 06. Rotate, curve, then a mesh note. The mesh lessons are where a sampled surface earns the picture. Gmsh and FreeCAD lessons should show a mesh statistic or a file outline, not a claim that Gmsh ran.

Courses 11–14. The map already changes scene inside the course (`elastic`, `plastic`, `return-map`, `identify`; optimisation blocks; LCA blocks; reproducibility blocks). The next edit is to check each boundary, not to replace the set.

## Interaction and consistency

From `scenes.js`, the mounted scenes that define `controls` use ranged sliders and update a readout in the same function that draws. That is the right contract: one state object, one equation, one picture. New scenes should follow it.

Gaps:

- A scene shared by many lessons cannot update “the” equation of the lesson, because the lesson equation changes and the scene does not.
- Predict-choices exist on some scenes (`area`, `curve`, energy). They are not on the bar, the oscillator-09 scene, or the shell scene. A predict step is worth adding only where the lesson asks for a direction of change before the slider moves.
- The visual panel does not set the lesson’s `data-check` state. A student can play with the figure and still fail the lesson check, or the reverse. That separation is correct. The caption should say the figure is practice and the check is the mark.

## Static alternative

The lesson text and the SVG or canvas need a text readout. Scenes that already write a sentence into the panel meet that need. Scenes that are only a picture need the readout the laboratories already use (`pre.step-readout`). Course 16’s `reading` scene should be that sentence, not an empty stage.

## What not to build

- A unique 3D studio for each lesson.
- A WebGL model of a building, a pavement, or a canopy on Course 16.
- A new colour theme.

## First visual slice

Change `sceneFor` for Course 07 only. Map the bar lessons to `fem-bar`, the assembly lesson to a two-element bar, and lesson 11 to a triangle patch whose stress readout is 80 MPa at the published load and area. Verify the readout against `fem.js` (`E`, `L`, `A`, and 40 kN). Leave every other course’s scene map untouched in that slice.
