/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Lesson pictures call the course modules. They do not invent a second formula. */

import { beamState, formatDeflection, formatMoment, formatNewton } from "../beam-model.js";
import { el, mm, mountPanel, mpa, num, svg } from "./kit.js";
import { laterScenes } from "./scenes-11-14.js";
import { components2d, convertUnit, weightN, workedJoint, twoCableJoint } from "../../../courses/01-engineering-foundations/js/foundations.js";
import { centralDifference, MASS_KG as MASS_03, motion, motionVelocity, naturalFrequency, riemann } from "../../../courses/03-calculus-differential-equations/js/maths.js";
import { classroomChain, springLocal, STIFFNESS_N_PER_M } from "../../../courses/04-linear-algebra-numerical-methods/js/linalg.js";
import {
  axialBar,
  barStrainEnergyJ,
  beamReactions,
  bendingStressPa,
  BEAM_L_M,
  BEAM_P_N,
  combinedStressPa,
  deflectionDownM,
  DEPTH_M,
  momentPointNm,
  torsionShearPa,
  truss,
} from "../../../courses/05-statics-structural-mechanics/js/statics.js";
import { parabolaHeight, rotateXy } from "../../../courses/06-computational-geometry/js/geometry.js";
import { assembleBar, BAR_N_N, barShape } from "../../../courses/07-finite-element-methods/js/fem.js";
import { circularFrequency, freeResponse, MASS_KG as MASS_09 } from "../../../courses/09-structural-dynamics/js/dynamics.js";
import { beamTip } from "../../../courses/10-shell-mechanics/js/shell.js";
import { nitiUpdate, plasticUpdate } from "../../../courses/11-computational-materials/js/materials.js";

const STAGES = ["Geometry", "Material", "Elements", "Mesh", "Boundary conditions", "Loads", "Analysis", "Results", "Verification"];

export function mountScene(host, spec) {
  const scene = scenes[spec.plan.scene] || scenes.reading;
  mountPanel(host, (state, set) => scene(state, set, spec));
}

const scenes = {
  ...laterScenes,
  sag: (state, set) => {
    const load = state.load ?? 10;
    const y = 64 + load * 4;
    return model({
      svg: svg(`<line x1="48" y1="64" x2="260" y2="${y}" stroke="#e7eef3" stroke-width="2"/><line x1="260" y1="${y}" x2="472" y2="64" stroke="#e7eef3" stroke-width="2"/><line x1="260" y1="${y}" x2="260" y2="${y + 36}" stroke="#fdba74" stroke-width="3"/>`, "A line sagging under a downward load"),
      controls: slider(set, "load", "Load", "kN", load, 0, 20, 1),
      rows: [["Load", `${num(load, 0)} kN`]],
      equation: "The sag is the behaviour. A tension needs a model.",
      explain: "The line sags when a load hangs on it. Seeing the sag does not give the force in the line.",
      assumptions: "Two straight pieces and one downward load. Wind and stretch are left out.",
      misconception: "A picture of the sag is not a measurement of the cable force.",
      predict: choice("A heavier load makes the sag", "up", "The drawing deepens the sag as the load grows. The force in the line is still not calculated."),
    }, state);
  },
  units: (state, set) => {
    const mass = state.mass ?? 50;
    const weight = weightN(mass);
    const metres = convertUnit(mass * 10, "mm", "m");
    return model({
      svg: svg(`<text x="40" y="40" fill="#c5d2dc">mass ${num(mass, 1)} kg</text><text x="40" y="120" fill="#e7eef3">weight ${num(weight, 1)} N</text><text x="40" y="170" fill="#fdba74">${num(mass * 10, 0)} mm = ${num(metres, 3)} m</text>`, "Mass, weight, and a millimetre conversion"),
      controls: slider(set, "mass", "Mass", "kg", mass, 1, 200, 1),
      rows: [["Weight", `${num(weight, 2)} N`], ["Length check", `${num(mass * 10, 0)} mm is ${num(metres, 3)} m`]],
      equation: "W = m g. Convert the units before you add.",
      explain: specText("Changing the mass changes the weight. The millimetre row is the same mass number times 10, converted to metres."),
      assumptions: "g is the course constant inside weightN. A kilogram is not added to a metre.",
      misconception: "A bigger number of millimetres is not a bigger physical length than the metre it converts to.",
      predict: choice("If the mass doubles, the weight", "up", "Weight is proportional to mass, so the weight doubles."),
    }, state);
  },
  vector: (state, set) => {
    const force = state.force ?? 10;
    const angle = state.angle ?? 30;
    const parts = components2d(force, angle);
    return model({
      svg: arrowFigure(force, angle, parts),
      controls: [
        ...slider(set, "force", "Magnitude", "kN", force, 1, 20, 0.5),
        ...slider(set, "angle", "Angle from +x", "degrees", angle, 0, 180, 5),
      ],
      rows: [["Fx", `${num(parts.x, 3)} kN`], ["Fy", `${num(parts.y, 3)} kN`]],
      equation: "Fx = F cos theta. Fy = F sin theta.",
      explain: "Theta is measured from the positive x axis. Positive y is up.",
      assumptions: "The arrow is a force on a particle. It is not a building load.",
      misconception: "Swapping sine and cosine swaps the axes. The angle convention has to be stated first.",
      predict: choice("If the angle moves from 0 toward 90 degrees, Fy", "up", "Sine grows from 0 to 1 on that turn, so Fy grows for a positive force."),
    }, state);
  },
  joint: (state, set, spec) => jointModel(state, set, spec || { stand: "" }, state.load ?? 10),
  "joint-code": (state, set) => {
    const joint = workedJoint();
    return model({
      svg: svg(`<text x="36" y="80" fill="#e7eef3">Tension A ${num(joint.tensionA, 3)} kN</text><text x="36" y="120" fill="#e7eef3">Tension B ${num(joint.tensionB, 3)} kN</text><text x="36" y="170" fill="#c5d2dc">residual ${num(joint.residualMagnitude, 6)} kN</text>`, "Worked cable joint"),
      controls: [],
      rows: [["Tension A", `${num(joint.tensionA, 3)} kN`], ["Tension B", `${num(joint.tensionB, 3)} kN`]],
      equation: "The worked joint is fixed so a program can be compared with it.",
      explain: "The page does not run Python. A script on your computer should print these tensions.",
      assumptions: "Angles are the worked joint in foundations.js. A zero residual is equilibrium of the particle, not a safety proof.",
      misconception: "A program that runs is not yet checked. The figure is the check.",
      predict: choice("The residual of the worked joint is", "same", "twoCableJoint drives the residual to roundoff when the angles are not parallel."),
    }, state);
  },
  "code-force": (state, set) => {
    const force = state.force ?? 10;
    const parts = components2d(force, 30);
    return model({
      svg: svg(`<rect x="30" y="40" width="140" height="48" fill="none" stroke="#93c5fd"/><text x="40" y="70" fill="#e7eef3">F = ${num(force, 1)} kN</text><rect x="200" y="40" width="140" height="48" fill="none" stroke="#fdba74"/><text x="210" y="70" fill="#fdba74">Fx ${num(parts.x, 2)}</text><rect x="360" y="40" width="140" height="48" fill="none" stroke="#67e8f9"/><text x="370" y="70" fill="#67e8f9">Fy ${num(parts.y, 2)}</text>`, "A named force and its components"),
      controls: slider(set, "force", "F", "kN", force, 1, 20, 1),
      rows: [["Fx", `${num(parts.x, 3)} kN`], ["Fy", `${num(parts.y, 3)} kN`]],
      equation: "The boxes use components2d at 30 degrees.",
      explain: "The page does not run Python. The number in the box is the force the program is about.",
      assumptions: "One angle is fixed so the picture shows the data, not a Python process.",
      misconception: "Printing a number is not the same as knowing its unit.",
      predict: choice("If F increases, Fx", "up", "At a fixed angle that is not 90 degrees, Fx scales with F."),
    }, state);
  },
  derivative: (state, set) => {
    const time = state.time ?? 1;
    const exact = motionVelocity(time);
    const diff = centralDifference(motion, time, 0.05);
    return model({
      svg: curve(motion, 0, 4, time),
      controls: slider(set, "time", "Time", "s", time, 0.2, 3, 0.1),
      rows: [["s(t)", num(motion(time), 3)], ["Exact slope", num(exact, 3)], ["Central difference", num(diff, 3)]],
      equation: "The slope is motionVelocity. The difference is centralDifference.",
      explain: "The secant over a small step is close to the derivative. It is not a new definition.",
      assumptions: "The curve is the course motion polynomial. Time is a number of seconds in that example.",
      misconception: "A smooth picture is not a proof of the derivative.",
      predict: choice("A smaller step in the central difference usually", "same", "The difference approaches the exact slope. The exact slope itself does not depend on the step."),
    }, state);
  },
  area: (state, set) => {
    const pieces = state.pieces ?? 4;
    const sum = riemann(motion, 0, 2, pieces, "mid");
    return model({
      svg: curve(motion, 0, 2, 1),
      controls: slider(set, "pieces", "Pieces", "", pieces, 1, 16, 1),
      rows: [["Riemann sum", num(sum, 4)], ["Pieces", String(pieces)]],
      equation: "The sum is riemann of motion from 0 to 2, midpoint rule.",
      explain: "More pieces change the sum. They do not change the function.",
      assumptions: "This is a teaching integral of the course polynomial.",
      misconception: "A finer picture is not automatically the exact integral.",
      predict: choice("Adding pieces changes the function being integrated", "same", "The motion function stays. Only the sum can change."),
    }, state);
  },
  oscillator: (state, set) => {
    const scale = state.scale ?? 1;
    const hertz = naturalFrequency(undefined, MASS_03 * scale);
    return model({
      svg: svg(`<circle cx="260" cy="100" r="${20 + scale * 8}" fill="none" stroke="#67e8f9"/><line x1="260" y1="40" x2="260" y2="${80 - scale}" stroke="#e7eef3"/>`, "A mass whose size stands for the mass scale"),
      controls: slider(set, "scale", "Mass scale", "times the course mass", scale, 0.5, 4, 0.1),
      rows: [["Frequency", `${num(hertz, 4)} Hz`]],
      equation: "naturalFrequency from maths.js.",
      explain: "A heavier mass at the same stiffness oscillates more slowly.",
      assumptions: "The stiffness stays at the course default. This is not a building.",
      misconception: "Stiffness and mass do not do the same job. Raising mass lowers the frequency.",
      predict: choice("If the mass increases, the frequency", "down", "Frequency follows the square root of k/m, so a larger mass lowers it."),
    }, state);
  },
  matrix: (state, set) => {
    const k = state.k ?? STIFFNESS_N_PER_M;
    const local = springLocal(k);
    return model({
      svg: svg(`<text x="40" y="80" fill="#e7eef3">${num(local[0][0], 0)}  ${num(local[0][1], 0)}</text><text x="40" y="120" fill="#e7eef3">${num(local[1][0], 0)}  ${num(local[1][1], 0)}</text>`, "Local spring stiffness matrix"),
      controls: slider(set, "k", "Stiffness", "N/m", k, 20, 200, 10),
      rows: [["k11", num(local[0][0], 0)], ["k12", num(local[0][1], 0)]],
      equation: "springLocal puts k on the diagonal and minus k off it.",
      explain: "The matrix is the spring, not a picture of a building.",
      assumptions: "The stiffness has to be positive. A zero or negative stiffness is rejected.",
      misconception: "A matrix with a large corner entry is not automatically well conditioned.",
      predict: choice("If k doubles, the off-diagonal entry", "down", "The off-diagonal entry is minus k, so it becomes more negative. Its magnitude doubles."),
    }, state);
  },
  elimination: chainScene,
  chain: chainScene,
  "beam-support": (state, set) => beamScene(state, set, "reactions"),
  "beam-diagram": (state, set) => beamScene(state, set, "moment"),
  deflection: (state, set) => beamScene(state, set, "deflection"),
  "design-check": (state, set) => beamScene(state, set, "reactions"),
  truss: () => {
    const joint = truss();
    return model({
      svg: svg(`<line x1="80" y1="160" x2="260" y2="70" stroke="#e7eef3"/><line x1="260" y1="70" x2="440" y2="160" stroke="#e7eef3"/><line x1="80" y1="160" x2="440" y2="160" stroke="#93c5fd"/><text x="70" y="40" fill="#fdba74">apex load</text>`, "Course truss"),
      controls: [],
      rows: [["Rafter", `${num(joint.rafterN / 1000, 3)} kN`], ["Chord", `${num(joint.chordN / 1000, 3)} kN`], ["Left reaction", `${num(joint.ayN / 1000, 3)} kN`]],
      equation: "The forces are truss() in statics.js.",
      explain: "The sign is the sign that function returns. This is not a measured truss.",
      assumptions: "Span, height, and apex load are the course constants.",
      misconception: "A drawing of a triangle is not joint equilibrium until the forces sum.",
      predict: choice("The two vertical reactions", "same", "truss() sets both vertical reactions to half the apex load."),
    }, { revealed: false });
  },
  axial: (state, set) => {
    const scale = state.scale ?? 1;
    const bar = axialBar(40000 * scale);
    return model({
      svg: svg(`<line x1="60" y1="110" x2="460" y2="110" stroke="#e7eef3" stroke-width="8"/><text x="200" y="80" fill="#fdba74">N</text>`, "Axial bar"),
      controls: slider(set, "scale", "Force scale", "times 40 kN", scale, 0.5, 2, 0.1),
      rows: [["Stress", mpa(bar.stressPa)], ["Extension", mm(bar.extensionM)]],
      equation: "axialBar. Stress is N/A. This is not a yield stress.",
      explain: "The course bar is 2 m long with area 500 mm squared and E = 200 GPa.",
      assumptions: "Self-weight is not in this function. The material is linear elastic in the formula.",
      misconception: "80 MPa at the default force is not an allowable stress.",
      predict: choice("If the force increases, the stress", "up", "axialBar divides force by a fixed area, so stress rises."),
    }, state);
  },
  torsion: (state, set) => {
    const scale = state.scale ?? 1;
    const stress = torsionShearPa(200 * scale);
    return model({
      svg: svg(`<ellipse cx="260" cy="110" rx="70" ry="28" fill="none" stroke="#e7eef3"/><text x="180" y="40" fill="#fdba74">torque</text>`, "Round shaft"),
      controls: slider(set, "scale", "Torque scale", "times 200 N m", scale, 0.5, 2, 0.1),
      rows: [["Surface shear", mpa(stress)]],
      equation: "torsionShearPa at the course diameter.",
      explain: "Shear stress is largest at the outside of a round shaft in this formula.",
      assumptions: "The shaft stays round and elastic in the formula.",
      misconception: "Torque is not an axial force. The stress it produces here is shear.",
      predict: choice("If the torque increases, the shear stress", "up", "Shear stress is proportional to torque."),
    }, state);
  },
  bending: (state, set) => {
    const fraction = state.fraction ?? 1;
    const y = (DEPTH_M / 2) * fraction;
    const stress = bendingStressPa(16000, y);
    return model({
      svg: svg(`<rect x="200" y="40" width="80" height="140" fill="none" stroke="#e7eef3"/><line x1="160" y1="${110 - fraction * 60}" x2="320" y2="${110 - fraction * 60}" stroke="#fdba74"/>`, "Rectangle and a fibre"),
      controls: slider(set, "fraction", "y / (depth/2)", "", fraction, 0, 1, 0.1),
      rows: [["Bending stress", mpa(stress)]],
      equation: "bendingStressPa with the course rectangle and a 16 kN m moment.",
      explain: "Stress is zero at the centre and largest at the extreme fibre in this formula.",
      assumptions: "Plane sections and linear elastic bending. Not a code check.",
      misconception: "The average axial stress is a different formula. Bending stress changes with y.",
      predict: choice("Moving from the centre to the edge makes the bending stress", "up", "Bending stress is proportional to the distance from the centre."),
    }, state);
  },
  energy: (state, set) => {
    const scale = state.scale ?? 1;
    const energy = barStrainEnergyJ(40000 * scale);
    return model({
      svg: svg(`<line x1="60" y1="110" x2="460" y2="110" stroke="#e7eef3" stroke-width="8"/>`, "Bar storing strain energy"),
      controls: slider(set, "scale", "Force scale", "times 40 kN", scale, 0.5, 2, 0.1),
      rows: [["Strain energy", `${num(energy, 3)} J`]],
      equation: "barStrainEnergyJ.",
      explain: "Energy grows faster than the force because the force is squared.",
      assumptions: "Linear elastic bar. No heat, no plasticity.",
      misconception: "Doubling the force does more than double the stored energy.",
      predict: choice("If the force doubles, the energy", "up", "The function has N squared, so the energy rises, and by more than double."),
    }, state);
  },
  combined: (state, set) => {
    const fraction = state.fraction ?? 1;
    const y = (DEPTH_M / 2) * fraction;
    const stress = combinedStressPa(y);
    return model({
      svg: svg(`<rect x="200" y="40" width="80" height="140" fill="none" stroke="#e7eef3"/>`, "Section for combined stress"),
      controls: slider(set, "fraction", "y / (depth/2)", "", fraction, -1, 1, 0.1),
      rows: [["Combined stress", mpa(stress)]],
      equation: "combinedStressPa.",
      explain: "Axial stress stays while the bending part changes sign with y.",
      assumptions: "The axial force and the moment are the course defaults.",
      misconception: "The two stresses are not interchangeable. One depends on y.",
      predict: choice("At y = 0 the bending part", "same", "The bending term is zero at the centre. The axial part remains."),
    }, state);
  },
  rotate: (state, set) => {
    const angle = state.angle ?? 90;
    const image = rotateXy([1, 0, 0], angle);
    return model({
      svg: svg(`<circle cx="${260 + image[0] * 40}" cy="${110 - image[1] * 40}" r="5" fill="#67e8f9"/><circle cx="300" cy="110" r="3" fill="#e7eef3"/>`, "A point and its rotated image"),
      controls: slider(set, "angle", "Rotation", "degrees", angle, 0, 180, 15),
      rows: [["x", num(image[0], 3)], ["y", num(image[1], 3)]],
      equation: "rotateXy. Up is +y.",
      explain: "The pale point is (1, 0). The cyan point is the image.",
      assumptions: "Rotation is in the xy plane. It is not a structural deformation.",
      misconception: "Rotating the point is not the same as changing its length.",
      predict: choice("A 90 degree turn of (1, 0) moves it", "up", "rotateXy sends (1, 0) to a point whose y component is 1."),
    }, state);
  },
  curve: (state, set) => {
    const x = state.x ?? 2;
    const height = parabolaHeight(x, 4, 1.2);
    return model({
      svg: svg(`<path d="M40 170 Q260 30 480 170" fill="none" stroke="#67e8f9"/><circle cx="${40 + (x / 4) * 440}" cy="${170 - height * 100}" r="4" fill="#fdba74"/>`, "Parabola height"),
      controls: slider(set, "x", "x", "m", x, 0, 4, 0.2),
      rows: [["Height", `${num(height, 3)} m`]],
      equation: "parabolaHeight. Not the shell surface and not ShellForm.",
      explain: "The height is largest at midspan for this symmetric parabola.",
      assumptions: "Span 4 m and rise 1.2 m in this control. Up is positive.",
      misconception: "A higher drawing scale is not a higher rise.",
      predict: choice("Moving from an end toward midspan makes the height", "up", "The parabola is zero at the ends and highest at the crown."),
    }, state);
  },
  "mesh-note": (state, set) => {
    const parts = state.parts ?? 4;
    const height = parabolaHeight(2, 4, 1.2);
    return model({
      svg: svg(`<path d="M40 170 Q260 30 480 170" fill="none" stroke="#67e8f9"/>${Array.from({ length: parts + 1 }, (_, i) => `<circle cx="${40 + (440 * i) / parts}" cy="170" r="3" fill="#e7eef3"/>`).join("")}`, "Nodes along a span"),
      controls: slider(set, "parts", "Segments", "", parts, 1, 12, 1),
      rows: [["Nodes", String(parts + 1)], ["Midspan height", `${num(height, 3)} m`]],
      equation: "The height stays parabolaHeight. No element stiffness is built.",
      explain: "Refinement adds nodes. It does not change this height equation.",
      assumptions: "A row of points is not a mesh quality report and not an analysis.",
      misconception: "More nodes do not automatically make a better structural answer.",
      predict: choice("Adding segments changes the midspan height", "same", "The height function does not read the segment count."),
    }, state);
  },
  "fem-bar": (state, set) => {
    const elements = state.elements ?? 1;
    const solved = assembleBar(elements, 0, BAR_N_N);
    const shape = barShape(1, 2);
    const tip = solved.displacement[elements];
    return model({
      svg: svg(`<line x1="60" y1="110" x2="460" y2="110" stroke="#e7eef3"/>${Array.from({ length: elements + 1 }, (_, i) => `<circle cx="${60 + (400 * i) / elements}" cy="110" r="4" fill="#67e8f9"/>`).join("")}`, "Bar elements"),
      controls: slider(set, "elements", "Elements", "", elements, 1, 4, 1),
      rows: [["N1 at mid-length of a 2 m bar", num(shape[0], 3)], ["Tip displacement", mm(tip)]],
      equation: "barShape and assembleBar. Not CalculiX and not OpenSees.",
      explain: "The shape functions are 1/2 at the middle of one 2 m bar. The tip comes from the assembled system with the left end fixed.",
      assumptions: "No distributed load in this view. Linear elastic bar. Educational solver.",
      misconception: "Refinement of a bar that is already exact in this linear element does not invent a new tip displacement.",
      predict: choice("Going from 1 element to 4, for this end load and no distributed load, changes the tip", "same", "The linear bar element integrates this end-loaded bar exactly, so the tip stays put."),
    }, state);
  },
  pipeline: (state, set) => {
    const stage = state.stage ?? 0;
    const [left, right] = beamReactions();
    return model({
      svg: svg(`<text x="30" y="110" fill="#e7eef3">${STAGES[stage]}</text>`, "Simulation stage"),
      controls: slider(set, "stage", "Stage", "", stage, 0, STAGES.length - 1, 1),
      rows: [["Hand-check left", `${num(left / 1000, 3)} kN`], ["Hand-check right", `${num(right / 1000, 3)} kN`]],
      equation: "The hand check is beamReactions. This page does not run CalculiX or OpenSeesPy.",
      explain: `The stage in view is ${STAGES[stage]}. A picture of a result is not yet that stage's check.`,
      assumptions: "The hand-check beam is the Course 05 point load, 12 kN at 2 m on a 6 m span.",
      misconception: "Reaching the results stage does not mean the model was verified.",
      predict: choice("The two hand-check reactions", "same", "They add to the load. Verification still has to compare them with the run."),
    }, state);
  },
  "oscillator-09": (state, set) => {
    const scale = state.scale ?? 1;
    const zeta = state.zeta ?? 0.05;
    const omega = circularFrequency(undefined, MASS_09 * scale);
    const sample = freeResponse(0.2, zeta, 0.01, 0, undefined, MASS_09 * scale);
    return model({
      svg: svg(`<circle cx="180" cy="110" r="${16 + scale * 6}" fill="none" stroke="#67e8f9"/><path d="M240 110 C280 70 320 150 400 110" fill="none" stroke="#93c5fd"/>`, "Oscillator and a trace"),
      controls: [
        ...slider(set, "scale", "Mass scale", "", scale, 0.5, 3, 0.1),
        ...slider(set, "zeta", "Damping ratio", "", zeta, 0, 0.3, 0.01),
      ],
      rows: [["Circular frequency", `${num(omega, 3)} rad/s`], ["u(0.2 s)", `${num(sample, 5)} m`]],
      equation: "circularFrequency and freeResponse. Not a ground-motion record.",
      explain: "Mass changes the frequency. Damping changes the decay, not the undamped frequency formula.",
      assumptions: "The stiffness stays at the course default. The trace is one teaching initial displacement.",
      misconception: "Damping is not mass. A higher damping ratio is not a higher natural frequency.",
      predict: choice("If the mass increases, the circular frequency", "down", "circularFrequency uses sqrt(k/m)."),
    }, state);
  },
  "shell-beam": (state, set) => {
    const thickness = state.thickness ?? 0.02;
    const tip = beamTip(-10, 2, 0.2, thickness, 2e11);
    return model({
      svg: svg(`<line x1="80" y1="80" x2="80" y2="160" stroke="#e7eef3"/><line x1="80" y1="80" x2="420" y2="${80 + Math.min(80, Math.abs(tip) * 400)}" stroke="#67e8f9"/>`, "Cantilever tip"),
      controls: slider(set, "thickness", "Thickness", "m", thickness, 0.01, 0.05, 0.005),
      rows: [["Tip displacement", mm(tip)]],
      equation: "beamTip. Not ShellForm and not a measured shell capacity.",
      explain: "Thickness enters as thickness cubed in the second moment, so the tip is sensitive to it.",
      assumptions: "Load 10 N upward in the function's sign, length 2 m, width 0.2 m, E = 200 GPa. Educational beam.",
      misconception: "A smaller tip displacement is not a proof of shell stability.",
      predict: choice("If the thickness increases, the tip displacement magnitude", "down", "The second moment grows with thickness cubed, so the tip magnitude falls."),
    }, state);
  },
  plastic: (state, set) => {
    const strain = state.strain ?? 0.002;
    const updated = plasticUpdate(strain, 0, 0, 200e9, 250e6, 0);
    const trial = 200e9 * strain;
    return model({
      svg: svg(`<line x1="60" y1="170" x2="460" y2="40" stroke="#93c5fd"/><circle cx="${60 + strain * 80000}" cy="${170 - Math.min(120, Math.abs(updated.stress) / 4e6)}" r="4" fill="#fdba74"/>`, "Elastic line and a returned stress"),
      controls: slider(set, "strain", "Strain", "", strain, 0, 0.004, 0.0002),
      rows: [["Trial", mpa(trial)], ["Returned", mpa(updated.stress)]],
      equation: "plasticUpdate with E = 200 GPa, yield 250 MPa, and no hardening. Not a validated alloy.",
      explain: "Inside the limit the returned stress is the trial stress. Outside, the function cuts it back.",
      assumptions: "One dimensional perfect plasticity. No NiTi internal variable in this scene.",
      misconception: "A trial stress past yield is not the stress the step keeps.",
      predict: choice("Past yield, the returned stress", "same", "With zero hardening the returned stress stays at the yield stress."),
    }, state);
  },
  "return-map": (state, set) => {
    const strain = state.strain ?? 0.01;
    const step = nitiUpdate(strain, 0);
    return model({
      svg: svg(`<text x="40" y="90" fill="#e7eef3">strain ${num(strain, 4)}</text><text x="40" y="130" fill="#67e8f9">z ${num(step.z, 4)}</text>`, "Return-map step"),
      controls: slider(set, "strain", "Strain", "", strain, 0, 0.06, 0.002),
      rows: [["Stress", `${num(step.stress, 2)} MPa`], ["z", num(step.z, 4)]],
      equation: "nitiUpdate with nitiParams, starting from z = 0. The course parameters are already in MPa.",
      explain: "This is the classroom return map. It is not a calibrated alloy, not a laboratory test, and not the structural fuse. The diagrid frame does not call it.",
      assumptions: "One strain step from a zero internal variable. The parameters are the course defaults, not an identified fit.",
      misconception: "Matching this classroom curve is not a validated material calibration.",
      predict: choice("A larger tensile strain from zero", "up", "The map can increase z when the trial stress crosses the forward threshold. Read z after you choose."),
    }, state);
  },
  "repro-beam": (state, set) => {
    const load = state.load ?? 12000;
    const beam = beamState(load);
    return model({
      svg: svg(`<line x1="60" y1="100" x2="460" y2="100" stroke="#e7eef3" stroke-width="3"/><text x="180" y="50" fill="#fdba74">${num(load / 1000, 2)} kN/m</text>`, "Course 14 teaching beam"),
      controls: slider(set, "load", "Uniform load", "N/m", load, 1000, 30000, 500),
      rows: [
        ["Left reaction", formatNewton(beam.left)],
        ["Moment", formatMoment(beam.moment)],
        ["Stress", mpa(beam.stress)],
        ["Deflection", formatDeflection(beam.deflection)],
      ],
      equation: "Course 14 closed form. At 12000 N/m the deflection is 8/525 m.",
      explain: "The manuscript may quote this beam. Quoting it is not a submission and not a measured structure.",
      assumptions: "Span 8 m, E = 210 GPa, I = 0.0002 m^4, depth 0.3 m. Self-weight omitted.",
      misconception: "A closed form in a browser is not a finite-element proof and not a certificate.",
      predict: choice("If the uniform load increases, the midspan moment", "up", "Moment is proportional to the load in this formula."),
    }, state);
  },
  boundary: (state, set) => {
    const inside = state.inside ?? 1;
    const count = 2 + Number(inside);
    return model({
      svg: svg(`<rect x="80" y="50" width="280" height="120" fill="none" stroke="#e7eef3"/><text x="100" y="100" fill="#e7eef3">functional unit</text><text x="100" y="130" fill="#e7eef3">named flow</text>${inside ? `<text x="380" y="100" fill="#fdba74">extra flow inside</text>` : `<text x="380" y="100" fill="#c5d2dc">extra flow outside</text>`}`, "System boundary"),
      controls: slider(set, "inside", "Extra flow inside", "1 yes, 0 no", inside, 0, 1, 1),
      rows: [["Included labels", String(count)]],
      equation: "No emission factor is calculated in this figure.",
      explain: "The page does not run OpenLCA. Moving a flow across the boundary changes the count of labels, not a carbon total.",
      assumptions: "The course factors stay in the course. This control does not apply them.",
      misconception: "A larger box is not a life-cycle total.",
      predict: choice("Leaving the extra flow outside", "down", "The label count falls by one. No carbon number is produced."),
    }, state);
  },
  reading: (state, set) => {
    const door = state.door ?? 0;
    const lines = [
      "The classroom model is the course page. It is not the research campaign.",
      "The research record is the hub page. This lesson does not rerun it.",
      "What was not done stays named: no new test, no new solver run, no certificate.",
    ];
    return model({
      svg: svg(`<text x="40" y="110" fill="#e7eef3">${lines[door]}</text>`, "Three readings"),
      controls: slider(set, "door", "Door", "", door, 0, 2, 1),
      rows: [["Open door", lines[door]]],
      equation: "No equation is evaluated.",
      explain: lines[door],
      assumptions: "Course 16 reads. It does not recompute ShellBench, the diagrid, or the pavement model.",
      misconception: "Opening a door is not finishing a specialisation.",
      predict: choice("Changing the door", "same", "The door changes the sentence. It does not produce a new numerical result."),
    }, state);
  },
};

function chainScene(state, set) {
  const members = state.members ?? 2;
  const chain = classroomChain(members);
  const tip = chain.displacements[chain.displacements.length - 1];
  return model({
    svg: svg(chain.displacements.map((value, index) => `<circle cx="${60 + index * 80}" cy="${150 - value * 200}" r="5" fill="#67e8f9"/>`).join(""), "Spring chain displacements"),
    controls: slider(set, "members", "Springs", "", members, 1, 4, 1),
    rows: chain.displacements.map((value, index) => [`u${index}`, `${num(value, 3)} m`]),
    equation: "classroomChain. Two springs at 100 N/m and 10 N move 0.1 m and 0.2 m.",
    explain: `The tip displacement is ${num(tip, 3)} m. The left end stays fixed.`,
    assumptions: "Every spring uses the course stiffness. The load is the course tip load.",
    misconception: "Adding a spring is not the same as raising one stiffness. The chain gets longer.",
    predict: choice("The fixed end displacement", "same", "classroomChain puts a zero at the fixed end."),
  }, state);
}

function beamScene(state, set, mode) {
  const place = state.place ?? 2;
  const [left, right] = beamReactions(BEAM_P_N, BEAM_L_M, place);
  const moment = momentPointNm(place, BEAM_P_N, BEAM_L_M, place);
  const drop = deflectionDownM(place, BEAM_P_N, BEAM_L_M, place);
  const rows = [["Left reaction", `${num(left / 1000, 3)} kN`], ["Right reaction", `${num(right / 1000, 3)} kN`]];
  if (mode === "moment") rows.push(["Moment at the load", `${num(moment / 1000, 3)} kN m`]);
  if (mode === "deflection") rows.push(["Downward displacement under the load", mm(drop)]);
  return model({
    svg: svg(`<line x1="50" y1="90" x2="470" y2="90" stroke="#e7eef3" stroke-width="3"/><path d="M50 98 l-12 16 h24 z" fill="none" stroke="#e7eef3"/><path d="M470 98 l-12 16 h24 z" fill="none" stroke="#e7eef3"/><line x1="${50 + (place / BEAM_L_M) * 420}" y1="30" x2="${50 + (place / BEAM_L_M) * 420}" y2="84" stroke="#fdba74" stroke-width="2"/>`, "Simply supported beam with a point load"),
    controls: slider(set, "place", "Load position", "m", place, 0.5, 5.5, 0.1),
    rows,
    equation: "beamReactions on a 6 m span with a 12 kN load. Not the Course 14 uniform load.",
    explain: "Moving the load toward one support raises that reaction and lowers the other.",
    assumptions: "Pin and roller. No self-weight. Linear statics. Not a finite-element model.",
    misconception: "The two reactions are equal only when the load is at midspan.",
    predict: choice("Moving the load to the right raises the right reaction", "up", "beamReactions gives the right reaction as P times a over L."),
  }, state);
}

function jointModel(state, set, spec, load) {
  let joint;
  let error = "";
  try {
    joint = twoCableJoint({ loadKN: load, thetaADeg: 150, thetaBDeg: 45 });
  } catch (reason) {
    error = reason.message;
    joint = { tensionA: NaN, tensionB: NaN, residualMagnitude: NaN };
  }
  return model({
    svg: svg(`<line x1="260" y1="120" x2="120" y2="40" stroke="#fdba74"/><line x1="260" y1="120" x2="400" y2="50" stroke="#67e8f9"/><line x1="260" y1="120" x2="260" y2="190" stroke="#e7eef3"/>`, "Two-cable joint"),
    controls: slider(set, "load", "Downward load", "kN", load, 2, 20, 1),
    rows: [["Tension A", error || `${num(joint.tensionA, 3)} kN`], ["Tension B", error || `${num(joint.tensionB, 3)} kN`], ["Residual", error || `${num(joint.residualMagnitude, 6)} kN`]],
    equation: "twoCableJoint at 150 degrees and 45 degrees.",
    explain: spec.stand || "Equilibrium is the sum of the forces, not the absence of force.",
    assumptions: "Particle joint. Angles from the positive x axis. A zero residual is not a safety proof.",
    misconception: "Parallel cables cannot balance a general load. The function refuses that case.",
    predict: choice("If the downward load increases, both tensions", "up", "At these fixed angles the tensions scale with the load."),
  }, state);
}

function model(fields, state) {
  return {
    ...fields,
    predict: fields.predict,
    check: fields.check || {
      prompt: "Which statement matches the figure?",
      options: [
        { id: "model", label: "The numbers come from the relation in the equation line.", because: "Yes. The figure and the readout use that relation." },
        { id: "solver", label: "The page has run an external solver.", because: "No. The page does not run that solver. The sentence in the equation line says which function ran." },
      ],
    },
  };
}

function choice(question, id, because) {
  const options = [
    { id: "up", label: "Increases", because: id === "up" ? because : "Look again at the equation. That is not the direction." },
    { id: "down", label: "Decreases", because: id === "down" ? because : "Look again at the equation. That is not the direction." },
    { id: "same", label: "Stays the same", because: id === "same" ? because : "Look again at the equation. That quantity does change, or it does not stay fixed." },
  ];
  return { question, options };
}

function slider(set, key, label, unit, value, min, max, step) {
  const apply = (raw) => {
    const next = Number(raw);
    if (!Number.isFinite(next) || next < min || next > max) {
      set({ invalid: `${label} stays between ${min} and ${max} ${unit}.`.trim() });
      return;
    }
    set({ [key]: next, invalid: "" });
  };
  return [el("label", {}, `${label}${unit ? ` (${unit})` : ""}`,
    el("input", {
      type: "range",
      min: String(min),
      max: String(max),
      step: String(step),
      value: String(value),
      "data-key": key,
      "data-initial": String(value),
      oninput: (event) => apply(event.target.value),
    }),
    el("input", {
      type: "number",
      min: String(min),
      max: String(max),
      step: String(step),
      value: String(value),
      "data-key": key,
      "data-initial": String(value),
      onchange: (event) => apply(event.target.value),
    }),
    el("output", {}, num(value, 4)),
  )];
}

function arrowFigure(force, angle, parts) {
  const radians = (angle * Math.PI) / 180;
  const x2 = 180 + Math.cos(radians) * 80;
  const y2 = 120 - Math.sin(radians) * 80;
  return svg(`<line x1="180" y1="120" x2="${x2}" y2="${y2}" stroke="#fdba74" stroke-width="2"/><line x1="180" y1="120" x2="${180 + parts.x * 8}" y2="120" stroke="#93c5fd"/><line x1="180" y1="120" x2="180" y2="${120 - parts.y * 8}" stroke="#67e8f9"/>`, `Force ${force} kN at ${angle} degrees`);
}

function curve(fn, a, b, mark) {
  const points = [];
  for (let i = 0; i <= 24; i += 1) {
    const t = a + ((b - a) * i) / 24;
    points.push(`${40 + (440 * i) / 24},${170 - fn(t) * 8}`);
  }
  const mx = 40 + (440 * (mark - a)) / (b - a);
  return svg(`<path d="M${points.join(" L")}" fill="none" stroke="#93c5fd"/><line x1="${mx}" y1="30" x2="${mx}" y2="180" stroke="#fdba74"/>`, "Course motion curve");
}

function specText() {
  return "The figure uses the same relation as the equation line.";
}
