/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser laboratories. They do not run Python, pytest, Git, Docker, or GitHub Actions. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  DEFAULTS,
  midspanDeflectionClosedM,
  midspanMomentNm,
  reactionsN,
  samples,
  sha256Hex,
} from "./repro.js";

const INK = "#ecebe8";
const CYAN = "#22d3ee";
const SAND = "#c6b59a";
const GREY = "#9aa3ab";

function num(id, fallback) {
  const node = document.getElementById(id);
  const value = node ? Number(node.value) : fallback;
  return Number.isFinite(value) ? value : fallback;
}

function textOf(id, fallback) {
  const node = document.getElementById(id);
  return node ? node.value : fallback;
}

function on(id) {
  const node = document.getElementById(id);
  return Boolean(node && node.checked);
}

function write(text) {
  const node = document.getElementById("readout");
  if (node) node.textContent = text;
}

function board() {
  return document.getElementById("plot");
}

function paint(markup) {
  const node = board();
  if (node) node.innerHTML = markup;
}

function bars(pairs) {
  const width = 640;
  const max = Math.max(...pairs.map((pair) => Math.abs(pair.value)), 1e-9);
  const gap = width / (pairs.length + 1);
  const marks = pairs.map((pair, index) => {
    const h = (Math.abs(pair.value) / max) * 160;
    const x = gap * (index + 0.55);
    const y = 210 - h;
    return `<rect x="${x}" y="${y}" width="36" height="${h}" fill="${pair.color}"></rect>
      <text x="${x + 18}" y="232" fill="${INK}" font-size="12" text-anchor="middle">${pair.label}</text>`;
  }).join("");
  paint(`<line x1="24" y1="210" x2="616" y2="210" stroke="${GREY}"></line>${marks}`);
}

function syncRanges() {
  document.querySelectorAll("[data-sync]").forEach((range) => {
    const target = document.getElementById(range.dataset.sync);
    if (!target) return;
    const push = (source, dest) => {
      source.addEventListener("input", () => {
        dest.value = source.value;
        draw();
      });
    };
    push(range, target);
    push(target, range);
  });
}

const state = { staged: "", commits: [], unseeded: 1, failure: "none" };

function repository() {
  const items = [
    ["readme", "README.md", "States the question and the command."],
    ["src", "src/ or python/", "Holds the model, separate from the inputs."],
    ["data", "data/beam.json", "Holds the span, the load, and the seed."],
    ["tests", "tests/", "Holds expectations that can fail."],
    ["licence", "LICENSE", "Says what another person may do with the code."],
    ["ci", ".github/workflows", "Runs the same command on a clean machine."],
    ["manifest", "MANIFEST.json", "Records hashes and the seed after a run."],
  ];
  const missing = items.filter(([id]) => !on(id));
  const present = items.length - missing.length;
  write([
    `${present} of ${items.length} teaching parts are switched on.`,
    missing.length ? `Missing: ${missing.map((item) => item[1]).join(", ")}.` : "The checklist is complete for this picture. A complete picture is not a validated beam.",
    "This page only toggles labels. It does not create files on disk.",
  ].join("\n"));
  const cells = items.map(([id, label], index) => {
    const y = 28 + index * 34;
    const fill = on(id) ? CYAN : SAND;
    return `<rect x="24" y="${y}" width="18" height="18" fill="${fill}"></rect><text x="52" y="${y + 14}" fill="${INK}" font-size="14">${label}</text>`;
  }).join("");
  paint(cells);
}

function git() {
  const working = textOf("edit", "M = w*L*L/8");
  const dirty = working !== state.staged && state.staged !== "";
  const unstaged = state.staged === "" ? working : working;
  write([
    `Working tree: ${working}`,
    `Staged: ${state.staged || "(nothing staged)"}`,
    `Commits: ${state.commits.length ? state.commits.join(" | ") : "(no commits yet)"}`,
    dirty || (state.staged === "" && working) ? "A change in the working tree is not history until it is committed." : "Staged text matches the box.",
    "This is a picture of Git. The page does not run git.",
  ].join("\n"));
  paint(`<text x="24" y="48" fill="${SAND}" font-size="16">working tree</text>
    <text x="220" y="48" fill="${CYAN}" font-size="16">staging</text>
    <text x="420" y="48" fill="${INK}" font-size="16">commits ${state.commits.length}</text>
    <rect x="24" y="70" width="160" height="80" fill="none" stroke="${SAND}"></rect>
    <rect x="220" y="70" width="160" height="80" fill="none" stroke="${CYAN}"></rect>
    <rect x="420" y="70" width="160" height="80" fill="none" stroke="${INK}"></rect>`);
  void unstaged;
}

function configLab() {
  const span = num("span", DEFAULTS.span_m);
  const load = num("load", DEFAULTS.load_N_per_m);
  const moment = midspanMomentNm(span, load);
  const [left] = reactionsN(span, load);
  const config = { ...DEFAULTS, span_m: span, load_N_per_m: load };
  const deflection = midspanDeflectionClosedM(config);
  const body = JSON.stringify({ span_m: span, load_N_per_m: load });
  write([
    `Left reaction ${left.toFixed(1)} N. Midspan moment ${moment.toFixed(1)} N m.`,
    `Downward deflection ${deflection.toExponential(6)} m.`,
    "The source token stays beam-model-v1. Only the configuration text changes.",
    "Units are metres and newtons per metre. This page does not run the package.",
  ].join("\n"));
  bars([
    { label: "M/1e3", value: moment / 1000, color: CYAN },
    { label: "v mm", value: deflection * 1000, color: SAND },
  ]);
  sha256Hex(body).then((digest) => {
    if (!digest) return;
    const node = document.getElementById("readout");
    if (node && !node.textContent.includes(digest.slice(0, 12))) {
      node.textContent += `\nConfiguration SHA-256 ${digest.slice(0, 16)}… The source token is not part of that hash.`;
    }
  });
}

function dependencies() {
  const spec = textOf("spec", "numpy>=2.3");
  const locked = textOf("locked", "2.1.0");
  const match = spec.match(/>=\s*(\d+)\.(\d+)/);
  const have = locked.match(/(\d+)\.(\d+)/);
  let ok = false;
  if (match && have) {
    const need = Number(match[1]) * 100 + Number(match[2]);
    const got = Number(have[1]) * 100 + Number(have[2]);
    ok = got >= need;
  }
  write([
    `Requested ${spec}. Locked ${locked}.`,
    ok ? "The locked version satisfies this lower bound." : "The lock does not satisfy the request. That is dependency drift, not a solved beam.",
    "A constraint such as >= names an allowed range. A lock names the version that was actually installed.",
    "This page does not install a package.",
  ].join("\n"));
  bars([
    { label: "ask", value: match ? Number(match[1]) + Number(match[2]) / 10 : 1, color: SAND },
    { label: "lock", value: have ? Number(have[1]) + Number(have[2]) / 10 : 1, color: ok ? CYAN : SAND },
  ]);
}

function seedLab() {
  const seedA = Math.max(0, Math.floor(num("seed-a", 14)));
  const seedB = Math.max(0, Math.floor(num("seed-b", 15)));
  const draw = (seed) => samples({ ...DEFAULTS, seed, sample_count: 1 })[0];
  const a = draw(seedA);
  const b = draw(seedB);
  const loose = 10000 + state.unseeded * 137;
  write([
    `Seed ${seedA} first load ${a.load_N_per_m.toFixed(3)} N/m.`,
    `Seed ${seedB} first load ${b.load_N_per_m.toFixed(3)} N/m.`,
    seedA === seedB ? "The same seed repeats the first load. A seed is not a measurement." : "Different seeds move the first load. Both are still the same beam model.",
    `Unseeded counter ${state.unseeded} gives a stand-in load ${loose} N/m. Pressing the button changes it because no seed was kept.`,
    "The generator is the lesson's linear congruential step, not NumPy. This page does not run the package.",
  ].join("\n"));
  bars([
    { label: "A", value: a.load_N_per_m, color: CYAN },
    { label: "B", value: b.load_N_per_m, color: INK },
    { label: "none", value: loose, color: SAND },
  ]);
}

async function hashLab() {
  const body = textOf("filebody", "abc");
  const digest = await sha256Hex(body);
  const known = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";
  if (!digest) {
    write("SHA-256 is unavailable in this browser. The text is still shown below. This is not a hash.\n" + body);
    paint(`<text x="24" y="80" fill="${SAND}" font-size="16">hash unavailable</text>`);
    return;
  }
  write([
    digest,
    body === "abc" ? "That matches the FIPS 180-4 vector for the three characters abc." : "The text is not the abc vector, so the digest differs.",
    digest === known ? "Changing one character will change the digest." : "A one-character edit does not preserve this digest.",
    "A matching SHA-256 identifies these bytes. It does not prove the beam.",
    "This page uses the browser implementation. The package uses hashlib. The page does not run hashlib.",
  ].join("\n"));
  paint(`<text x="24" y="120" fill="${INK}" font-size="18">${digest.slice(0, 32)}</text>`);
}

function testsLab() {
  const wrong = on("bug");
  const span = DEFAULTS.span_m;
  const load = DEFAULTS.load_N_per_m;
  const produced = wrong ? (load * span) / 8 : midspanMomentNm(span, load);
  const expected = midspanMomentNm(span, load);
  const returnsNumber = Number.isFinite(produced);
  const meetsFormula = Math.abs(produced - expected) < 1e-6;
  write([
    `Produced moment ${produced.toFixed(1)} N m. Expected w L^2 / 8 = ${expected.toFixed(1)} N m.`,
    `Test "the function returned a number": ${returnsNumber ? "pass" : "fail"}.`,
    `Test "the moment equals w L^2 / 8": ${meetsFormula ? "pass" : "fail"}.`,
    "The first test can pass while the scientific expectation fails.",
    "This page does not run pytest.",
  ].join("\n"));
  bars([
    { label: "got", value: produced, color: meetsFormula ? CYAN : SAND },
    { label: "wL2/8", value: expected, color: INK },
  ]);
}

function invariants() {
  const left = num("left", 48000);
  const right = num("right", 48000);
  const load = DEFAULTS.load_N_per_m;
  const span = DEFAULTS.span_m;
  const residual = left + right - load * span;
  const symmetric = Math.abs(left - right) < 1e-6;
  write([
    `Vertical residual ${residual.toFixed(3)} N. Total load ${load * span} N.`,
    symmetric ? "The two reactions match." : "The reactions are not symmetric. The uniform load on a simply supported span is.",
    Math.abs(residual) < 1e-6 ? "Vertical equilibrium holds for these two numbers." : "Vertical equilibrium does not hold. A plot of the beam would not repair that.",
    "Reactions are newtons, upward. The load is 12000 N/m over 8 m.",
    "This page does not run the package.",
  ].join("\n"));
  bars([
    { label: "left", value: left, color: CYAN },
    { label: "right", value: right, color: INK },
    { label: "wL", value: load * span, color: SAND },
  ]);
}

function notebook() {
  const mode = textOf("mode", "cell");
  const deflection = midspanDeflectionClosedM(DEFAULTS);
  const lines = {
    cell: "The cell stores 0.015238 m. A second person who does not re-execute, or who executes a later cell first, can quote a stale number.",
    module: "The deflection is computed by the shared function. The notebook calls it. The formula is not copied into the cell.",
    command: "The command python -I python/run_cli.py writes results.json. The notebook is not required for that run.",
  };
  write([
    lines[mode] || lines.cell,
    `Shared-function deflection ${deflection.toExponential(6)} m downward.`,
    "This page does not execute a notebook kernel.",
  ].join("\n"));
  bars([{ label: "v mm", value: deflection * 1000, color: mode === "cell" ? SAND : CYAN }]);
}

function ci() {
  const failure = textOf("failure", "none");
  const stages = ["checkout", "install", "invariants", "outputs"];
  const stop = { none: 99, install: 1, invariant: 2, output: 3 }[failure] ?? 99;
  const rows = stages.map((name, index) => {
    let mark = "pass";
    if (index === stop) mark = "fail";
    if (index > stop) mark = "skipped";
    return `${name}: ${mark}`;
  });
  write([
    rows.join("\n"),
    failure === "none" ? "Every stage in this picture passed. A passing picture is not evidence that the beam is safe or true." : "The job stopped at the failed stage. Later stages did not repair it.",
    "This page does not run GitHub Actions.",
  ].join("\n"));
  const marks = stages.map((name, index) => {
    const fill = index === stop ? SAND : index > stop ? GREY : CYAN;
    const x = 40 + index * 150;
    return `<rect x="${x}" y="80" width="120" height="48" fill="${fill}"></rect><text x="${x + 60}" y="110" fill="#0d0d0e" font-size="14" text-anchor="middle">${name}</text>`;
  }).join("");
  paint(marks);
}

function logging() {
  const span = num("span-bad", -8);
  const style = textOf("style", "traceable");
  let message = "";
  if (span > 0) message = `Span ${span} m is accepted by this gate.`;
  else if (style === "silent") message = "Return value 0. No reason is given. A later table can treat 0 m as a real span.";
  else if (style === "vague") message = "Error.";
  else message = `span_m: ${span} must be positive. The unit is metres. The run stopped before writing results.json.`;
  write([
    message,
    "A failed configuration is a result about the input. It is not a deflection.",
    "This page does not run the package.",
  ].join("\n"));
  bars([{ label: "span", value: span, color: span > 0 ? CYAN : SAND }]);
}

function manifest() {
  const want = {
    config: on("rec-config"),
    seed: on("rec-seed"),
    output: on("rec-output"),
    clock: on("rec-clock"),
    home: on("rec-home"),
    token: on("rec-token"),
  };
  if (want.home || want.token) {
    write("Refused. A manifest for this course does not record a home directory or a token. Untick those boxes.\nThis page does not upload anything.");
    paint(`<text x="24" y="100" fill="${SAND}" font-size="18">refused</text>`);
    return;
  }
  const config = { ...DEFAULTS };
  const id = `beam-${config.span_m}-${config.load_N_per_m}-seed-${want.seed ? config.seed : "omitted"}`;
  write([
    `Teaching identifier ${id}.`,
    want.config ? "Configuration values are included." : "The configuration is missing, so another person cannot see the load.",
    want.output ? "An output hash slot is included. This page does not hash a real results file." : "No output hash is included.",
    want.clock ? "The clock is run metadata. It is not part of the scientific identifier above, because two equal runs happen at different times." : "No clock is stored.",
    `Deterministic deflection ${midspanDeflectionClosedM(config).toExponential(6)} m.`,
    "This page does not write MANIFEST.json.",
  ].join("\n"));
  bars([{ label: "v mm", value: midspanDeflectionClosedM(config) * 1000, color: CYAN }]);
}

function audit() {
  const items = [
    ["q-question", "A stated engineering question"],
    ["q-config", "Inputs outside the source file"],
    ["q-seed", "A recorded seed"],
    ["q-test", "A test with an expected number"],
    ["q-command", "One command that repeats the run"],
    ["q-hash", "Hashes of inputs and outputs"],
    ["q-limit", "A limitation that separates verification from validation"],
  ];
  const missing = items.filter(([id]) => !on(id));
  write([
    missing.length ? `Missing evidence: ${missing.map((item) => item[1]).join("; ")}.` : "The pictured bundle has every listed item. That still does not validate a built beam.",
    "Reproducibility asks whether the computation can be repeated. Verification asks whether the equations were solved. Validation asks whether the model is the right one for a decision.",
    "This page does not open a repository.",
  ].join("\n"));
  bars(items.map(([id, label]) => ({ label: label.slice(0, 8), value: on(id) ? 1 : 0.15, color: on(id) ? CYAN : SAND })));
}

function capstone() {
  const claim = on("claim-valid");
  const files = ["c-readme", "c-config", "c-tests", "c-ci", "c-manifest", "c-report"].filter((id) => on(id));
  const gaps = ["c-readme", "c-config", "c-tests", "c-ci", "c-manifest", "c-report"].filter((id) => !on(id));
  write([
    gaps.length ? `Unchecked deliverables: ${gaps.join(", ")}.` : "The listed deliverables are checked in this picture.",
    claim ? "The validation claim is not supported. Nothing in the bundle is a measured beam." : "Validation is correctly left open. The closed-form deflection verifies the arithmetic.",
    `Classroom deflection ${midspanDeflectionClosedM(DEFAULTS).toExponential(6)} m downward, which is 8/525 m for these inputs.`,
    "This page does not certify the work and does not run the package.",
  ].join("\n"));
  bars([
    { label: "files", value: files.length, color: CYAN },
    { label: "claim", value: claim ? 1 : 0, color: claim ? SAND : GREY },
  ]);
}

const DRAW = {
  repository,
  git,
  config: configLab,
  dependencies,
  seed: seedLab,
  hash: hashLab,
  tests: testsLab,
  invariants,
  notebook,
  ci,
  logging,
  manifest,
  audit,
  capstone,
};

function draw() {
  const id = document.body.dataset.lab;
  const fn = DRAW[id];
  if (fn) fn();
}

function wire() {
  document.addEventListener("input", (event) => {
    if (event.target && event.target.matches("input, textarea, select")) draw();
  });
  document.addEventListener("change", (event) => {
    if (event.target && event.target.matches("input, textarea, select")) draw();
  });
  const stage = document.getElementById("stage");
  const commit = document.getElementById("commit");
  const bump = document.getElementById("bump-unseeded");
  if (stage) {
    stage.addEventListener("click", () => {
      state.staged = textOf("edit", "");
      draw();
    });
  }
  if (commit) {
    commit.addEventListener("click", () => {
      if (!state.staged) return;
      state.commits.push(state.staged);
      draw();
    });
  }
  if (bump) {
    bump.addEventListener("click", () => {
      state.unseeded += 1;
      draw();
    });
  }
  syncRanges();
  draw();
}

if (typeof document !== "undefined") wire();

if (typeof document !== "undefined") mountLaboratory(document);
