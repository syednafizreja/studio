/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Course 02 panels. Numbers come from barbench.js.
   This file is a JavaScript teaching twin. It does not run Python. */

import {
  CLASSROOM_LIMIT_MPA,
  LOAD_CASES_KN,
  SPRING_F1_N,
  SPRING_F2_N,
  SPRING_K1_N_PER_M,
  SPRING_K2_N_PER_M,
  STEEL_TIE,
  barReport,
  formatNumber,
  stressesForLoadCases,
  twoSpringChain,
  workedTie,
} from "./barbench.js";
import {
  button,
  choice,
  el,
  ensureStyle,
  keysNote,
  paintPlace,
  say,
  slider,
  statusLine,
  svg,
} from "../../../src/learn/beginner/dom.js";

export const ENV_STEPS = Object.freeze([
  { id: "computer", title: "Computer", text: "The machine that stores files and runs programs." },
  { id: "os", title: "Operating system", text: "Windows, macOS, or Linux. It shows folders and starts programs." },
  { id: "folder", title: "Folder", text: "A named place in the file system. The course folder holds the .py files." },
  { id: "terminal", title: "Terminal", text: "A text window where you type python and see the printout." },
  { id: "interpreter", title: "Interpreter", text: "The python program that reads one instruction, or a whole script, and carries it out." },
  { id: "script", title: "Script", text: "A file ending in .py. It is the same instructions, saved so you can run them again." },
  { id: "venv", title: "Virtual environment", text: "A project box of packages. Installing here does not change every other project." },
  { id: "package", title: "Package", text: "A library such as numpy, installed into the active environment from requirements.txt." },
  { id: "cwd", title: "Working directory", text: "The folder the terminal is standing in. A relative path is read from there." },
]);

export const GIT_STEPS = Object.freeze(["edit", "stage", "commit", "push"]);

const SAMPLE_CSV = "name,force_kN\nT1,25\nT2,\nT3,12\n";

export function readBarCsv(text) {
  const lines = String(text).trim().split(/\n/).slice(1);
  const kept = [];
  const rejected = [];
  for (const line of lines) {
    if (!line.trim()) continue;
    const [name, raw] = line.split(",");
    if (raw == null || raw.trim() === "") {
      rejected.push({ name, reason: "missing force_kN. The row is left out. It is not filled with zero." });
      continue;
    }
    const force = Number(raw);
    if (!Number.isFinite(force)) {
      rejected.push({ name, reason: "force_kN is not a number. The row is rejected." });
      continue;
    }
    kept.push({ name, force_kN: force });
  }
  return { kept, rejected };
}

export function meanForce(rows) {
  if (!rows.length) return null;
  return rows.reduce((sum, row) => sum + row.force_kN, 0) / rows.length;
}

export function loadCaseLabels() {
  const tie = workedTie();
  const stresses = stressesForLoadCases(tie.area_m2, LOAD_CASES_KN);
  const limit = CLASSROOM_LIMIT_MPA.steel;
  return LOAD_CASES_KN.map((force, index) => ({
    force_kN: force,
    stress_mpa: stresses[index],
    label: stresses[index] > limit ? "above the classroom steel limit" : "within the classroom steel limit",
  }));
}

export function memberReview(member) {
  if (!member.name || !String(member.name).trim()) {
    return { ok: false, message: "A member needs a name. The row is not stored." };
  }
  if (!Number.isFinite(member.force_kN)) {
    return { ok: false, message: "The force is missing. The row is rejected. It is not stored as zero." };
  }
  if (!(member.length_m > 0) || !(member.width_mm > 0) || !(member.depth_mm > 0)) {
    return { ok: false, message: "Length and both cross-section sizes must be positive. A failed size is not turned into zero stress." };
  }
  try {
    return { ok: true, report: barReport(member) };
  } catch (error) {
    return { ok: false, message: error.message };
  }
}

export function stressOrReject(areaM2, forceN) {
  if (!(areaM2 > 0)) {
    return { ok: false, message: "Area must be positive. Stress is not reported as zero." };
  }
  if (!Number.isFinite(forceN)) {
    return { ok: false, message: "The force is not a number. No stress is invented." };
  }
  return { ok: true, stressPa: forceN / areaM2 };
}

export function arrayView(values) {
  return {
    values: values.slice(),
    shape: [values.length],
    first: values[0],
    head: values.slice(0, 3),
    doubled: values.map((value) => value * 2),
  };
}

export function tieCurve() {
  const tie = workedTie();
  const stresses = stressesForLoadCases(tie.area_m2, LOAD_CASES_KN);
  return LOAD_CASES_KN.map((force, index) => ({
    force_kN: force,
    stress_mpa: stresses[index],
  }));
}

export function bisect(steps = 12) {
  const f = (x) => x * x - 2;
  let lo = 1;
  let hi = 2;
  const history = [];
  for (let i = 0; i < steps; i += 1) {
    const mid = (lo + hi) / 2;
    const fmid = f(mid);
    history.push({ lo, hi, mid, fmid });
    if (Math.abs(fmid) < 1e-12) break;
    if (f(lo) * fmid < 0) hi = mid;
    else lo = mid;
  }
  return history;
}

export function assertionResult(got, expected, tolerance) {
  const pass = Math.abs(got - expected) <= tolerance;
  return {
    pass,
    message: pass
      ? "The assertion passed. It checked the program against a number you already trust. It did not test a physical bar."
      : "The assertion failed. The report keeps both numbers. It does not replace the result with the expected value.",
  };
}

export function gradeGit(order) {
  return GIT_STEPS.every((step, index) => order[index] === step);
}

export const STUDY_PARTS = Object.freeze([
  "A question one sentence long",
  "The assumptions, including what is left out",
  "The inputs and their units",
  "The mathematical model",
  "A Python file that implements that model",
  "An analytical benchmark",
  "A test with a tolerance",
  "A figure with units on both axes",
  "The numerical results",
  "An interpretation in ordinary language",
  "The limitations",
  "Instructions another person can follow",
]);

const WIDGETS = {
  environment: mountEnvironment,
  types: mountTypes,
  flow: mountFlow,
  functions: mountFunctions,
  records: mountRecords,
  debug: mountDebug,
  files: mountFiles,
  array: mountArray,
  plot: mountPlot,
  root: mountRoot,
  table: mountTable,
  tests: mountTests,
  git: mountGit,
  study: mountStudy,
  springs: mountSprings,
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
  host.replaceChildren(el("h3", { text }), el("p", { text: blurb }));
}

function mountEnvironment(host) {
  title(host, "Follow one run", "Python 3.12 or newer is the version this course names. On Windows, the installer option that adds Python to PATH is required, and the terminal must be opened again afterwards. Create the environment with python -m venv .venv, activate it, then install from requirements.txt. This page does not run Python.");
  const list = el("div", { class: "cards" });
  let current = 0;
  ENV_STEPS.forEach((step, index) => {
    const card = el("div", { class: "card step" });
    card.append(el("p", { text: `${index + 1}. ${step.title}. ${step.text}` }));
    list.append(card);
  });
  const status = statusLine();
  const picked = choice("Which one holds the extra libraries for this course only?", "box", [
    { value: "", label: "Choose" },
    { value: "os", label: "The operating system" },
    { value: "venv", label: "The virtual environment" },
    { value: "cwd", label: "The working directory" },
  ]);
  function mark() {
    [...list.children].forEach((card, index) => {
      if (index === current) card.setAttribute("aria-current", "step");
      else card.removeAttribute("aria-current");
    });
  }
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Next step", () => {
      current = Math.min(ENV_STEPS.length - 1, current + 1);
      mark();
    }),
    button("Previous step", () => {
      current = Math.max(0, current - 1);
      mark();
    }),
    button("Check", () => {
      say(status, picked.select.value === "venv" ? "pass" : "miss", picked.select.value === "venv"
        ? "Yes. The virtual environment is the box of packages. The working directory is only the folder you are standing in."
        : "Not quite. The operating system starts programs. The working directory is a folder. The virtual environment holds the packages.");
    }),
  );
  mark();
  host.append(list, picked.wrap, actions, status, keysNote());
}

function mountTypes(host) {
  title(host, "A name, a value, a unit", "force_kN = 25 stores a number. The name reminds you of the unit. The name does not convert anything. \"25\" + \"5\" glues text. 25 + 5 adds. This page does not run Python.");
  const tie = workedTie();
  const read = el("pre", {
    text: [
      "force_kN = 25",
      "length_m = 2.4",
      `25 + 5 = ${25 + 5}`,
      `"25" + "5" = ${"25" + "5"}`,
      `T1 stress from barReport is ${formatNumber(tie.stress_mpa)} MPa`,
      "Adding 5 m to 200 with no conversion mixes a count of metres with a count of millimetres.",
    ].join("\n"),
  });
  host.append(read, keysNote());
}

function mountFlow(host) {
  title(host, "One load case at a time", "A comparison asks a yes or no question. A for loop visits each load. The loop stops because the list ends. This picture uses stressesForLoadCases. This page does not run Python.");
  const rows = loadCaseLabels();
  const list = el("div", { class: "cards" });
  rows.forEach((row) => {
    list.append(el("p", {
      class: "card",
      text: `${formatNumber(row.force_kN, 0)} kN -> ${formatNumber(row.stress_mpa)} MPa -> ${row.label}`,
    }));
  });
  host.append(list, el("p", { text: "The limit is the classroom steel number in barbench.js. It is not a design-code check." }), keysNote());
}

function mountFunctions(host) {
  title(host, "Small functions, one formula", "Area, force in newtons, stress, and elongation are steps of barReport. Changing the force changes the stress. The area stays put until a size changes. This page does not run Python.");
  const read = el("pre");
  const force = slider("force", "Axial force in kN", 1, 80, 1, STEEL_TIE.force_kN, paint);
  function paint() {
    const report = barReport({ ...STEEL_TIE, force_kN: Number(force.input.value) });
    read.textContent = [
      `area = ${formatNumber(report.width_mm, 0)} mm * ${formatNumber(report.depth_mm, 0)} mm = ${formatNumber(report.area_mm2, 0)} mm^2`,
      `force = ${formatNumber(report.force_kN, 0)} kN = ${formatNumber(report.force_n, 0)} N`,
      `stress = force / area = ${formatNumber(report.stress_mpa)} MPa`,
      `elongation = ${formatNumber(report.elongation_mm)} mm`,
      "The function returns these values. A print is only how you look at them.",
    ].join("\n");
  }
  const status = statusLine();
  paint();
  host.append(force.wrap, read, button("Ask for a zero width", () => {
    const review = memberReview({ ...STEEL_TIE, width_mm: 0 });
    say(status, "miss", review.message);
  }), status, keysNote());
}

function mountRecords(host) {
  title(host, "A row is a member", "A list keeps order. A dictionary keeps named fields. A missing force is rejected. It is not filled in. This page does not run Python.");
  const kept = [];
  const view = el("pre");
  const name = el("input", { type: "text", value: "T4", "aria-label": "Member name" });
  const force = el("input", { type: "text", value: "40", "aria-label": "Force in kilonewtons" });
  const status = statusLine();
  function paint() {
    view.textContent = kept.length
      ? kept.map((row) => `${row.name}: ${formatNumber(row.stress_mpa)} MPa`).join("\n")
      : "No member stored yet.";
  }
  function take(forceText) {
    const parsed = forceText.trim() === "" ? Number.NaN : Number(forceText);
    const review = memberReview({
      ...STEEL_TIE,
      name: name.value.trim(),
      force_kN: parsed,
    });
    if (!review.ok) {
      say(status, "miss", review.message);
      return;
    }
    kept.push(review.report);
    say(status, "pass", `${review.report.name} is stored. The list length is ${kept.length}.`);
    paint();
  }
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Add the member", () => take(force.value)),
    button("Try a missing force", () => take("")),
    button("Reset", () => {
      kept.length = 0;
      status.textContent = "";
      delete status.dataset.state;
      paint();
    }),
  );
  paint();
  const nameLine = el("label", { class: "line" });
  nameLine.append("Name", name);
  const forceLine = el("label", { class: "line" });
  forceLine.append("Force in kN", force);
  host.append(nameLine, forceLine, actions, view, status, keysNote());
}

function mountDebug(host) {
  title(host, "Read the failure", "A syntax error stops before a result. An index error means the place does not exist. A zero area is rejected. None of these becomes a silent zero. This page does not run Python.");
  const cases = [
    { id: "syntax", text: "if stress > 250 without a colon is a syntax error. Python does not guess the stress." },
    { id: "index", text: "Six load cases use indexes 0 to 5. Index 9 raises IndexError. The seventh case is not invented." },
    { id: "zero", text: stressOrReject(0, 25000).message },
  ];
  const list = el("div", { class: "cards" });
  cases.forEach((item) => list.append(el("p", { class: "card", text: item.text })));
  const live = stressOrReject(workedTie().area_m2, workedTie().force_n);
  host.append(list, el("p", { text: `The classroom tie has a positive area, so its stress can be reported: ${formatNumber(live.stressPa / 1e6)} MPa.` }), keysNote());
}

function mountFiles(host) {
  title(host, "From a file to a result file", "The text below is a small CSV. Blank forces are rejected. Kept rows could be written to a result file with the same names. The encoding for this course is UTF-8. This page does not run Python.");
  const parsed = readBarCsv(SAMPLE_CSV);
  const mean = meanForce(parsed.kept);
  const view = el("pre", {
    text: [
      SAMPLE_CSV.trim(),
      "",
      `Kept: ${parsed.kept.map((row) => `${row.name} ${row.force_kN} kN`).join(", ")}`,
      `Rejected: ${parsed.rejected.map((row) => `${row.name} (${row.reason})`).join(" ")}`,
      `Mean of the kept forces: ${formatNumber(mean)} kN`,
      "The rejected row is absent from that mean.",
    ].join("\n"),
  });
  host.append(view, keysNote());
}

function mountArray(host) {
  title(host, "List, vector, array", "A Python list can hold the load cases. A NumPy array of those same numbers has a shape. Shape [6] means one row of six forces. A slice of the first three does not change the other three. Multiplying by 2 multiplies every entry. This page does that with JavaScript so you can see the shape. It does not run NumPy.");
  const viewData = arrayView([...LOAD_CASES_KN]);
  host.append(el("pre", {
    text: [
      `values ${viewData.values.join(", ")} kN`,
      `shape [${viewData.shape.join(", ")}]`,
      `index 0 is ${viewData.first} kN`,
      `first three: ${viewData.head.join(", ")} kN`,
      `each times 2: ${viewData.doubled.join(", ")} kN`,
      "A scalar is one number. A list is a Python sequence. An array adds a shape and elementwise arithmetic.",
    ].join("\n"),
  }), keysNote());
}

function mountPlot(host) {
  title(host, "The same stresses, two axis scales", "The points are the classroom tie. Stretching the vertical axis makes the rise look small. The numbers did not change. Label the axes with the quantity and the unit. This page draws with JavaScript. It does not run Matplotlib.");
  const points = tieCurve();
  const board = svg("svg", { viewBox: "0 0 320 220", role: "img", class: "figure" });
  const caption = el("p");
  let tall = false;
  function paint() {
    const maxStress = Math.max(...points.map((point) => point.stress_mpa));
    const yMax = tall ? Math.max(1000, maxStress) : maxStress * 1.1;
    board.replaceChildren();
    const plot = points.map((point, index) => {
      const x = 40 + (index / (points.length - 1)) * 250;
      const y = 190 - (point.stress_mpa / yMax) * 160;
      return [x, y];
    });
    board.append(svg("line", { x1: 40, y1: 190, x2: 300, y2: 190, class: "axis" }));
    board.append(svg("line", { x1: 40, y1: 20, x2: 40, y2: 190, class: "axis" }));
    board.append(svg("polyline", {
      points: plot.map((pair) => pair.join(",")).join(" "),
      fill: "none",
      class: "arrow",
    }));
    caption.textContent = tall
      ? `Vertical axis runs to ${formatNumber(yMax, 0)} MPa. The stresses still top out at ${formatNumber(maxStress)} MPa. The picture looks flatter. The data is the same.`
      : `Vertical axis fits the data, up to ${formatNumber(yMax)} MPa. Largest stress ${formatNumber(maxStress)} MPa. Force is in kN on the horizontal axis.`;
  }
  paint();
  host.append(board, caption, button("Stretch the vertical axis", () => {
    tall = !tall;
    paint();
  }), keysNote());
}

function mountRoot(host) {
  title(host, "A root you can check by hand", "Solve x^2 - 2 = 0 on the interval from 1 to 2 by bisection. The last midpoint should sit near the square root of 2. SciPy can call a solver for a harder equation. It does not remove the need to write the equation and a tolerance. This page does not run SciPy.");
  const history = bisect(16);
  const last = history[history.length - 1];
  const springs = twoSpringChain(SPRING_K1_N_PER_M, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N);
  host.append(el("pre", {
    text: [
      `Steps: ${history.length}`,
      `Last midpoint: ${formatNumber(last.mid, 6)}`,
      `f(mid) = ${formatNumber(last.fmid, 6)}`,
      "Stop when f(mid) is inside the tolerance you stated.",
      `A one-spring check from the course chain: u1 = ${formatNumber(springs.u1_mm)} mm.`,
      "That displacement is force over stiffness for the recorded springs, not a SciPy result.",
    ].join("\n"),
  }), keysNote());
}

function mountTable(host) {
  title(host, "Rows you keep and rows you drop", "A DataFrame is a table. A column is one field. Filtering keeps some rows. The blank force is not interpolated and not replaced with zero. This page uses the same CSV rules as the file panel. It does not run pandas.");
  const parsed = readBarCsv(SAMPLE_CSV);
  const steel = parsed.kept.filter((row) => row.name === "T1");
  host.append(el("pre", {
    text: [
      `Rows kept: ${parsed.kept.length}`,
      `Rows rejected: ${parsed.rejected.length} (${parsed.rejected.map((row) => row.name).join(", ")})`,
      `Mean force of kept rows: ${formatNumber(meanForce(parsed.kept))} kN`,
      `Filter name T1: ${steel.length} row, ${steel[0].force_kN} kN`,
      "Grouping would put rows with the same material together. This sample has no material column, so no group is invented.",
    ].join("\n"),
  }), keysNote());
}

function mountTests(host) {
  title(host, "An assertion is a software check", "Compare the classroom stress with itself, inside a tolerance, and then with a wrong expected value. A pass does not validate the bar in a laboratory. This page does not run pytest.");
  const tie = workedTie();
  const status = statusLine();
  const actions = el("div", { class: "actions" });
  actions.append(
    button("Expect the computed stress", () => {
      const result = assertionResult(tie.stress_mpa, tie.stress_mpa, 1e-9);
      say(status, result.pass ? "pass" : "miss", result.message);
    }),
    button("Expect a different number", () => {
      const result = assertionResult(tie.stress_mpa, tie.stress_mpa + 10, 1e-6);
      say(status, result.pass ? "pass" : "miss", result.message);
    }),
  );
  host.append(actions, status, keysNote());
}

function mountGit(host) {
  title(host, "A change becomes history", "Edit the file, stage the change, commit it, then push the branch. A later person can read the history. This Academy keeps curriculum work on a feature branch and opens a pull request. No password belongs in a commit. This page does not run git.");
  const labels = [
    { value: "edit", label: "Edit the working tree" },
    { value: "stage", label: "Stage the change" },
    { value: "commit", label: "Commit" },
    { value: "push", label: "Push the branch" },
  ];
  const picks = [0, 1, 2, 3].map((index) => choice(`Step ${index + 1}`, `git-${index}`, [
    { value: "", label: "Choose" },
    ...labels,
  ]));
  const status = statusLine();
  host.append(
    ...picks.map((pick) => pick.wrap),
    button("Check the order", () => {
      const order = picks.map((pick) => pick.select.value);
      if (order.some((value) => !value)) {
        say(status, "miss", "Choose all four steps. A blank is not a step.");
        return;
      }
      say(status, gradeGit(order) ? "pass" : "miss", gradeGit(order)
        ? "That is the order: working tree, staging, commit, push. Pull brings other people's commits onto your machine. It is not a backup of uncommitted work."
        : "The history is built in that order: edit, stage, commit, push. A commit cannot record a change that was never staged.");
    }),
    status,
    keysNote(),
  );
}

function mountStudy(host) {
  title(host, "What the study must contain", "Tick these only as a packing list. The browser does not grade the writing and does not call the list an oral defence. Explain the result to another person. A finished page is not mastery of the subject.");
  const list = el("div", { class: "cards" });
  for (const part of STUDY_PARTS) {
    const row = el("label", { class: "line" });
    row.append(el("input", { type: "checkbox" }), part);
    list.append(row);
  }
  const status = statusLine();
  host.append(list, button("What the ticks mean", () => {
    say(status, "pass", "The ticks are a reminder. They are not a mark, not a certificate, and not evidence that a structure is safe.");
  }), status, keysNote());
}

function mountSprings(host) {
  title(host, "Two springs, one chain", "The laboratory multiplies a stiffness matrix by a displacement column. These readouts come from twoSpringChain, the same relations as the course file. A zero stiffness is rejected rather than reported as zero displacement. This page does not run Python.");
  const read = el("pre");
  const extra = slider("extra", "Added newtons on the second force", 0, 400, 10, 0, paint);
  function paint() {
    const chain = twoSpringChain(SPRING_K1_N_PER_M, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N + Number(extra.input.value));
    read.textContent = [
      `u1 = ${formatNumber(chain.u1_mm)} mm`,
      `u2 = ${formatNumber(chain.u2_mm)} mm`,
      `K diagonal terms ${formatNumber(chain.k11, 0)} and ${formatNumber(chain.k22, 0)} N/m`,
      "Raising the second force moves both displacements, because the springs are in one chain.",
    ].join("\n");
  }
  const status = statusLine();
  paint();
  host.append(extra.wrap, read, button("Ask for zero stiffness", () => {
    try {
      twoSpringChain(0, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N);
      say(status, "miss", "A zero stiffness should have been rejected.");
    } catch (error) {
      say(status, "miss", error.message);
    }
  }), status, keysNote());
}
