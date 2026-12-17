/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Course 01 panels. Numbers come from foundations.js.
   This file is a JavaScript teaching twin. It does not run Python. */

import {
  G_M_S2,
  components2d,
  convertUnit,
  direction2d,
  formatForce,
  jointFromWords,
  magnitude,
  vec,
  weightN,
  workedJoint,
} from "./foundations.js";
import {
  arrow,
  axes,
  button,
  choice,
  el,
  ensureStyle,
  figure,
  keysNote,
  paintPlace,
  say,
  slider,
  statusLine,
  svg,
} from "../../../src/learn/beginner/dom.js";

export const LAYER_ITEMS = Object.freeze([
  { id: "sag", text: "The washing line sags when a wet sheet hangs on it.", layer: "physical" },
  { id: "pieces", text: "Treat the posts as fixed and the line as two straight pieces.", layer: "model" },
  { id: "add", text: "Add the upward parts of the two cable forces and compare them with the downward load.", layer: "computation" },
  { id: "break", text: "Load a real rope until it breaks, and record that force.", layer: "evidence" },
  { id: "wind", text: "Leave the wind out, so the number is about a still day.", layer: "model" },
  { id: "file", text: "A file repeats the same arithmetic for a new load.", layer: "computation" },
]);

const LAYER_OPTIONS = [
  { value: "", label: "Choose a layer" },
  { value: "physical", label: "Physical system" },
  { value: "model", label: "Mathematical model" },
  { value: "computation", label: "Computational procedure" },
  { value: "evidence", label: "Evidence" },
];

const LAYER_HINTS = [
  "Something you can see without writing an equation belongs to the physical system.",
  "A decision about what to ignore is part of the mathematical model.",
  "Arithmetic, by hand or in a file, is the computational procedure.",
  "A measurement or a strength test is evidence. The model does not replace it.",
];

export function gradeLayers(choices) {
  return LAYER_ITEMS.map((item) => {
    const got = choices[item.id] || "";
    if (!got) {
      return { id: item.id, state: "empty", message: "Choose a layer. An empty box is not an answer yet." };
    }
    if (got === item.layer) {
      return { id: item.id, state: "pass", message: "That layer matches the sentence." };
    }
    return { id: item.id, state: "miss", message: layerMiss(item.layer, got) };
  });
}

function layerMiss(want, got) {
  const name = {
    physical: "the physical system",
    model: "the mathematical model",
    computation: "the computational procedure",
    evidence: "the evidence",
  };
  return `That sentence is ${name[want]}, not ${name[got]}. Seeing a sag, choosing a simplification, doing the arithmetic, and testing a rope are different acts.`;
}

export function unitBoard({ lengthM, forceKN, massKg }) {
  return {
    mm: convertUnit(lengthM, "m", "mm"),
    newtons: convertUnit(forceKN, "kN", "N"),
    weightN: weightN(massKg, G_M_S2),
    g: G_M_S2,
  };
}

export function gradeMillimetres(text) {
  const trimmed = String(text).trim();
  if (!trimmed) return { ok: false, message: "Enter a number of metres. An empty box is not zero metres." };
  const value = Number(trimmed);
  if (!Number.isFinite(value)) return { ok: false, message: "Enter a number of metres. 200 mm is a length, not a word." };
  const expected = convertUnit(200, "mm", "m");
  if (Math.abs(value - expected) <= 0.0001) {
    return { ok: true, message: "200 mm is 0.2 m. Dividing by 1000 changes the step size, not the length." };
  }
  if (Math.abs(value - 200) < 0.001 || Math.abs(value - 205) < 0.001) {
    return { ok: false, message: "That keeps the millimetre count, or adds it to metres. 200 mm is a fifth of a metre, so the metre number is smaller than 1." };
  }
  return { ok: false, message: "Not yet. A millimetre is a smaller step than a metre. Ask how many metre steps fit in 200 millimetre steps." };
}

export function vectorBoard(x, y) {
  const value = vec(x, y, 0);
  return { x, y, magnitude: magnitude(value), angle: direction2d(value) };
}

export function resolutionBoard(force, thetaDeg) {
  const parts = components2d(force, thetaDeg);
  return {
    force,
    thetaDeg,
    fx: parts.x,
    fy: parts.y,
    rebuilt: magnitude(parts),
  };
}

export function predictHorizontal(choice) {
  const at0 = components2d(10, 0).x;
  const at90 = components2d(10, 90).x;
  const falls = at90 < at0;
  const ok = choice === "down" ? falls : choice === "up" ? !falls : false;
  return { ok, at0, at90 };
}

export function jointBoard(spec) {
  try {
    const joint = jointFromWords(spec);
    return { ok: true, joint };
  } catch (error) {
    return { ok: false, message: error.message };
  }
}

export function mistakeNote(kind) {
  const notes = {
    sincos: "For an angle measured from the positive horizontal, cosine is the horizontal part and sine is the vertical part. Swapping them swaps Fx and Fy.",
    vertical: "This course measures the angle from the positive x-axis, anticlockwise. An angle measured from the vertical is a different number, so the components move.",
    sign: "Positive y is up. A downward load is negative on y. Reversing that sign makes the residual fail even when the tension numbers look plausible.",
    magnitude: "Equilibrium adds components, not the tension numbers. Two cables can both be in tension and still balance a downward load, because their vertical parts point up.",
  };
  return notes[kind] || "Choose one of the four common errors.";
}

export function lesson05Trace() {
  const weight = weightN(50, G_M_S2);
  const length = convertUnit(2400, "mm", "m");
  const parts = components2d(10, 30);
  return [
    { line: "mass_kg = 50", before: "mass_kg has no value", op: "store 50", after: "50 kg", next: "store g" },
    { line: "g_m_s2 = 9.81", before: "g_m_s2 has no value", op: "store the assumed g", after: "9.81 m/s^2", next: "multiply" },
    { line: "weight_N = mass_kg * g_m_s2", before: "50 and 9.81", op: "multiply mass by g", after: `${formatForce(weight, 1)} N`, next: "convert the length" },
    { line: "length_m = 2400 / 1000", before: "2400 mm", op: "divide by 1000", after: `${formatForce(length, 1)} m`, next: "resolve 10 kN at 30 degrees" },
    { line: "horizontal_kN = components of 10 kN at 30 degrees", before: "10 kN, 30 degrees from +x", op: "Fx = F cos theta", after: `${formatForce(parts.x)} kN`, next: "Fy" },
    { line: "vertical_kN = components of 10 kN at 30 degrees", before: "the same force", op: "Fy = F sin theta", after: `${formatForce(parts.y)} kN`, next: "end of the trace" },
  ];
}

export function lesson06Trace() {
  const joint = workedJoint();
  return [
    { line: "load_kN = 10", before: "unset", op: "store the downward load", after: "10 kN", next: "store the angles" },
    { line: "theta_a_deg = 150", before: "unset", op: "30 degrees above the negative horizontal is 150 from +x", after: "150 degrees", next: "cable B" },
    { line: "theta_b_deg = 45", before: "unset", op: "45 degrees above the positive horizontal", after: "45 degrees", next: "determinant" },
    { line: "det = cos_a * sin_b - cos_b * sin_a", before: "angles in radians inside cosine and sine", op: "the two-by-two determinant", after: formatForce(joint.det, 6), next: "tension A" },
    { line: "tension_a = (-load_kN * cos_b) / det", before: "load and det", op: "solve for cable A", after: `${formatForce(joint.tensionA)} kN`, next: "tension B" },
    { line: "tension_b = (load_kN * cos_a) / det", before: "load and det", op: "solve for cable B", after: `${formatForce(joint.tensionB)} kN`, next: "residual" },
    { line: "residual = force_a + force_b + load", before: "three force vectors", op: "add components", after: `${formatForce(joint.residual.x)} kN, ${formatForce(joint.residual.y)} kN`, next: "end" },
  ];
}

export function degreeBugReport() {
  const load = 10;
  const cosA = Math.cos(150);
  const sinA = Math.sin(150);
  const cosB = Math.cos(45);
  const sinB = Math.sin(45);
  const det = cosA * sinB - cosB * sinA;
  const right = workedJoint();
  return {
    wrongA: (-load * cosB) / det,
    wrongB: (load * cosA) / det,
    rightA: right.tensionA,
    rightB: right.tensionB,
    different: Math.abs((-load * cosB) / det - right.tensionA) > 0.05,
  };
}

export function loadDirection(fromKN, toKN) {
  const left = jointFromWords({ loadKN: fromKN, aboveNegativeXDeg: 30, abovePositiveXDeg: 45 });
  const right = jointFromWords({ loadKN: toKN, aboveNegativeXDeg: 30, abovePositiveXDeg: 45 });
  const up = right.tensionA > left.tensionA && right.tensionB > left.tensionB;
  return { up, left, right };
}

export const PROJECT_RUBRIC = Object.freeze([
  { id: "body", strand: "Physical interpretation", prompt: "Name the particle, the two cables, and the downward load." },
  { id: "fbd", strand: "Physical interpretation", prompt: "Sketch the free-body diagram and mark +x to the right and +y up." },
  { id: "units", strand: "Units", prompt: "Write the load unit and the angle unit before you calculate." },
  { id: "eq", strand: "Mathematical formulation", prompt: "Write the horizontal and vertical equilibrium equations with the unknowns still visible." },
  { id: "solve", strand: "Correct computation", prompt: "Calculate both tensions. The numeric check compares them. It does not replace your working." },
  { id: "code", strand: "Correct computation", prompt: "Put those same equations in the Python file." },
  { id: "verify", strand: "Verification", prompt: "Compute the residual. Near zero means those equations were solved." },
  { id: "judge", strand: "Engineering judgement", prompt: "Name one limit. A residual does not show that a real cable is strong enough." },
  { id: "tell", strand: "Explanation", prompt: "Say which step you did alone and which step used a hint. A hint is not independent work." },
]);

const WIDGETS = {
  layers: mountLayers,
  units: mountUnits,
  vector: mountVector,
  resolve: mountResolve,
  joint: mountJoint,
  trace: mountTrace,
  codejoint: mountCodeJoint,
  bug: mountBug,
  rubric: mountRubric,
};

export function mountTeaching(doc = document) {
  ensureStyle(import.meta.url);
  paintPlace(doc);
  doc.querySelectorAll("[data-beginner]").forEach((host) => {
    if (host.dataset.ready === "1") return;
    const draw = WIDGETS[host.dataset.beginner];
    if (!draw) return;
    host.dataset.ready = "1";
    draw(host);
  });
}

function title(host, text, blurb) {
  host.replaceChildren(
    el("h3", { text }),
    el("p", { text: blurb }),
  );
  return host;
}

function mountLayers(host) {
  title(host, "Sort the washing line", "Each sentence is the physical system, the mathematical model, the computational procedure, or the evidence. Engineering calculates a model. It does not, by itself, make a rope safe.");
  const cards = el("div", { class: "cards" });
  const picks = {};
  for (const item of LAYER_ITEMS) {
    const card = el("div", { class: "card" });
    const picked = choice(item.text, item.id, LAYER_OPTIONS);
    picks[item.id] = picked.select;
    const note = el("p", { class: "beginner-status", role: "status" });
    card.append(picked.wrap, note);
    cards.append(card);
  }
  const hint = el("p", { class: "beginner-status", role: "status" });
  const status = statusLine();
  let level = 0;
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Check the sorting", () => {
      const choices = {};
      for (const item of LAYER_ITEMS) choices[item.id] = picks[item.id].value;
      const graded = gradeLayers(choices);
      let pending = 0;
      graded.forEach((row, index) => {
        const card = cards.children[index];
        card.dataset.state = row.state === "pass" ? "pass" : "miss";
        say(card.querySelector(".beginner-status"), row.state === "pass" ? "pass" : "miss", row.message);
        if (row.state !== "pass") pending += 1;
      });
      say(status, pending === 0 ? "pass" : "miss", pending === 0
        ? "Each sentence is in its layer. A solved model is still not a strength test."
        : "Some sentences are in the wrong layer, or still blank. Read the note on each card and try again.");
    }),
    button("Hint", () => {
      say(hint, "pass", LAYER_HINTS[Math.min(level, LAYER_HINTS.length - 1)]);
      level += 1;
    }),
    button("Reset", () => {
      level = 0;
      hint.textContent = "";
      status.textContent = "";
      delete status.dataset.state;
      for (const item of LAYER_ITEMS) picks[item.id].value = "";
      cards.querySelectorAll(".card").forEach((card) => {
        delete card.dataset.state;
        const note = card.querySelector(".beginner-status");
        note.textContent = "";
        delete note.dataset.state;
      });
    }),
  );
  host.append(cards, actions, hint, status, keysNote());
}

function mountUnits(host) {
  title(host, "The same quantity, two writings", "1 m is 1000 mm. 1 kN is 1000 N. Weight in newtons is mass in kilograms times 9.81 m/s^2. Adding 5 m to 200 mm as if both were bare numbers is not a length.");
  const status = statusLine();
  const input = el("input", { type: "text", inputmode: "decimal", "aria-label": "200 mm written in metres" });
  const line = el("label", { class: "line" });
  line.append("200 mm written in metres", input);
  let hints = 0;
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Check the conversion", () => {
      const graded = gradeMillimetres(input.value);
      say(status, graded.ok ? "pass" : "miss", graded.message);
    }),
    button("Hint", () => {
      hints += 1;
      const text = hints === 1
        ? "The metre number should be smaller than 1."
        : hints === 2
          ? "Divide 200 by 1000."
          : "200 mm is 0.2 m. The mistaken sum 5 + 200 is not 5.2 m and not 205 of one unit.";
      say(status, "miss", text);
    }),
    button("Reset", () => {
      input.value = "";
      hints = 0;
      status.textContent = "";
      delete status.dataset.state;
      paint(1, 1, 50);
    }),
  );
  const read = el("div", { class: "eq" });
  const length = slider("length", "Length in metres", 0, 5, 0.1, 1, (value) => paint(value, force.input.value, mass.input.value));
  const force = slider("force", "Force in kilonewtons", 0, 20, 0.5, 1, (value) => paint(length.input.value, value, mass.input.value));
  const mass = slider("mass", "Mass in kilograms", 0, 100, 1, 50, (value) => paint(length.input.value, force.input.value, value));
  function paint(lengthM, forceKN, massKg) {
    const board = unitBoard({
      lengthM: Number(lengthM),
      forceKN: Number(forceKN),
      massKg: Number(massKg),
    });
    read.textContent = [
      `${formatForce(Number(lengthM), 1)} m = ${formatForce(board.mm, 1)} mm`,
      `${formatForce(Number(forceKN), 1)} kN = ${formatForce(board.newtons, 1)} N`,
      `${formatForce(Number(massKg), 1)} kg weighs ${formatForce(board.weightN, 1)} N when g is ${board.g} m/s^2`,
      "5 m + 200 mm is not 205. Convert first: 5 m + 0.2 m = 5.2 m.",
    ].join("\n");
  }
  paint(1, 1, 50);
  host.append(line, actions, status, length.wrap, force.wrap, mass.wrap, read, keysNote());
}

function mountVector(host) {
  title(host, "An arrow on the axes", "A vector has magnitude and direction. The origin is the corner where the axes meet. Positive x is right. Positive y is up. Negative is the opposite way. This panel does not use a matrix.");
  const board = figure();
  const read = el("div", { class: "eq" });
  const x = slider("x", "x component in kN", -8, 8, 0.5, 6, paint);
  const y = slider("y", "y component in kN", -8, 8, 0.5, 8, paint);
  function paint() {
    const state = vectorBoard(Number(x.input.value), Number(y.input.value));
    board.replaceChildren();
    const ox = 160;
    const oy = 120;
    axes(board, ox, oy);
    const scale = 12;
    arrow(board, ox, oy, ox + state.x * scale, oy - state.y * scale, "F");
    const angle = state.angle == null ? "no direction, because the magnitude is zero" : `${formatForce(state.angle, 1)} degrees from +x`;
    read.textContent = `F = (${formatForce(state.x, 1)}, ${formatForce(state.y, 1)}) kN\nMagnitude ${formatForce(state.magnitude, 3)} kN\n${angle}\nA scalar would be the magnitude alone, with no direction.`;
  }
  paint();
  const split = el("div", { class: "split" });
  const controls = el("div", { class: "stack" });
  controls.append(x.wrap, y.wrap, read, keysNote());
  split.append(controls, board);
  host.append(split);
}

function mountResolve(host) {
  title(host, "Resolve one force", "Theta is measured from the positive x-axis, anticlockwise, in degrees. Fx = F cos theta. Fy = F sin theta. Predict the horizontal part before the numbers appear.");
  const status = statusLine();
  const picked = choice("From 0 degrees to 90 degrees, the horizontal part of a 10 kN force", "predict", [
    { value: "", label: "Choose a prediction" },
    { value: "down", label: "Falls toward zero" },
    { value: "up", label: "Grows toward 10 kN" },
  ]);
  const board = figure();
  const read = el("div", { class: "eq" });
  const force = slider("force", "Magnitude F in kN", 0, 20, 0.5, 10, paint);
  const angle = slider("angle", "Angle theta in degrees", 0, 360, 1, 30, paint);
  let open = false;
  function paint() {
    const state = resolutionBoard(Number(force.input.value), Number(angle.input.value));
    board.replaceChildren();
    const ox = 160;
    const oy = 130;
    axes(board, ox, oy);
    if (!open) {
      read.textContent = "The triangle stays hidden until you predict.";
      return;
    }
    const peak = Math.max(1, Math.abs(state.fx), Math.abs(state.fy));
    const scale = 90 / peak;
    const x2 = ox + state.fx * scale;
    const y2 = oy - state.fy * scale;
    board.append(svg("line", { x1: ox, y1: oy, x2, y2: oy, class: "axis" }));
    board.append(svg("line", { x1: x2, y1: oy, x2, y2, class: "axis" }));
    arrow(board, ox, oy, x2, y2, "F");
    read.textContent = [
      `Fx = ${formatForce(state.force, 3)} cos ${formatForce(state.thetaDeg, 0)} = ${formatForce(state.fx, 3)} kN`,
      `Fy = ${formatForce(state.force, 3)} sin ${formatForce(state.thetaDeg, 0)} = ${formatForce(state.fy, 3)} kN`,
      `Rebuilt magnitude ${formatForce(state.rebuilt, 3)} kN`,
      "A negative component points along the negative axis. The formula was not given a special case.",
    ].join("\n");
  }
  const actions = el("div", { class: "actions" });
  actions.append(button("Check the prediction", () => {
    if (!picked.select.value) {
      say(status, "miss", "Choose a prediction before the components are shown.");
      return;
    }
    const graded = predictHorizontal(picked.select.value);
    open = true;
    say(status, graded.ok ? "pass" : "miss", graded.ok
      ? `Yes. At 0 degrees Fx is ${formatForce(graded.at0, 3)} kN. At 90 degrees Fx is ${formatForce(graded.at90, 3)} kN.`
      : `Not for this angle convention. At 0 degrees Fx is ${formatForce(graded.at0, 3)} kN. At 90 degrees Fx is ${formatForce(graded.at90, 3)} kN. Try the other statement.`);
    paint();
  }));
  paint();
  const controls = el("div", { class: "stack" });
  controls.append(picked.wrap, actions, status, force.wrap, angle.wrap, read, keysNote());
  const split = el("div", { class: "split" });
  split.append(controls, board);
  host.append(split);
}

function mountJoint(host) {
  title(host, "A different joint from the hidden example", "The check further up the page keeps its own numbers hidden. This panel starts at 6 kN, 20 degrees above the negative horizontal, and 50 degrees above the positive horizontal. Arrows, equations, tensions, and residual all come from one call.");
  const board = figure();
  const read = el("div", { class: "eq" });
  const status = statusLine();
  const load = slider("load", "Downward load in kN", 0, 20, 0.5, 6, paint);
  const left = slider("left", "Degrees above the negative horizontal", 5, 80, 1, 20, paint);
  const right = slider("right", "Degrees above the positive horizontal", 5, 80, 1, 50, paint);
  const fault = choice("A common error to name", "fault", [
    { value: "", label: "Choose an error" },
    { value: "sincos", label: "Sine and cosine were swapped" },
    { value: "vertical", label: "The angle was measured from the vertical" },
    { value: "sign", label: "Down was taken as positive y" },
    { value: "magnitude", label: "The tensions were added as plain numbers" },
  ]);
  function paint() {
    const spec = {
      loadKN: Number(load.input.value),
      aboveNegativeXDeg: Number(left.input.value),
      abovePositiveXDeg: Number(right.input.value),
    };
    const result = jointBoard(spec);
    board.replaceChildren();
    const ox = 160;
    const oy = 120;
    axes(board, ox, oy);
    if (!result.ok) {
      read.textContent = result.message;
      return;
    }
    const joint = result.joint;
    const peak = Math.max(1, Math.abs(joint.forceA.x), Math.abs(joint.forceA.y), Math.abs(joint.forceB.x), Math.abs(joint.forceB.y), Math.abs(joint.load.y));
    const scale = 80 / peak;
    const point = (part) => [ox + part.x * scale, oy - part.y * scale];
    const a = point(joint.forceA);
    const b = point(joint.forceB);
    const w = point(joint.load);
    arrow(board, ox, oy, a[0], a[1], "A");
    arrow(board, ox, oy, b[0], b[1], "B");
    arrow(board, ox, oy, w[0], w[1], "W");
    const verdictA = joint.tensionA < 0 ? "compression, which a cable cannot carry" : "tension";
    const verdictB = joint.tensionB < 0 ? "compression, which a cable cannot carry" : "tension";
    read.textContent = [
      `theta A = ${formatForce(joint.thetaADeg, 1)} degrees, theta B = ${formatForce(joint.thetaBDeg, 1)} degrees`,
      "sum Fx = TA cos thetaA + TB cos thetaB = 0",
      "sum Fy = TA sin thetaA + TB sin thetaB - load = 0",
      `TA = ${formatForce(joint.tensionA)} kN (${verdictA})`,
      `TB = ${formatForce(joint.tensionB)} kN (${verdictB})`,
      `Residual ${formatForce(joint.residual.x, 4)} kN, ${formatForce(joint.residual.y, 4)} kN`,
    ].join("\n");
  }
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Explain that error", () => {
      if (!fault.select.value) {
        say(status, "miss", "Choose an error first. The note will not also print a hidden answer.");
        return;
      }
      say(status, "pass", mistakeNote(fault.select.value));
    }),
    button("Reset", () => {
      load.input.value = 6;
      left.input.value = 20;
      right.input.value = 50;
      load.read.textContent = "6";
      left.read.textContent = "20";
      right.read.textContent = "50";
      fault.select.value = "";
      status.textContent = "";
      delete status.dataset.state;
      paint();
    }),
  );
  paint();
  const controls = el("div", { class: "stack" });
  controls.append(load.wrap, left.wrap, right.wrap, read, fault.wrap, actions, status, keysNote());
  const split = el("div", { class: "split" });
  split.append(controls, board);
  host.append(split);
}

function mountTrace(host) {
  mountSteps(host, "Trace a first program", "This is a JavaScript teaching twin of exercises/lesson05_weight_and_components.py. This page does not run Python. Download that file and run it with Python 3.12 on your own computer.", lesson05Trace());
}

function mountCodeJoint(host) {
  mountSteps(host, "From the equation to the printout", "This trace follows workedJoint in foundations.js, the same relations as exercises/lesson06_cable_joint.py. This page does not run Python. Variable names carry the unit so a metre is not stored under a force name.", lesson06Trace());
}

function mountSteps(host, heading, blurb, steps) {
  title(host, heading, blurb);
  const view = el("pre");
  const status = statusLine();
  let index = 0;
  function paint() {
    const step = steps[index];
    view.textContent = [
      `Line: ${step.line}`,
      `Before: ${step.before}`,
      `Operation: ${step.op}`,
      `Result: ${step.after}`,
      `Next: ${step.next}`,
    ].join("\n");
    say(status, "pass", `Step ${index + 1} of ${steps.length}.`);
  }
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Previous line", () => {
      index = Math.max(0, index - 1);
      paint();
    }),
    button("Next line", () => {
      index = Math.min(steps.length - 1, index + 1);
      paint();
    }),
    button("Reset", () => {
      index = 0;
      paint();
    }),
  );
  paint();
  host.append(view, actions, status, keysNote());
}

function mountBug(host) {
  title(host, "Find the deliberate mistake", "exercises/lesson07_degrees_bug.py passes degrees to cosine and sine. Those functions expect radians. The wrong printout is below. The repaired numbers stay hidden until you name the mistake. This page does not run Python, and a near match would still not validate a structure.");
  const bug = degreeBugReport();
  const shown = el("pre", {
    text: `Cable A, wrong: ${bug.wrongA} kN\nCable B, wrong: ${bug.wrongB} kN\nThe file used degrees inside cos and sin.`,
  });
  const picked = choice("What went wrong?", "bug", [
    { value: "", label: "Choose" },
    { value: "load", label: "The 10 kN load was the wrong kind of quantity" },
    { value: "degrees", label: "cosine and sine received degrees" },
    { value: "print", label: "The print statement changed the numbers" },
  ]);
  const status = statusLine();
  const predict = choice("If the downward load increases and the angles stay, the two tensions", "move", [
    { value: "", label: "Choose a direction" },
    { value: "up", label: "Both increase" },
    { value: "down", label: "Both decrease" },
    { value: "mix", label: "One increases and one decreases" },
  ]);
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Check the diagnosis", () => {
      if (picked.select.value === "degrees" && bug.different) {
        say(status, "pass", `Yes. Cosine of 150 degrees is not cosine of the number 150. The repaired tensions are ${formatForce(bug.rightA)} kN and ${formatForce(bug.rightB)} kN. The bug file does not print those.`);
        return;
      }
      if (!picked.select.value) {
        say(status, "miss", "Choose a diagnosis. The repaired tensions stay hidden.");
        return;
      }
      say(status, "miss", "Not that line. The load is a force, and print only shows a value. Look at the function that received 150 and 45.");
    }),
    button("Check the prediction", () => {
      const move = loadDirection(10, 12);
      if (!predict.select.value) {
        say(status, "miss", "Choose whether the tensions rise or fall before the comparison is shown.");
        return;
      }
      const ok = predict.select.value === "up" && move.up;
      say(status, ok ? "pass" : "miss", ok
        ? "Yes. For these angles the equations are linear in the load, so a larger downward load raises both tensions."
        : "Not for this model. Both tensions move with the load. A larger downward load raises both when the angles stay in this arrangement.");
    }),
    button("Reset", () => {
      picked.select.value = "";
      predict.select.value = "";
      status.textContent = "";
      delete status.dataset.state;
    }),
  );
  host.append(shown, picked.wrap, predict.wrap, actions, status, keysNote());
}

function mountRubric(host) {
  title(host, "Project rubric", "The new joint is 8 kN downward, 40 degrees above the negative horizontal and 60 degrees above the positive horizontal. That is 140 degrees and 60 degrees from +x. Writing in these boxes is not an oral defence, and it does not mark the lesson. An oral defence is a conversation with another person, using a separate rubric. Guided help counts only where you mark it.");
  const list = el("div", { class: "cards" });
  for (const item of PROJECT_RUBRIC) {
    const card = el("div", { class: "card" });
    const area = el("textarea", { "aria-label": item.prompt });
    const help = choice(item.strand, item.id, [
      { value: "alone", label: "I can redo this step alone" },
      { value: "guided", label: "I used a hint on this step" },
    ]);
    card.append(el("p", { text: item.prompt }), area, help.wrap);
    list.append(card);
  }
  const status = statusLine();
  host.append(
    list,
    button("Read the distinction", () => {
      say(status, "pass", "Alone means you can close the page and repeat the step. Guided means a hint or a classmate carried part of it. Neither box is a certificate, and neither proves a built joint is safe.");
    }),
    status,
    keysNote(),
  );
}
