/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Writes Courses 15 and 16. Run from the studio root:
   node scripts/write_pathways_11_12.mjs */

import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

const ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E";

function write(relative, text) {
  const full = path.join(root, relative);
  mkdirSync(path.dirname(full), { recursive: true });
  writeFileSync(full, text.replace(/\r\n/g, "\n"), "utf8");
}

function head(title, description, css, scheme = "light") {
  return `<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${title}</title>
  <meta name="description" content="${description}">
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="${scheme}">
  <link rel="icon" href="${ICON}">
  <link rel="stylesheet" href="${css}src/style.css">
  <link rel="stylesheet" href="css/course.css">
</head>`;
}

function pathNav(lessons, current) {
  return lessons.map((item) => {
    const here = item.id === current ? ' aria-current="page"' : "";
    return `        <li><a href="${item.file}" data-id="${item.id}" title="${item.title}"${here}>${item.id}</a></li>`;
  }).join("\n");
}

function sections(blocks) {
  return blocks.map(([id, title, html]) => `      <h2 id="${id}">${title}</h2>\n${html}`).join("\n");
}

function lessonPage(course, lessons, lesson) {
  const depth = "../../..";
  return `${head(`Lesson ${lesson.id}. ${lesson.title}`, lesson.stand, `${depth}/`)}
<body class="course" data-lesson="${lesson.id}">
  <a class="skip" href="#main">Skip to the lesson</a>
  <header class="course-head">
    <a class="mark" href="${depth}/index.html">Academy</a>
    <a class="mark" href="../index.html">${course.short}</a>
    <p class="progress" id="progress">Progress stays in this browser. A mark is not a certificate.</p>
    <nav aria-label="Lessons">
      <ol class="path">
${pathNav(lessons, lesson.id)}
      </ol>
    </nav>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson ${lesson.id}</p>
      <h1>${lesson.title}</h1>
      <p class="stand">${lesson.stand}</p>
      <p class="callout">${course.disclaimer}</p>
${sections(lesson.blocks)}
      <p><button type="button" id="mark-complete">Mark this lesson in this browser</button></p>
      <p>That mark stays in this browser under the key <code>${course.key}</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>
    </article>
  </main>
  <script type="module" src="../js/course.js"></script>
</body>
</html>
`;
}

function indexPage(course, lessons, labs) {
  const lessonList = lessons.map((item) => `        <li><a href="lessons/${item.file}">${item.id}. ${item.title}</a></li>`).join("\n");
  const labList = labs.map((item) => `        <li><a href="labs/${item.file}">${item.title}</a></li>`).join("\n");
  return `${head(course.title, course.lead, "../../")}
<body class="course wide" data-lesson="index">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">${course.short}</a>
    <p class="progress" id="progress">Progress stays in this browser. A mark is not a certificate.</p>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">${course.short}</p>
      <h1>${course.title}</h1>
      <p class="stand">${course.lead}</p>
      <p class="status" data-state="now">Available now</p>
      <p>${course.opening}</p>
      <p>${course.pathway}</p>
      <h2>How a lesson is organised</h2>
      <p>${course.disclaimer}</p>
      <h2>Lessons</h2>
      <ol>
${lessonList}
      </ol>
      <h2>Laboratories</h2>
      <ul>
${labList}
      </ul>
      <h2>Files on your computer</h2>
      <p>Instructions: <a href="exercises/RUN.md">exercises/RUN.md</a>.</p>
      <h2>Assessment</h2>
      <p><a href="assessment.html">What is assessed</a>. <a href="applications.html">Where this is used later</a>.</p>
      <h2>What you should be able to do at the end</h2>
      <ul>
${course.outcomes.map((item) => `        <li>${item}</li>`).join("\n")}
      </ul>
      <h2>Marks</h2>
      <p>Each lesson can be marked in this browser under <code>${course.key}</code>. The mark is not a grade, not a certificate, and not an offer of admission or publication.</p>
      <p>Code on this site is <a href="../../LICENSE">MIT</a>. The lesson text is <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
    </article>
  </main>
  <script type="module" src="js/course.js"></script>
</body>
</html>
`;
}

function sidePage(course, fileTitle, stand, inner) {
  return `${head(fileTitle, stand, "../../")}
<body class="course wide" data-lesson="page">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">${course.short}</a>
  </header>
  <main id="main">
    <article class="sheet">
      <h1>${fileTitle}</h1>
      <p class="stand">${stand}</p>
      ${inner}
      <p><a href="index.html">Course index</a></p>
    </article>
  </main>
</body>
</html>
`;
}

function labPage(course, lab) {
  return `${head(lab.title, lab.stand, "../../../", "dark")}
<body class="course lab wide" data-lab="${lab.id}" data-lesson="lab">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">${course.short}</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Laboratory</p>
      <h1>${lab.title}</h1>
      <p class="stand">${lab.stand}</p>
      <p class="callout">${course.disclaimer} The numbers come from <code>js/${course.calc}</code>.</p>
      <div class="controls">
${lab.controls}
      </div>
      <svg id="plot" class="svg-lab" viewBox="0 0 640 220" role="img" aria-label="${lab.title}"></svg>
      <p id="readout" class="step-readout" aria-live="polite"></p>
      <p><a href="../index.html">Back to the course</a></p>
    </article>
  </main>
  <script type="module" src="../js/labs.js"></script>
</body>
</html>
`;
}

const p = (text) => `      <p>${text}</p>`;
const ul = (items) => `      <ul>\n${items.map((item) => `        <li>${item}</li>`).join("\n")}\n      </ul>`;
const ol = (items) => `      <ol>\n${items.map((item) => `        <li>${item}</li>`).join("\n")}\n      </ol>`;
const pre = (text) => `      <pre class="eq">${text}</pre>`;

function numeric(source, legend, tol, digits) {
  return `      <form class="check" data-check="numeric" data-source="${source}" data-tol="${tol}" data-digits="${digits}"><label>${legend}<input name="answer" inputmode="decimal"></label><button type="submit">Check</button><p class="check-result" role="status"></p></form>`;
}

function choice(correct, legend, options) {
  const labels = options.map(([value, label, why]) => `        <label><input type="radio" name="answer" value="${value}" data-why="${why}"> ${label}</label>`).join("\n");
  return `      <form class="check" data-check="choice" data-correct="${correct}"><fieldset><legend>${legend}</legend>\n${labels}\n      </fieldset><button type="submit">Check</button><p class="check-result" role="status"></p></form>`;
}

function explain(min, model) {
  return `      <form class="check" data-check="explain" data-min="${min}"><label>Write the defence.<textarea name="answer" rows="5"></textarea></label><button type="submit">Check</button><p class="check-result" role="status"></p><p class="model" hidden>${model}</p></form>`;
}

function viva(summary, answer) {
  return `      <details>\n        <summary>${summary}</summary>\n        <p><strong>Technically sound model answer.</strong> ${answer}</p>\n      </details>`;
}

const courseJs = (calcFile, key) => `/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { formatNumber, parseNumber, snapshot } from "./${calcFile}";
import { bootLearning } from "../../../src/learn/course-boot.js";

const STORAGE_KEY = "${key}";

function expected(source) {
  const values = snapshot();
  if (Object.hasOwn(values, source)) return values[source];
  throw new Error("This check has no calculation behind it.");
}

function loadRecord() {
  try {
    const raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    return {
      visited: Array.isArray(raw.visited) ? raw.visited.filter((id) => typeof id === "string") : [],
      complete: Array.isArray(raw.complete) ? raw.complete.filter((id) => typeof id === "string") : [],
    };
  } catch {
    return { visited: [], complete: [] };
  }
}

function saveRecord(record) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(record));
}

function lessonId() {
  return document.body.dataset.lesson || "";
}

function setStatus(node, state, text) {
  if (!node) return;
  node.dataset.state = state;
  node.textContent = text;
}

function rememberVisit(record) {
  const id = lessonId();
  if (id && id !== "index" && id !== "page" && id !== "lab" && !record.visited.includes(id)) {
    record.visited.push(id);
    saveRecord(record);
  }
  return record;
}

function markPath(record) {
  document.querySelectorAll("ol.path a").forEach((link) => {
    const id = link.dataset.id;
    if (record.complete.includes(id)) link.dataset.state = "done";
    else if (record.visited.includes(id)) link.dataset.state = "seen";
  });
}

function writeProgress(record) {
  const node = document.getElementById("progress");
  if (!node) return;
  node.textContent = "Progress stays in this browser. A mark is not a certificate.";
}

function gradeForm(form, result) {
  const field = form.querySelector("input");
  let value;
  try {
    value = expected(form.dataset.source);
  } catch (error) {
    setStatus(result, "miss", error.message);
    return;
  }
  const tolerance = Number(form.dataset.tol ?? "0");
  try {
    const got = parseNumber(field.value);
    const diff = Math.abs(got - value);
    const shown = formatNumber(value, Number(form.dataset.digits ?? "4"));
    if (diff <= tolerance) setStatus(result, "pass", "That matches the calculation. It gives " + shown + ".");
    else setStatus(result, "miss", "Not yet. The calculation gives " + shown + ". Yours differs by " + formatNumber(diff, 4) + ".");
  } catch (error) {
    setStatus(result, "miss", error.message);
  }
}

function gradeChoice(form, result) {
  const selected = form.querySelector("input[type='radio']:checked");
  if (!selected) {
    setStatus(result, "miss", "Choose one answer before the check.");
    return;
  }
  const why = selected.dataset.why || "";
  if (selected.value === form.dataset.correct) setStatus(result, "pass", why);
  else setStatus(result, "miss", why);
}

function gradeExplain(form, result) {
  const field = form.querySelector("textarea");
  const minimum = Number(form.dataset.min ?? "80");
  const model = form.querySelector(".model");
  const written = field.value.trim().length;
  if (written < minimum) {
    setStatus(result, "miss", "Write the reason in your own words first. " + minimum + " characters is the gate. You have " + written + ".");
    return;
  }
  if (model) model.hidden = false;
  setStatus(result, "pass", "There is no automatic mark for prose. Compare your reasoning with the model answer.");
}

function wireChecks() {
  document.querySelectorAll("form[data-check]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const result = form.querySelector(".check-result");
      if (form.dataset.check === "numeric") gradeForm(form, result);
      else if (form.dataset.check === "choice") gradeChoice(form, result);
      else if (form.dataset.check === "explain") gradeExplain(form, result);
    });
  });
}

function wireComplete(record) {
  const button = document.querySelector("#mark-complete");
  if (!button) return;
  const id = lessonId();
  const paint = () => {
    button.textContent = record.complete.includes(id) ? "Marked in this browser" : "Mark this lesson in this browser";
  };
  paint();
  button.addEventListener("click", () => {
    if (!record.complete.includes(id)) record.complete.push(id);
    saveRecord(record);
    markPath(record);
    writeProgress(record);
    paint();
  });
}

export function boot() {
  const record = rememberVisit(loadRecord());
  markPath(record);
  writeProgress(record);
  wireChecks();
  wireComplete(record);
  void bootLearning();
}

if (typeof document !== "undefined") boot();
`;

const numberHelpers = `export function parseNumber(text) {
  const value = Number(String(text).trim());
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

export function formatNumber(value, digits) {
  return Number(value).toFixed(digits);
}
`;

const manuscriptJs = `/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Classroom manuscript beam. Same teaching case as Course 14.
   It is not a measured structure. */

export const LOAD_N_PER_M = 12000;
export const SPAN_M = 8;
export const MODULUS_PA = 210e9;
export const INERTIA_M4 = 0.0002;
export const DEPTH_M = 0.3;

export function reactionN(load = LOAD_N_PER_M, span = SPAN_M) {
  return (load * span) / 2;
}

export function momentNm(load = LOAD_N_PER_M, span = SPAN_M) {
  return (load * span * span) / 8;
}

export function stressPa(load = LOAD_N_PER_M, span = SPAN_M, depth = DEPTH_M, inertia = INERTIA_M4) {
  return (momentNm(load, span) * (depth / 2)) / inertia;
}

export function deflectionM(load = LOAD_N_PER_M, span = SPAN_M, modulus = MODULUS_PA, inertia = INERTIA_M4) {
  return (5 * load * span ** 4) / (384 * modulus * inertia);
}

export function snapshot(load = LOAD_N_PER_M, span = SPAN_M) {
  const stress = stressPa(load, span);
  return {
    load_N_per_m: load,
    span_m: span,
    depth_m: DEPTH_M,
    modulus_GPa: MODULUS_PA / 1e9,
    reaction_N: reactionN(load, span),
    moment_Nm: momentNm(load, span),
    stress_MPa: stress / 1e6,
    deflection_m: deflectionM(load, span),
    doubled_reaction_N: reactionN(load * 2, span),
    equal_reactions: 2,
  };
}

${numberHelpers}`;

const manuscriptPy = `"""Classroom manuscript beam. Same teaching case as Course 14."""

LOAD_N_PER_M = 12000.0
SPAN_M = 8.0
MODULUS_PA = 210e9
INERTIA_M4 = 0.0002
DEPTH_M = 0.3


def reaction_n(load=LOAD_N_PER_M, span=SPAN_M):
    return load * span / 2.0


def moment_nm(load=LOAD_N_PER_M, span=SPAN_M):
    return load * span * span / 8.0


def stress_pa(load=LOAD_N_PER_M, span=SPAN_M, depth=DEPTH_M, inertia=INERTIA_M4):
    return moment_nm(load, span) * (depth / 2.0) / inertia


def deflection_m(load=LOAD_N_PER_M, span=SPAN_M, modulus=MODULUS_PA, inertia=INERTIA_M4):
    return 5.0 * load * span ** 4 / (384.0 * modulus * inertia)


def snapshot():
    stress = stress_pa()
    return {
        "reaction_N": reaction_n(),
        "moment_Nm": moment_nm(),
        "stress_MPa": stress / 1e6,
        "deflection_m": deflection_m(),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(snapshot()))
`;

const specialJs = `/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Stored ShellBench marks already printed on the Academy homepage.
   This file does not recompute the count. */

export const WHOLE_BUILDING_FRACTION = 0.0566346;
export const FLOOR_FRACTION = 0.143377;
export const LIGHTER_BUILDINGS = 32;
export const BUILDINGS = 33;
export const NAMED_COURSES = 5;
export const SHAKE_TABLE_TESTS = 0;
export const FIELD_MEASUREMENTS = 0;

export function oneDecimalPercent(fraction) {
  return Math.round(fraction * 1000) / 10;
}

export function snapshot() {
  return {
    whole_percent: oneDecimalPercent(WHOLE_BUILDING_FRACTION),
    floor_percent: oneDecimalPercent(FLOOR_FRACTION),
    lighter_buildings: LIGHTER_BUILDINGS,
    buildings: BUILDINGS,
    named_courses: NAMED_COURSES,
    shake_table_tests: SHAKE_TABLE_TESTS,
    field_measurements: FIELD_MEASUREMENTS,
    hub_studies: 7,
  };
}

${numberHelpers}`;

const specialPy = `"""Stored ShellBench marks. This module does not recompute the count."""

WHOLE_BUILDING_FRACTION = 0.0566346
FLOOR_FRACTION = 0.143377


def one_decimal_percent(fraction):
    return round(fraction * 1000) / 10.0


def snapshot():
    return {
        "whole_percent": one_decimal_percent(WHOLE_BUILDING_FRACTION),
        "floor_percent": one_decimal_percent(FLOOR_FRACTION),
        "lighter_buildings": 32,
        "buildings": 33,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(snapshot()))
`;

const css = `/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

@import url("../../01-engineering-foundations/css/course.css");

body.course .svg-lab {
  width: 100%;
  height: auto;
  background: var(--lab-stage);
  border: 1px solid var(--rule);
}

body.course .controls {
  display: grid;
  gap: 0.75rem;
  margin: 1rem 0;
}

body.course .controls label {
  display: grid;
  gap: 0.25rem;
}

body.course .controls input,
body.course .controls select,
body.course .controls textarea,
body.course .controls button,
body.course .row-buttons button {
  min-height: 2.25rem;
}

body.course .step-readout,
body.course pre {
  font-family: ui-monospace, Consolas, monospace;
  white-space: pre-wrap;
}

body.course button,
body.course input,
body.course select {
  min-width: 1.5rem;
}
`;

function bankFile(calcImport, pairs) {
  const body = pairs.map((item) => `  pair("${item.id}",
    ${item.primary},
    ${item.follow}),`).join("\n");
  return `/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "${calcImport}";
import { choice, numeric, option, pair } from "./bank.js";

const values = () => snapshot();
const opt = option;

export const problems = [
${body}
];
`;
}

const course15 = {
  short: "Course 15",
  title: "Scientific Research and Publication",
  lead: "Write a claim another person can check, and say what the number does not establish. This course does not submit a paper.",
  key: "academy-course-15",
  calc: "manuscript.js",
  folder: "courses/15-scientific-research-publication",
  disclaimer: "This page does not run Python. The browser uses the JavaScript twin of python/manuscript.py. A mark is not a certificate. Publication is not offered here.",
  opening: "The running model is the Course 14 teaching beam: an 8 m simple span, 12000 N/m downward, E = 210 GPa, I = 0.0002 m^4, and depth 0.3 m. Self-weight is omitted. It is not a tested beam and not a building.",
  pathway: "Pathway 11 is partly open. Course 15 is the published module. The path is partly open. Publication is not offered, and completing the lessons does not submit a manuscript.",
  outcomes: [
    "Separate a question, a model claim, and a sentence about the world.",
    "Compute the classroom reactions, midspan moment, bending stress, and downward deflection, and name the units.",
    "State the assumptions that the number does not remove.",
    "Refuse a publication claim, a code check, and a laboratory validation that this beam does not support.",
  ],
};

const lessons15 = [
  {
    id: "00", file: "00-question.html", title: "A question before a manuscript",
    stand: "A manuscript starts by naming the object and the decision the number is for.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Name the object a manuscript is about.", "Separate a question from a claim of novelty.", "Say what this course will not submit."])],
      ["previous", "Required previous knowledge", p("Courses 01 to 14. You can compute a simply supported beam and you can say that a passing test is not a physical validation.")],
      ["intuition", "Intuition", p("Before anyone writes a paper, they have to be able to point at the thing. For this course the thing is one teaching beam, not a city and not a journal.")],
      ["technical", "Mathematical derivation", p("There is no new equilibrium equation in this lesson. The formulation is the sentence that names the span, the load, and the supports before a symbol is used.")],
      ["engineering", "Engineering and computational application", p("The beam is 8 m between simple supports with a uniform load of 12000 N/m. Self-weight is omitted. Those words are part of the question.")],
      ["worked", "Worked example", p("A usable question is: for this teaching beam, what are the reactions and the midspan moment, and what does that pair not prove? A question that says only 'advance the field' names no object.")],
      ["python", "Python", p("The same inputs live in <a href=\"../python/manuscript.py\">python/manuscript.py</a> and in <code>js/manuscript.js</code>. The page does not run the Python file.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/beam.html\">The manuscript beam</a> shows the reactions as the load changes. It is still the teaching model.")],
      ["practice", "Practice", ol(["Write the question in one sentence that names the span and the load.", "Delete any word that claims a building or a publication."])],
      ["verification", "Verification check", numeric("span_m", "What is the classroom span, in m?", "1e-9", "0") + "\n" + choice("object", "A research question on this course must name which object?", [["object", "The teaching beam and its supports.", "The object is the beam written above."], ["novel", "That the work is novel.", "Novelty is not a span or a load."], ["journal", "The journal that will accept it.", "This course does not submit a paper."]])],
      ["mistakes", "Common mistakes", ul(["Opening with a claim of novelty and no object.", "Calling the teaching beam a building."])],
      ["viva", "Viva questions", viva("What is the object of this manuscript?", "An 8 m simply supported beam with 12000 N/m. Self-weight is omitted. It is not a tested structure.")],
      ["research", "Where this skill is used", p("Every study on the <a href=\"../../../research.html\">research hub</a> starts from a named question. This lesson does not add a result to those studies.")],
      ["summary", "Summary", p("Name the beam before you name a contribution.")],
      ["next", "Next", p("<a href=\"01-evidence.html\">Lesson 01</a> asks what counts as evidence for that question. Pathway 11 is partly open. Publication is not offered.")],
    ],
  },
  {
    id: "01", file: "01-evidence.html", title: "Evidence, units, and a checkable claim",
    stand: "A claim that another person can check carries a number, a unit, and a method.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Attach a unit to a reaction.", "Refuse a unitless 'about 48000' as a finished claim.", "Keep the method next to the number."])],
      ["previous", "Required previous knowledge", p("Lesson 00. Equilibrium of a simply supported beam from Course 05.")],
      ["intuition", "Intuition", p("If two people disagree, the unit tells you whether they are talking about the same quantity. Newtons are not metres.")],
      ["technical", "Mathematical derivation", pre("R = w L / 2") + p("Each support of a symmetric simple beam carries half the total load. w is force per length. L is length. R is force.")],
      ["engineering", "Engineering and computational application", p("For w = 12000 N/m and L = 8 m, the total load is 96000 N and each reaction is 48000 N. That is a claim about the model.")],
      ["worked", "Worked example", p("12000 times 8 is 96000 N. Half of that is 48000 N. The unit stays newtons. A sentence that drops the unit is not yet the claim.")],
      ["python", "Python", p("Run <code>python -I python/manuscript.py</code> from the course folder. It prints the same reaction. The page does not run that command.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/beam.html\">Change the load</a> and read the reaction in newtons.")],
      ["practice", "Practice", ol(["Compute the reaction for 6000 N/m on the same span.", "Say which unit you refused to drop."])],
      ["verification", "Verification check", numeric("reaction_N", "What is one vertical reaction of the classroom beam, in N?", "0.1", "0") + "\n" + choice("unit", "Which sentence is evidence?", [["unit", "Each reaction is 48000 N, from w L / 2.", "The unit and the method are both present."], ["bare", "The answer is about 48000.", "A bare number is not yet a unit."], ["safe", "The beam is safe.", "Safety was not calculated."]])],
      ["mistakes", "Common mistakes", ul(["Quoting 48000 with no unit.", "Calling the reaction an allowable load."])],
      ["viva", "Viva questions", viva("What does 48000 N establish?", "It is one reaction of this teaching beam under the stated load. It is not a measured support force.")],
      ["research", "Where this skill is used", p("A hub record that quotes a median also quotes the boundary. This lesson uses only the classroom beam.")],
      ["summary", "Summary", p("Evidence here is 48000 N from w L / 2.")],
      ["next", "Next", p("<a href=\"02-beam.html\">Lesson 02</a> adds the midspan moment to the same claim.")],
    ],
  },
  {
    id: "02", file: "02-beam.html", title: "The teaching beam, written as a manuscript",
    stand: "The moment belongs in the same paragraph as the reaction, with the same assumptions.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Derive the midspan moment for a uniform simple beam.", "Keep the sign: sagging positive in this course.", "Put both numbers in one paragraph."])],
      ["previous", "Required previous knowledge", p("Lesson 01 and the shear and moment habit from Course 05.")],
      ["intuition", "Intuition", p("The reactions say how the supports share the load. The moment says how hard the beam is bent at midspan. They are one story, not two papers.")],
      ["technical", "Mathematical derivation", pre("M = w L^2 / 8") + p("Cut the beam at midspan. The reaction 48000 N acts with a lever of 4 m, and the load on half the span acts at 2 m from the cut. 48000 times 4, minus 48000 times 2, is 96000 N m sagging.")],
      ["engineering", "Engineering and computational application", p("The manuscript sentence is: each reaction is 48000 N and the midspan sagging moment is 96000 N m. Simple supports, uniform load, self-weight omitted.")],
      ["worked", "Worked example", p("w L^2 / 8 = 12000 times 64 / 8 = 96000 N m. The same 96000 N is the total load, which is a different quantity. Do not swap the units.")],
      ["python", "Python", p("<a href=\"../python/manuscript.py\">manuscript.py</a> prints moment_Nm beside reaction_N. Compare them with the hand lines before you trust the file.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/beam.html\">The laboratory</a> reprints both numbers when you move the load.")],
      ["practice", "Practice", ol(["Recompute the moment if the span is still 8 m and the load is 12000 N/m.", "Write the one-paragraph claim."])],
      ["verification", "Verification check", numeric("moment_Nm", "What is the midspan sagging moment, in N m?", "0.1", "0") + "\n" + choice("statics", "The moment formula is which kind of statement?", [["statics", "Equilibrium of this beam.", "No material has entered yet."], ["test", "A laboratory measurement.", "Nothing was measured."], ["code", "A code capacity.", "No code check is in the formula."]])],
      ["mistakes", "Common mistakes", ul(["Reporting 96000 N m as 96000 N.", "Adding self-weight after the sentence said it was omitted."])],
      ["viva", "Viva questions", viva("Why do the reaction and the moment share a paragraph?", "They come from one load and one span. Splitting them hides the shared assumptions.")],
      ["research", "Where this skill is used", p("Course 14 uses this beam as a reproducibility exercise. This course uses it as a manuscript exercise. Neither use is a building.")],
      ["summary", "Summary", p("48000 N and 96000 N m, sagging positive, self-weight omitted.")],
      ["next", "Next", p("<a href=\"03-limits.html\">Lesson 03</a> turns the moment into a stress and then stops the claim.")],
    ],
  },
  {
    id: "03", file: "03-limits.html", title: "The stress the manuscript must not overclaim",
    stand: "72 MPa is the elastic bending stress of this section. It is not an allowable stress.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Compute sigma = M c / I for the teaching section.", "Name c as half the depth.", "Refuse a code or a failure claim."])],
      ["previous", "Required previous knowledge", p("Lesson 02. Bending stress from Course 05.")],
      ["intuition", "Intuition", p("A stress needs a section. The moment alone does not say whether the material is troubled. The section used here is a teaching rectangle stand-in: depth 0.3 m and I = 0.0002 m^4.")],
      ["technical", "Mathematical derivation", pre("sigma = M c / I") + p("c is 0.15 m. M is 96000 N m. I is 0.0002 m^4. sigma = 96000 times 0.15 / 0.0002 = 72e6 Pa = 72 MPa.")],
      ["engineering", "Engineering and computational application", p("The manuscript may say 'elastic bending stress about 72 MPa under the stated moment'. It may not say 'the beam passes' or 'the stress is allowable'. No material limit was supplied.")],
      ["worked", "Worked example", p("96000 times 0.15 is 14400. 14400 / 0.0002 is 72,000,000 Pa. Dividing by 1e6 gives 72 MPa. The section is not Course 05's rectangle unless the same I and depth are stated, which they are, as a teaching pair.")],
      ["python", "Python", p("The Python snapshot key stress_MPa is 72 for the classroom case. Change the load only in the laboratory, not by editing the lesson's worked numbers.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/beam.html\">The laboratory</a> recomputes the stress when the load changes and still withholds an allowable value.")],
      ["practice", "Practice", ol(["Recompute 72 MPa from M, c, and I.", "Write the sentence that is forbidden."])],
      ["verification", "Verification check", numeric("stress_MPa", "What is the classroom bending stress, in MPa?", "0.01", "2") + "\n" + choice("model", "72 MPa establishes which claim?", [["model", "The elastic stress of this teaching section.", "No allowable stress was given."], ["allow", "The section is allowable.", "Allowable was not defined."], ["yield", "The material has yielded.", "No yield stress is in the lesson."]])],
      ["mistakes", "Common mistakes", ul(["Using the full depth as c.", "Comparing 72 MPa with a yield stress that was not stated."])],
      ["viva", "Viva questions", viva("What would you need before calling 72 MPa safe?", "A stated material limit, a section that matches the built beam, and the load case that includes what this model omitted. None of those are in the number alone.")],
      ["research", "Where this skill is used", p("A research stress without a limit state is still a model stress. This course does not import a code table.")],
      ["summary", "Summary", p("72 MPa is M c / I for this teaching section. It is not a decision about failure.")],
      ["next", "Next", p("<a href=\"04-figure.html\">Lesson 04</a> adds the deflection and the figure that must carry units.")],
    ],
  },
  {
    id: "04", file: "04-figure.html", title: "A figure with units and a sign",
    stand: "The downward deflection is 8/525 m. A curve without that sentence is not a figure.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Evaluate the midspan deflection of a uniform simple beam.", "State the sign: downward positive in this teaching note.", "Refuse a plot that hides the unit."])],
      ["previous", "Required previous knowledge", p("Lesson 03. The elastic curve from Course 05. E and I are given here again so the lesson can stand in the manuscript.")],
      ["intuition", "Intuition", p("A picture of a sagging line can be the right shape and still be the wrong magnitude. The caption has to carry the number and the unit.")],
      ["technical", "Mathematical derivation", pre("delta = 5 w L^4 / (384 E I)") + p("E is 210 GPa. I is 0.0002 m^4. w is 12000 N/m. L is 8 m. The value is 8/525 m, about 0.015238 m, downward. Shear deformation is omitted.")],
      ["engineering", "Engineering and computational application", p("The figure in the laboratory draws the teaching beam, the load, and the downward midspan value. It is not a finite-element plot and not a measured profile.")],
      ["worked", "Worked example", p("5 times 12000 times 4096 is 245,760,000. 384 times 210e9 times 0.0002 is 1.6128e10. The quotient is 8/525 m. Report metres, or millimetres with the conversion shown.")],
      ["python", "Python", p("deflection_m in the snapshot is that quotient. The test compares the JavaScript value with the Python value.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/figure.html\">The figure laboratory</a> refuses to treat the curve as labelled until the unit line is on.")],
      ["practice", "Practice", ol(["Quote 8/525 m and the word downward.", "Say what shear deformation would change, without inventing a second number."])],
      ["verification", "Verification check", numeric("deflection_m", "What is the downward midspan deflection, in m?", "1e-6", "6") + "\n" + choice("caption", "A curve of the beam is a figure when it has which addition?", [["caption", "Units, the sign, and the load case.", "The shape alone is not the claim."], ["colour", "A second colour.", "Colour is not a unit."], ["mesh", "A mesh.", "This course does not mesh the beam."]])],
      ["mistakes", "Common mistakes", ul(["Reporting the deflection as upward.", "Calling the curve a finite-element result."])],
      ["viva", "Viva questions", viva("What does 8/525 m not include?", "Self-weight, shear deformation, and any measurement. It is the Euler-Bernoulli value for the stated w, L, E, and I.")],
      ["research", "Where this skill is used", p("A research figure on the hub has a caption and a limit. This figure is only the teaching beam.")],
      ["summary", "Summary", p("Downward 8/525 m, with E, I, and the omitted shear stated.")],
      ["next", "Next", p("<a href=\"05-citation.html\">Lesson 05</a> separates a repository from a paper.")],
    ],
  },
  {
    id: "05", file: "05-citation.html", title: "A repository is not a paper",
    stand: "Cite the calculation you used. Do not invent a journal decision.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Point a reader at the file that computes the beam.", "Separate a commit, a web page, and a journal article.", "Refuse a DOI you have not opened."])],
      ["previous", "Required previous knowledge", p("Lessons 00 to 04. Course 14's distinction between a script and a record.")],
      ["intuition", "Intuition", p("A reader who cannot find the arithmetic cannot check the paragraph. The link is part of the manuscript. The link is not the review.")],
      ["technical", "Mathematical derivation", p("There is no new formula. The citation map is: the hand lines in this lesson, the twin in manuscript.py, and the page that does not run Python. Those are three objects.")],
      ["engineering", "Engineering and computational application", p("You may write: the reactions and the deflection are the closed forms in python/manuscript.py, checked against js/manuscript.js. You may not write that a journal has accepted that file.")],
      ["worked", "Worked example", p("A honest citation of this course is the file path and the teaching inputs. A GitHub address of a different repository is a different object. This lesson does not assign a DOI.")],
      ["python", "Python", p("The run instruction is in <a href=\"../exercises/RUN.md\">exercises/RUN.md</a>. Citing the instruction is not the same as claiming you ran a solver.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/citation.html\">The citation laboratory</a> asks which object you are pointing at.")],
      ["practice", "Practice", ol(["Name the file a reader should open.", "Delete any sentence that invents a DOI or a decision."])],
      ["verification", "Verification check", numeric("modulus_GPa", "What is E for the teaching beam, in GPa?", "1e-9", "0") + "\n" + choice("file", "Which citation matches this course?", [["file", "python/manuscript.py and the stated inputs.", "That is the calculation."], ["doi", "A DOI that was not opened.", "Do not invent one."], ["review", "A reviewer's acceptance.", "No review is recorded here."]])],
      ["mistakes", "Common mistakes", ul(["Writing 'as shown in the literature' with no text.", "Treating the Academy page as a journal article."])],
      ["viva", "Viva questions", viva("What may you cite from this course?", "The closed forms, the inputs, and the file that evaluates them. Not a publication decision.")],
      ["research", "Where this skill is used", p("The research hub cites repository revisions that were read. It does not invent a peer-review outcome.")],
      ["summary", "Summary", p("Cite the file and the inputs. Do not cite a decision that did not happen.")],
      ["next", "Next", p("<a href=\"06-limitations.html\">Lesson 06</a> writes the limitations that have to stay beside the numbers.")],
    ],
  },
  {
    id: "06", file: "06-limitations.html", title: "Limitations that stay in the paragraph",
    stand: "A limitation that is only in a footnote the reader can miss has not been stated.",
    blocks: [
      ["objectives", "Learning objectives", ul(["List the assumptions in the same place as the numbers.", "Separate verification of the arithmetic from validation of the beam.", "Keep self-weight on the omitted list."])],
      ["previous", "Required previous knowledge", p("Lessons 02 to 05.")],
      ["intuition", "Intuition", p("A reader who sees 72 MPa and 8/525 m will use them if you do not say what was left out. The limitation is part of the result, not an apology after it.")],
      ["technical", "Mathematical derivation", p("Verification here is that the JavaScript and the Python agree on the closed forms. Validation would ask whether this beam is the physical one. No physical beam was measured, so validation is not claimed.")],
      ["engineering", "Engineering and computational application", p("State together: simple supports, uniform load, Euler-Bernoulli kinematics, shear omitted, self-weight omitted, no material limit, no code check, browser arithmetic only.")],
      ["worked", "Worked example", p("A complete closing sentence is: these values verify the closed forms for the stated inputs; they do not validate a built beam and they do not clear a code check.")],
      ["python", "Python", p("The test checks the closed forms. A passing test is the verification sentence. It is not the validation sentence.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/limits.html\">The limits laboratory</a> keeps the omitted list visible next to the numbers.")],
      ["practice", "Practice", ol(["Write four omitted effects.", "Say which of them a mesh would still have to state."])],
      ["verification", "Verification check", numeric("depth_m", "What is the teaching depth, in m?", "1e-9", "1") + "\n" + choice("omit", "Where does self-weight belong in the manuscript?", [["omit", "In the list of omitted effects, beside the numbers.", "The reader has to see it with the result."], ["later", "Only in a later course.", "Then this paragraph overclaims."], ["zero", "As a measured zero.", "It was not measured."]])],
      ["mistakes", "Common mistakes", ul(["Hiding the assumptions under a heading the reader skips.", "Calling a matching Python printout a validation."])],
      ["viva", "Viva questions", viva("What is the difference between the test and a measurement?", "The test checks the arithmetic of the closed form. A measurement would observe a beam. This course has the first and not the second.")],
      ["research", "Where this skill is used", p("Hub pages separate what a stored number supports from what it does not. Copy that habit, not the hub's numbers, into this paragraph.")],
      ["summary", "Summary", p("The numbers stay. The omitted list stays next to them. Validation is not claimed.")],
      ["next", "Next", p("<a href=\"07-defence.html\">Lesson 07</a> is the oral defence of one claim.")],
    ],
  },
  {
    id: "07", file: "07-defence.html", title: "Defend one claim without offering publication",
    stand: "You can defend the teaching beam. You cannot leave this page with a submitted paper.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Defend the reaction, the moment, the stress, and the deflection in one speech.", "Say the doubled-load reaction without confusing it with the moment.", "Refuse publication, admission, and a certificate."])],
      ["previous", "Required previous knowledge", p("Lessons 00 to 06.")],
      ["intuition", "Intuition", p("A defence is the same calculation, said aloud, with the door you will not walk through. The door here is publication.")],
      ["technical", "Mathematical derivation", p("If the load doubles and the span stays 8 m, each reaction doubles. 2 times 48000 N is 96000 N. That 96000 N is not the 96000 N m moment. The units keep them apart.")],
      ["engineering", "Engineering and computational application", p("The oral asks for the four classroom values, the omitted self-weight, and the sentence that publication is not offered. A mark under academy-course-15 records the button. It does not record a review.")],
      ["worked", "Worked example", p("Classroom case: 48000 N, 96000 N m, 72 MPa, 8/525 m downward. Doubled load: 96000 N each reaction, moment 192000 N m. Still no allowable stress.")],
      ["python", "Python", p("The doubled reaction is doubled_reaction_N in the snapshot of the classroom load. The laboratory can set another load directly.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/defence.html\">The defence laboratory</a> doubles the load and keeps the publication sentence on the readout.")],
      ["practice", "Practice", ol(["Say the four values with units.", "Say what you will not claim."])],
      ["verification", "Verification check", numeric("doubled_reaction_N", "If the classroom load doubles, what is one reaction, in N?", "0.1", "0") + "\n" + explain("80", "The teaching beam gives 48000 N, 96000 N m, 72 MPa, and 8/525 m downward. Self-weight is omitted. The page does not submit a paper.") + "\n" + choice("none", "Finishing Course 15 establishes which outcome?", [["none", "You can defend this teaching beam. Publication is not offered.", "The course stops at the defence."], ["paper", "A journal submission.", "No submission is made."], ["degree", "A degree or a certificate.", "The mark is local and is not a certificate."]])],
      ["mistakes", "Common mistakes", ul(["Calling 96000 N the moment.", "Treating the mark button as acceptance."])],
      ["viva", "Viva questions", viva("What does the mark record?", "That the button was pressed in this browser under academy-course-15. It is not a grade, not a certificate, and not a publication.")],
      ["research", "Where this skill is used", p("Pathway 12, Course 16, reads the public studies with the same habit: a number, a boundary, and a closed door. It does not publish them.")],
      ["summary", "Summary", p("Defend the beam. Leave publication closed.")],
      ["next", "Next", p("This is the last lesson. <a href=\"../index.html\">Return to the course</a>. Pathway 11 is partly open. Publication is not offered.")],
    ],
  },
];

const labs15 = [
  { id: "beam", file: "beam.html", title: "Manuscript beam", stand: "Reactions, moment, stress, and deflection for a load you set.", controls: `        <label>Uniform load, N/m<input id="load" type="number" min="1000" max="30000" step="500" value="12000"></label>
        <label>Span, m<input id="span" type="number" min="2" max="16" step="0.5" value="8"></label>` },
  { id: "figure", file: "figure.html", title: "Figure and caption", stand: "The curve is a figure only when the unit line is shown.", controls: `        <label><input id="units" type="checkbox"> Show the unit line</label>` },
  { id: "citation", file: "citation.html", title: "What the citation points at", stand: "Choose the object. The readout says whether it is this calculation.", controls: `        <label>Object<select id="object"><option value="file">python/manuscript.py</option><option value="doi">An unopened DOI</option><option value="review">A review decision</option></select></label>` },
  { id: "defence", file: "defence.html", title: "Doubled load", stand: "Double the classroom load and keep the units apart.", controls: `        <label><input id="double" type="checkbox"> Double the classroom load</label>` },
];

const course16 = {
  short: "Course 16",
  title: "Advanced Research Specialisations",
  lead: "Read every named specialisation against its classroom course and its research record. The studies are not rerun.",
  key: "academy-course-16",
  calc: "specialisation.js",
  folder: "courses/16-research-specialisations",
  disclaimer: "This page does not run Python, CalculiX, OpenSees, or pymoo. Stored marks are copied from the Academy pages. A mark is not a certificate.",
  opening: "The specialisations named on pathway 12 already have classroom courses: seismic analysis in Course 09, shells in Course 10, materials in Course 11, optimisation in Course 12, and carbon in Course 13. Pavement carbon is a research record, not a course. This course teaches the boundary of each one.",
  pathway: "Pathway 12 is partly open. Course 16 is the published reading. No study is rerun.",
  outcomes: [
    "Name the classroom course and the research record as different objects.",
    "Quote the ShellBench whole-building median as 5.7 percent to one decimal, from the stored 0.0566346, and refuse a life-cycle claim.",
    "State that the return map is not the structural fuse and that a non-dominated set is not the global Pareto front.",
    "Leave shake-table tests and pavement field measurements at zero because none were opened.",
  ],
};

const lessons16 = [
  {
    id: "00", file: "00-specialisation.html", title: "What a specialisation is",
    stand: "A specialisation is a question with the door that is still closed written down.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Separate a course from a repository.", "Count the seven hub studies without adding an eighth.", "Refuse a finished-specialist claim."])],
      ["previous", "Required previous knowledge", p("Courses 09 to 15. You can say what a teaching model does not establish.")],
      ["intuition", "Intuition", p("The earlier courses taught the words. The repositories did particular studies. Pathway 12 is the habit of not mixing those two.")],
      ["technical", "Mathematical derivation", p("There is no new governing equation. The count used here is the seven studies on the research hub. That count is a list, not a proof.")],
      ["engineering", "Engineering and computational application", p("Five classroom courses are named: 09, 10, 11, 12, and 13. Pavement stays a research record. Course 15 taught the manuscript habit and did not publish.")],
      ["worked", "Worked example", p("A closed door for this path is: no shake-table test was opened, and no pavement field measurement was opened. Both counts are zero in this course.")],
      ["python", "Python", p("<a href=\"../python/specialisation.py\">specialisation.py</a> only reprints stored marks. It does not call a solver.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/boundary.html\">The boundary laboratory</a> pairs a sentence with the record that does not support it.")],
      ["practice", "Practice", ol(["Name one course and one repository that must not be called the same calculation.", "Write one closed door."])],
      ["verification", "Verification check", numeric("hub_studies", "How many studies are on the research hub?", "1e-9", "0") + "\n" + choice("split", "A specialisation on this path is which pair?", [["split", "A classroom course and a separate research record.", "They are not the same calculation."], ["same", "The course rerun of the repository.", "This page does not rerun a repository."], ["done", "A finished professional licence.", "No licence is offered."]])],
      ["mistakes", "Common mistakes", ul(["Adding a study that is not on the hub.", "Calling Course 09 the diaphragm repository."])],
      ["viva", "Viva questions", viva("How many hub studies does this course add?", "None. The seven stay the seven. This course only reads their boundaries.")],
      ["research", "Where this skill is used", p("The hub pages remain the inspected records. This course links them and does not replace them.")],
      ["summary", "Summary", p("Five courses, one pavement record, seven hub studies, and doors that stay closed.")],
      ["next", "Next", p("<a href=\"01-seismic.html\">Lesson 01</a> is the seismic boundary. Pathway 12 is partly open. The studies are not rerun.")],
    ],
  },
  {
    id: "01", file: "01-seismic.html", title: "Seismic models, without a shake table",
    stand: "Course 09 teaches an oscillator. The diaphragm and diagrid studies are not that oscillator.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Point seismic classroom work at Course 09.", "Leave the diaphragm and diagrid repositories as separate records.", "Keep the shake-table count at zero."])],
      ["previous", "Required previous knowledge", p("Course 09. The hub pages for diaphragm-rom-seismic and diagrid-seismic-opt.")],
      ["intuition", "Intuition", p("A teaching pulse and a recorded earthquake are different objects. A frame model and a shake table are different objects.")],
      ["technical", "Mathematical derivation", p("This lesson adds no equation of motion. Course 09 already has the oscillator. The count of shake-table tests opened for this course is zero.")],
      ["engineering", "Engineering and computational application", p("You may say Course 09 teaches the oscillator, modes, a spectrum, and a small history. You may not say that history is the diaphragm matrix or the diagrid campaign.")],
      ["worked", "Worked example", p("Closed door: no shake-table test was opened. The hub says the diagrid excitation is synthetic. This page does not replace that sentence.")],
      ["python", "Python", p("specialisation.py does not import OpenSeesPy. A missing import is the point.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/closed.html\">The closed-door laboratory</a> keeps the shake-table line visible.")],
      ["practice", "Practice", ol(["Name the course.", "Name the two repositories you will not rerun."])],
      ["verification", "Verification check", numeric("shake_table_tests", "How many shake-table tests were opened in this course?", "1e-9", "0") + "\n" + choice("course", "Which page teaches the classroom oscillator?", [["course", "Course 09.", "The repositories are not that course."], ["diaphragm", "The diaphragm repository, as if it were the lesson.", "That repository is a separate study."], ["table", "A shake-table report.", "None was opened."]])],
      ["mistakes", "Common mistakes", ul(["Calling a teaching pulse a ground-motion record.", "Importing a shake-table result that is not in the hub."])],
      ["viva", "Viva questions", viva("What stays closed in the seismic specialisation?", "A design-code check, a multi-record campaign, a fibre-section building, and a shake-table test. Course 09 already says the first three. This lesson adds that the fourth was not opened.")],
      ["research", "Where this skill is used", p("<a href=\"../../../research/diaphragm-rom-seismic/index.html\">Diaphragm</a> and <a href=\"../../../research/diagrid-seismic-opt/index.html\">diagrid</a> stay the records.")],
      ["summary", "Summary", p("Course 09 is the classroom. The studies stay studies. Shake-table count is zero.")],
      ["next", "Next", p("<a href=\"02-shells.html\">Lesson 02</a> is the shell boundary.")],
    ],
  },
  {
    id: "02", file: "02-shells.html", title: "Shells, form-finding, and what was not analysed",
    stand: "Course 10 is an educational shell. It is not ShellForm and not the ribs study.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Keep Course 10 apart from ShellForm and the ribs repository.", "Refuse a measured shell capacity.", "Leave buckling factors in the repositories that computed them."])],
      ["previous", "Required previous knowledge", p("Course 10. The hub pages for ShellForm and ribs versus thickness.")],
      ["intuition", "Intuition", p("A teaching surface can be the right shape for a lesson and the wrong object for a stability claim.")],
      ["technical", "Mathematical derivation", p("No new shell equation is derived here. Course 10 already states the teaching formulas and marks the plate and sphere expressions for a primary text. This lesson does not reopen that text.")],
      ["engineering", "Engineering and computational application", p("You may send a reader to Course 10 for the educational network and the educational shell. You may send them to the hub for ShellForm and the ribs comparison. You may not merge the three into one capacity.")],
      ["worked", "Worked example", p("A forbidden sentence is: Course 10 reproduced the ribs factors. Those factors stay in the ribs repository. This page does not copy them.")],
      ["python", "Python", p("There is no shell solver in this course. Do not point the manuscript beam at a shell element.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/boundary.html\">The boundary laboratory</a> rejects a shell-capacity claim.")],
      ["practice", "Practice", ol(["Write the three objects on three lines.", "Cross out any measured capacity."])],
      ["verification", "Verification check", numeric("field_measurements", "How many field measurements does this shells lesson add?", "1e-9", "0") + "\n" + choice("ten", "Course 10 is which object?", [["ten", "An educational shell course.", "It is not ShellForm."], ["form", "The ShellForm campaign.", "That campaign stays in its repository."], ["test", "A measured shell capacity.", "No such test was opened."]])],
      ["mistakes", "Common mistakes", ul(["Calling the educational shell ShellForm.", "Quoting a ribs factor from memory instead of the repository."])],
      ["viva", "Viva questions", viva("What would a measured shell capacity require that this page does not have?", "A physical specimen, a stated imperfection, and a test record. None of those are in Course 10 or in this lesson.")],
      ["research", "Where this skill is used", p("<a href=\"../../../research/shellform/index.html\">ShellForm</a> and <a href=\"../../../research/ribs-versus-thickness/index.html\">ribs</a> are the records.")],
      ["summary", "Summary", p("Three objects, kept apart. No new capacity.")],
      ["next", "Next", p("<a href=\"03-materials.html\">Lesson 03</a> keeps the return map off the fuse.")],
    ],
  },
  {
    id: "03", file: "03-materials.html", title: "The return map is not the fuse",
    stand: "Course 11 teaches an educational return map. The diagrid frame does not call that map.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Separate Course 11 from the diagrid fuse.", "State that the frame does not call the one-dimensional update.", "Refuse a validated alloy."])],
      ["previous", "Required previous knowledge", p("Course 11. The NiTi hub page.")],
      ["intuition", "Intuition", p("A material law and a structural element can share a metal's name and still be different calculations.")],
      ["technical", "Mathematical derivation", p("This lesson does not re-derive the return map. Course 11 did that as an educational model. The structural claim that is refused is: the diagrid fuse integrates that map. The published record says the frame does not.")],
      ["engineering", "Engineering and computational application", p("Identification on the hub is synthetic. This course does not refit it and does not open a coupon test.")],
      ["worked", "Worked example", p("A correct sentence is: Course 11 is an educational reimplementation; the diagrid frame does not call that update; no coupon test was opened here.")],
      ["python", "Python", p("Do not import a material solver. The snapshot has no stress-strain curve.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/boundary.html\">The boundary laboratory</a> flags a fuse claim.")],
      ["practice", "Practice", ol(["Write the two objects.", "Say what synthetic identification is not."])],
      ["verification", "Verification check", numeric("field_measurements", "How many coupon tests does this lesson open?", "1e-9", "0") + "\n" + choice("map", "The diagrid fuse is which object?", [["map", "Not the Course 11 return map.", "The frame does not call that update."], ["same", "The same function as Course 11.", "That erases the boundary."], ["coupon", "A coupon test.", "None was opened."]])],
      ["mistakes", "Common mistakes", ul(["Saying the fuse is the return map because both mention NiTi.", "Treating a synthetic fit as a material certificate."])],
      ["viva", "Viva questions", viva("What would you need before calling the return map the fuse?", "The frame source calling that update, and a separate argument that the call is the element. The record says the frame does not call it.")],
      ["research", "Where this skill is used", p("<a href=\"../../../research/niti-constitutive/index.html\">NiTi</a> stays inside the diagrid repository as its own record.")],
      ["summary", "Summary", p("Educational map, structural fuse, and no coupon test. Three lines.")],
      ["next", "Next", p("<a href=\"04-optimisation.html\">Lesson 04</a> is the optimisation boundary.")],
    ],
  },
  {
    id: "04", file: "04-optimisation.html", title: "A non-dominated set is not the global front",
    stand: "Course 12 teaches a classroom search. The diagrid campaign is not that search.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Keep Course 12 apart from the diagrid NSGA-II run.", "Say that a non-dominated set of a finite run is not proof of the global front.", "State that this page does not run pymoo."])],
      ["previous", "Required previous knowledge", p("Course 12. The diagrid hub page.")],
      ["intuition", "Intuition", p("A search returns what its run found. The set can be non-dominated inside that run and still miss a better design outside it.")],
      ["technical", "Mathematical derivation", p("No new optimiser is written. The logical claim is only: finite non-domination is not global optimality. This page does not count the diagrid population again.")],
      ["engineering", "Engineering and computational application", p("Course 12 can propose a classroom design and check it on the original model. The diagrid study uses its own surrogate and its own search. This course does not rerun either.")],
      ["worked", "Worked example", p("A forbidden sentence is: the Course 12 laboratory is the 80-design campaign. The laboratory does not run pymoo. The campaign lives in the repository.")],
      ["python", "Python", p("specialisation.py does not import pymoo. On a machine without pymoo, Course 12's own project can fail to import. That failure is not repaired here.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/boundary.html\">The boundary laboratory</a> rejects a global-front claim.")],
      ["practice", "Practice", ol(["Write what a finite non-dominated set does establish.", "Name the repository you will not rerun."])],
      ["verification", "Verification check", numeric("named_courses", "How many earlier classroom courses does pathway 12 name before pavement?", "1e-9", "0") + "\n" + choice("finite", "A non-dominated set from one run is which object?", [["finite", "The designs that run found.", "It is not a proof of the global front."], ["global", "The global Pareto front.", "A finite run does not prove that."], ["course", "The Course 12 page, rerun as the diagrid.", "The page does not run that search."]])],
      ["mistakes", "Common mistakes", ul(["Calling every non-dominated plot the global front.", "Saying the browser ran pymoo."])],
      ["viva", "Viva questions", viva("What would global optimality require that one run does not supply?", "An argument that covers the design space, not only the points that were evaluated. This course does not supply that argument for the diagrid.")],
      ["research", "Where this skill is used", p("The diagrid hub page is the place for that campaign's own limits.")],
      ["summary", "Summary", p("Classroom search, repository search, and no global-front claim.")],
      ["next", "Next", p("<a href=\"05-carbon.html\">Lesson 05</a> quotes the stored ShellBench marks without recomputing them.")],
    ],
  },
  {
    id: "05", file: "05-carbon.html", title: "The stored carbon count, with its boundary",
    stand: "5.7 percent is 0.0566346 written to one decimal. It is an A1-A3 screening median, not a life-cycle total.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Convert the stored whole-building fraction to one decimal percent.", "Quote 32 of 33 and the floor median beside it.", "Refuse a life-cycle or a seismic-safety claim."])],
      ["previous", "Required previous knowledge", p("Course 13. The ShellBench sentences already on the Academy homepage and the hub.")],
      ["intuition", "Intuition", p("A reader who hears 5.7 percent will extend it unless you keep the boundary in the same breath.")],
      ["technical", "Mathematical derivation", p("The stored whole-building median fraction is 0.0566346. One decimal percent is round(0.0566346 times 1000) / 10 = 5.7. The floor fraction 0.143377 becomes 14.3 by the same rule. This is rounding, not a new inventory.")],
      ["engineering", "Engineering and computational application", p("In 32 of 33 buildings the shell floor is lighter on that A1-A3 screening boundary. One building is not. The Count chapter reads these stored marks. This course also only reads them.")],
      ["worked", "Worked example", p("Say: median whole-building reduction 5.7 percent, from 0.0566346; floor median 14.3 percent, from 0.143377; 32 of 33 lighter; A1-A3 screening; not a life-cycle total; not a seismic-safety claim.")],
      ["python", "Python", p("specialisation.py applies the one-decimal rounding to the stored fractions. It does not open the ShellBench result files again.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/count.html\">The count laboratory</a> shows both stored fractions and the one-decimal percents.")],
      ["practice", "Practice", ol(["Round both stored fractions.", "Add the boundary sentence."])],
      ["verification", "Verification check", numeric("whole_percent", "What is the whole-building median, in percent to one decimal?", "0.05", "1") + "\n" + choice("a1", "The 5.7 percent figure is which claim?", [["a1", "An A1-A3 screening median, not a life-cycle total.", "The boundary is part of the number."], ["lca", "A whole-life carbon total.", "The boundary is narrower than that."], ["safe", "A seismic-safety result.", "The count is not a safety claim."]])],
      ["mistakes", "Common mistakes", ul(["Recomputing the count and calling the new number the published median.", "Dropping 32 of 33."])],
      ["viva", "Viva questions", viva("Why is 5.7 not the same object as a life-cycle total?", "It is one decimal of a stored A1-A3 screening median. Use, end of life, and other stages are outside that boundary.")],
      ["research", "Where this skill is used", p("<a href=\"../../../research/shellbench/index.html\">ShellBench</a> is the record. Course 13 is a different classroom inventory.")],
      ["summary", "Summary", p("5.7 percent, 14.3 percent, 32 of 33, A1-A3, not a life-cycle total.")],
      ["next", "Next", p("<a href=\"06-pavement.html\">Lesson 06</a> leaves the pavement as a model, not a field measurement.")],
    ],
  },
  {
    id: "06", file: "06-pavement.html", title: "A pavement model is not a pavement that was built",
    stand: "The pavement record annualises carbon by a predicted life. No field measurement was opened.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Keep the pavement repository apart from Courses 09 to 13.", "Say that a predicted life is not a measured life.", "Leave the field-measurement count at zero."])],
      ["previous", "Required previous knowledge", p("Lesson 05. The pavement hub page.")],
      ["intuition", "Intuition", p("Service life and annual carbon answer different questions. A model that produces both is still a model until someone measures the road.")],
      ["technical", "Mathematical derivation", p("This lesson does not recompute a pavement life or a carbon factor. The only number it adds is the count of field measurements opened here, which is zero.")],
      ["engineering", "Engineering and computational application", p("There is no Course 17 for pavements. The research hub page is the record. Course 13's classroom inventory is not that pavement file.")],
      ["worked", "Worked example", p("A correct sentence is: the pavement study predicts a life and annualises an inventory by that life; this course opened no field measurement and does not restate the repository's figures.")],
      ["python", "Python", p("The snapshot key field_measurements is 0. There is no pavement solver in the file.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/closed.html\">The closed-door laboratory</a> includes the missing field measurement.")],
      ["practice", "Practice", ol(["Say which course does not exist for this topic.", "Say what a predicted life is not."])],
      ["verification", "Verification check", numeric("field_measurements", "How many pavement field measurements were opened?", "1e-9", "0") + "\n" + choice("hub", "Where is the pavement record taught on this site?", [["hub", "On the research hub, not as its own course.", "There is no pavement course."], ["13", "As if Course 13 were that file.", "Course 13 is a classroom inventory."], ["road", "As a road that was built and measured.", "No measurement was opened."]])],
      ["mistakes", "Common mistakes", ul(["Inventing a course number for pavements.", "Copying a carbon factor that this page did not open."])],
      ["viva", "Viva questions", viva("What would change the zero?", "Opening a field record and saying what it measured. Until that happens the count stays zero.")],
      ["research", "Where this skill is used", p("<a href=\"../../../research/pavement-carbon/index.html\">Pavement</a> remains the dossier.")],
      ["summary", "Summary", p("Predicted life, no field measurement, no extra course.")],
      ["next", "Next", p("<a href=\"07-next.html\">Lesson 07</a> asks what a next study would have to add.")],
    ],
  },
  {
    id: "07", file: "07-next.html", title: "The next study, with the door still named",
    stand: "Choose a next calculation only after you name what the present record does not establish.",
    blocks: [
      ["objectives", "Learning objectives", ul(["Name the closed door before the next study.", "Keep five classroom courses and one pavement record in their places.", "Refuse a certificate of specialisation."])],
      ["previous", "Required previous knowledge", p("Lessons 00 to 06 and Course 15.")],
      ["intuition", "Intuition", p("A next study is a new question. It is not a badge for having read the old ones.")],
      ["technical", "Mathematical derivation", p("No new campaign is formulated here. The numeric check is only the count of named classroom courses, which is 5.")],
      ["engineering", "Engineering and computational application", p("A defensible next step names one repository, one missing comparison, and the course that already teaches the classroom form. It does not promise publication or a finished specialisation.")],
      ["worked", "Worked example", p("Example, not a new result: a next seismic note could ask which ground-motion suite the diaphragm record does not include. That question is not itself the suite. This page does not run it.")],
      ["python", "Python", p("Nothing in specialisation.py launches a study. The run command only prints stored marks.")],
      ["experiment", "Interactive experiment", p("<a href=\"../labs/next.html\">The next-study laboratory</a> asks for the closed door before it accepts a direction.")],
      ["practice", "Practice", ol(["Write one closed door from lessons 01 to 06.", "Name the course or the hub page a reader should open first."])],
      ["verification", "Verification check", numeric("named_courses", "How many classroom courses does this pathway name, excluding the pavement record?", "1e-9", "0") + "\n" + explain("80", "The next study has to name a closed door, such as no shake-table test or no life-cycle boundary. Pathway 12 is partly open. Reading Course 16 does not rerun a study and does not publish a paper.") + "\n" + choice("open", "Finishing Course 16 establishes which claim?", [["open", "You can name the boundary of each study. Pathway 12 is partly open.", "No licence is offered, and the studies are not rerun."], ["licence", "A professional specialisation.", "No licence is offered."], ["rerun", "That the repositories were rerun.", "They were not."]])],
      ["mistakes", "Common mistakes", ul(["Starting the next run before naming the closed door.", "Treating the mark button as a finished specialisation."])],
      ["viva", "Viva questions", viva("What does academy-course-16 record?", "A mark in this browser. It is not a grade, not a certificate, and not evidence that a repository was rerun.")],
      ["research", "Where this skill is used", p("Use the hub when you need the audited revision. Use the courses when you need the classroom form. Do not swap them.")],
      ["summary", "Summary", p("The specialisations stay open. The boundaries are now written down.")],
      ["next", "Next", p("This is the last lesson. Pathway 12 is partly open. <a href=\"../index.html\">Return to the course</a>.")],
    ],
  },
];

const labs16 = [
  { id: "count", file: "count.html", title: "Stored carbon marks", stand: "Read the stored fractions. Do not recompute the inventory.", controls: `        <label>Which stored mark<select id="which"><option value="whole">Whole building, 0.0566346</option><option value="floor">Floor, 0.143377</option></select></label>` },
  { id: "boundary", file: "boundary.html", title: "Claim and boundary", stand: "A sentence either fits the record or it crosses a closed door.", controls: `        <label>Claim<select id="claim"><option value="shellform">Course 10 is ShellForm.</option><option value="fuse">The return map is the diagrid fuse.</option><option value="global">The non-dominated set is the global front.</option><option value="lca">5.7 percent is a life-cycle total.</option><option value="road">The pavement file is a measured road.</option></select></label>` },
  { id: "closed", file: "closed.html", title: "Closed doors", stand: "The zeros stay visible.", controls: `        <label><input id="table" type="checkbox" checked disabled> Shake-table tests opened: 0</label>
        <label><input id="field" type="checkbox" checked disabled> Field measurements opened: 0</label>` },
  { id: "next", file: "next.html", title: "Where to read next", stand: "Match the word to the classroom course or to the hub.", controls: `        <label>Word<select id="word"><option value="oscillator">Oscillator</option><option value="shell">Educational shell</option><option value="map">Return map</option><option value="search">Classroom search</option><option value="inventory">Classroom inventory</option><option value="pavement">Pavement record</option></select></label>` },
];

function emitCourse(course, lessons, labs, files) {
  const base = course.folder;
  write(`${base}/css/course.css`, css);
  write(`${base}/js/course.js`, courseJs(course.calc, course.key));
  write(`${base}/js/${course.calc}`, files.calcJs);
  write(`${base}/js/labs.js`, files.labsJs);
  write(`${base}/python/${files.pyName}`, files.calcPy);
  write(`${base}/exercises/RUN.md`, files.runMd);
  write(`${base}/index.html`, indexPage(course, lessons, labs));
  write(`${base}/assessment.html`, sidePage(course, "Assessment", "The mark is a browser record. It is not a review.", `<p>${course.disclaimer}</p><p>The oral defence is the prose in the last lesson. A numerical check matches the closed form or the stored mark named on that page.</p>`));
  write(`${base}/applications.html`, sidePage(course, "Where this is used", "These pages do not rerun a research repository.", `<p>${course.opening}</p><p><a href="../../research.html">Research hub</a></p>`));
  for (const lesson of lessons) write(`${base}/lessons/${lesson.file}`, lessonPage(course, lessons, lesson));
  for (const lab of labs) write(`${base}/labs/${lab.file}`, labPage(course, lab));
}

const labsJs15 = `/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { deflectionM, momentNm, reactionN, stressPa } from "./manuscript.js";
import { mountLaboratory } from "../../../src/learn/laboratory.js";

const lab = document.body.dataset.lab;
const plot = document.getElementById("plot");
const readout = document.getElementById("readout");

function numberValue(id, fallback) {
  const node = document.querySelector(id);
  if (!node) return fallback;
  const value = Number(node.value);
  return Number.isFinite(value) ? value : fallback;
}

function drawBeam(load, span) {
  const reaction = reactionN(load, span);
  const moment = momentNm(load, span);
  const stress = stressPa(load, span) / 1e6;
  const deflection = deflectionM(load, span);
  plot.innerHTML = '<line x1="80" y1="120" x2="560" y2="150" stroke="#ecebe8" stroke-width="4"/><text x="80" y="40" fill="#ecebe8">Teaching beam</text>';
  readout.textContent = [
    "Load " + load + " N/m, span " + span + " m.",
    "Each reaction " + reaction.toFixed(1) + " N.",
    "Midspan sagging moment " + moment.toFixed(1) + " N m.",
    "Bending stress " + stress.toFixed(2) + " MPa. No allowable stress is stated.",
    "Downward deflection " + deflection.toFixed(6) + " m.",
    "Self-weight is omitted. This is not a measured beam and not a publication.",
  ].join(" ");
}

function render() {
  if (lab === "beam") {
    drawBeam(numberValue("#load", 12000), numberValue("#span", 8));
  } else if (lab === "figure") {
    const on = document.querySelector("#units").checked;
    drawBeam(12000, 8);
    readout.textContent = on
      ? "The unit line is on. Downward deflection is 8/525 m for the classroom case. The curve is a teaching figure."
      : "The unit line is off. The curve is not yet a figure.";
  } else if (lab === "citation") {
    const object = document.querySelector("#object").value;
    const text = {
      file: "python/manuscript.py is the calculation, with the stated inputs.",
      doi: "An unopened DOI is not a citation you may invent.",
      review: "No review decision is recorded in this course.",
    };
    plot.innerHTML = "";
    readout.textContent = text[object];
  } else if (lab === "defence") {
    const doubled = document.querySelector("#double").checked;
    drawBeam(doubled ? 24000 : 12000, 8);
    readout.textContent += doubled
      ? " The load is doubled. 96000 N is a reaction, not the classroom moment."
      : " Classroom load. Publication is not offered.";
  }
}

document.querySelectorAll("input, select").forEach((field) => {
  field.addEventListener("input", render);
  field.addEventListener("change", render);
});
render();
if (typeof document !== "undefined") mountLaboratory(document);
`;

const labsJs16 = `/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { FLOOR_FRACTION, WHOLE_BUILDING_FRACTION, oneDecimalPercent } from "./specialisation.js";
import { mountLaboratory } from "../../../src/learn/laboratory.js";

const lab = document.body.dataset.lab;
const plot = document.getElementById("plot");
const readout = document.getElementById("readout");

function render() {
  plot.innerHTML = "";
  if (lab === "count") {
    const which = document.querySelector("#which").value;
    const fraction = which === "floor" ? FLOOR_FRACTION : WHOLE_BUILDING_FRACTION;
    const name = which === "floor" ? "Floor median" : "Whole-building median";
    readout.textContent = name + " stored fraction " + fraction + " is " + oneDecimalPercent(fraction).toFixed(1) + " percent to one decimal. A1-A3 screening. Not a life-cycle total. Not recomputed here. 32 of 33 buildings are lighter on the whole-building mark.";
  } else if (lab === "boundary") {
    const claim = document.querySelector("#claim").value;
    const text = {
      shellform: "Course 10 is an educational shell. It is not ShellForm.",
      fuse: "The diagrid frame does not call the Course 11 return map.",
      global: "A non-dominated set from one run is not the global Pareto front.",
      lca: "5.7 percent is one decimal of a stored A1-A3 median, not a life-cycle total.",
      road: "The pavement file is a model. No field measurement was opened.",
    };
    readout.textContent = text[claim];
  } else if (lab === "closed") {
    readout.textContent = "Shake-table tests opened: 0. Field measurements opened: 0. Those zeros are the closed doors, not a claim that the studies found zero effect.";
  } else if (lab === "next") {
    const word = document.querySelector("#word").value;
    const text = {
      oscillator: "Read Course 09. The diaphragm and diagrid repositories are separate.",
      shell: "Read Course 10. ShellForm and the ribs study stay on the hub.",
      map: "Read Course 11. The return map is not the fuse.",
      search: "Read Course 12. The page does not run pymoo.",
      inventory: "Read Course 13. It is not the ShellBench count.",
      pavement: "Read the pavement hub page. There is no pavement course.",
    };
    readout.textContent = text[word];
  }
}

document.querySelectorAll("input, select").forEach((field) => {
  field.addEventListener("input", render);
  field.addEventListener("change", render);
});
render();
if (typeof document !== "undefined") mountLaboratory(document);
`;

emitCourse(course15, lessons15, labs15, {
  calcJs: manuscriptJs,
  calcPy: manuscriptPy,
  pyName: "manuscript.py",
  labsJs: labsJs15,
  runMd: `# Run the manuscript beam

From this course folder:

\`\`\`
python -I python/manuscript.py
\`\`\`

The command prints the classroom reaction, moment, stress, and deflection. The browser does not run it. The beam is a teaching model. Self-weight is omitted. Publication is not offered.
`,
});

emitCourse(course16, lessons16, labs16, {
  calcJs: specialJs,
  calcPy: specialPy,
  pyName: "specialisation.py",
  labsJs: labsJs16,
  runMd: `# Read the stored marks

From this course folder:

\`\`\`
python -I python/specialisation.py
\`\`\`

The command reprints stored ShellBench fractions as one-decimal percents. It does not recompute an inventory and it does not run a solver.
`,
});

write("src/learn/bank-15.js", bankFile("../../courses/15-scientific-research-publication/js/manuscript.js", [
  { id: "00", primary: `numeric("What is the classroom span, in m?", "The teaching beam.", "8 m.", "A span is not a journal.", () => values().span_m, 1e-9, 0, "m")`, follow: `choice("A research question on this course must name which object?", "Name the beam.", "The teaching beam.", "A journal decision.", "A novelty slogan.", "object", [opt("object", "The teaching beam.", "The object is stated."), opt("journal", "No journal is involved.", "Publication is not offered."), opt("novel", "Novelty is not a span.", "Name the beam.")])` },
  { id: "01", primary: `numeric("What is one vertical reaction, in N?", "w L / 2.", "48000 N.", "A unit is required.", () => values().reaction_N, 0.1, 0, "N")`, follow: `choice("Which sentence is evidence?", "Unit and method.", "48000 N from w L / 2.", "About 48000.", "The beam is safe.", "unit", [opt("unit", "The unit and the method are present.", "That is the claim."), opt("bare", "A bare number is not a unit.", "Keep the newton."), opt("safe", "Safety was not calculated.", "No allowable load is stated.")])` },
  { id: "02", primary: `numeric("What is the midspan moment, in N m?", "w L^2 / 8.", "96000 N m.", "Do not drop the metre.", () => values().moment_Nm, 0.1, 0, "N m")`, follow: `choice("The moment formula is which statement?", "Equilibrium only.", "Equilibrium of this beam.", "A measurement.", "A code capacity.", "statics", [opt("statics", "No material has entered.", "It is statics."), opt("test", "Nothing was measured.", "Keep it as a model."), opt("code", "No code check is present.", "Do not add one.")])` },
  { id: "03", primary: `numeric("What is the bending stress, in MPa?", "M c / I.", "72 MPa.", "Not an allowable stress.", () => values().stress_MPa, 0.01, 2, "MPa")`, follow: `choice("72 MPa establishes which claim?", "The teaching section only.", "Elastic stress of this section.", "An allowable stress.", "Yield.", "model", [opt("model", "No limit stress was given.", "Stop at the model."), opt("allow", "Allowable was not defined.", "Do not invent it."), opt("yield", "No yield stress is stated.", "Do not claim yield.")])` },
  { id: "04", primary: `numeric("What is the downward deflection, in m?", "5 w L^4 / (384 E I).", "8/525 m.", "Shear is omitted.", () => values().deflection_m, 1e-6, 6, "m")`, follow: `choice("When is the curve a figure?", "Units and sign.", "When the unit, sign, and load are stated.", "When a second colour is added.", "When a mesh is drawn.", "caption", [opt("caption", "The caption carries the claim.", "Colour is not a unit."), opt("colour", "Colour does not state metres.", "Add the unit."), opt("mesh", "This course does not mesh the beam.", "Stay with the closed form.")])` },
  { id: "05", primary: `numeric("What is E, in GPa?", "The teaching modulus.", "210 GPa.", "Not a DOI.", () => values().modulus_GPa, 1e-9, 0, "GPa")`, follow: `choice("Which citation is honest?", "The file you can open.", "python/manuscript.py and the inputs.", "An unopened DOI.", "A review decision.", "file", [opt("file", "That is the calculation.", "Do not invent a DOI."), opt("doi", "No DOI was opened.", "Do not invent one."), opt("review", "No review is recorded.", "Do not invent a decision.")])` },
  { id: "06", primary: `numeric("What is the teaching depth, in m?", "Used only as c = depth / 2.", "0.3 m.", "Self-weight is still omitted.", () => values().depth_m, 1e-9, 1, "m")`, follow: `choice("Where does self-weight belong?", "Beside the numbers.", "In the omitted list beside the result.", "Only in a later course.", "As a measured zero.", "omit", [opt("omit", "The reader must see the omission.", "Keep it with the result."), opt("later", "Then this paragraph overclaims.", "State it here."), opt("zero", "It was not measured.", "Do not call it zero load from a test.")])` },
  { id: "07", primary: `numeric("Doubled classroom load: one reaction, in N?", "The reaction scales with w.", "96000 N.", "Not the moment.", () => values().doubled_reaction_N, 0.1, 0, "N")`, follow: `choice("Finishing the course establishes what?", "A defence, not a submission.", "You can defend this beam. Publication is not offered.", "A journal submission.", "A degree.", "none", [opt("none", "The course stops at the defence.", "No paper is submitted."), opt("paper", "No submission is made.", "Do not claim one."), opt("degree", "The mark is not a certificate.", "It stays in this browser.")])` },
]));

write("src/learn/bank-16.js", bankFile("../../courses/16-research-specialisations/js/specialisation.js", [
  { id: "00", primary: `numeric("How many studies are on the research hub?", "The public index.", "7.", "This course adds none.", () => values().hub_studies, 1e-9, 0, "1")`, follow: `choice("A specialisation here is which pair?", "Course and record.", "A classroom course and a separate research record.", "A rerun of the repository.", "A finished licence.", "split", [opt("split", "They are not the same calculation.", "Keep the pair."), opt("same", "This page does not rerun a repository.", "Do not merge them."), opt("done", "No licence is offered.", "A licence is not this course.")])` },
  { id: "01", primary: `numeric("How many shake-table tests were opened?", "The closed door.", "Zero.", "A teaching pulse is not a table.", () => values().shake_table_tests, 1e-9, 0, "1")`, follow: `choice("Which page teaches the classroom oscillator?", "Course 09.", "Course 09.", "The diaphragm repository as the lesson.", "A shake-table report.", "course", [opt("course", "The repositories are separate.", "Use Course 09 for the oscillator."), opt("diaphragm", "That repository is a study.", "Do not call it the lesson."), opt("table", "None was opened.", "Keep the count at zero.")])` },
  { id: "02", primary: `numeric("How many field measurements does the shells lesson add?", "None were opened.", "Zero.", "Course 10 is not a test.", () => values().field_measurements, 1e-9, 0, "1")`, follow: `choice("Course 10 is which object?", "Educational shell.", "An educational shell course.", "The ShellForm campaign.", "A measured capacity.", "ten", [opt("ten", "It is not ShellForm.", "Keep the names apart."), opt("form", "ShellForm stays in its repository.", "Do not merge them."), opt("test", "No measured capacity was opened.", "Do not invent one.")])` },
  { id: "03", primary: `numeric("How many coupon tests does this lesson open?", "Synthetic identification is not a coupon.", "Zero.", "The fuse is a different object.", () => values().field_measurements, 1e-9, 0, "1")`, follow: `choice("The diagrid fuse is which object?", "Not the return map.", "Not the Course 11 return map.", "The same function as Course 11.", "A coupon test.", "map", [opt("map", "The frame does not call that update.", "Keep the boundary."), opt("same", "That erases the boundary.", "Say they differ."), opt("coupon", "None was opened.", "Do not claim a test.")])` },
  { id: "04", primary: `numeric("How many classroom courses are named before pavement?", "09, 10, 11, 12, and 13.", "5.", "Pavement is not one of them.", () => values().named_courses, 1e-9, 0, "1")`, follow: `choice("A non-dominated set from one run is which object?", "Finite.", "The designs that run found.", "The global Pareto front.", "The Course 12 page rerun as the diagrid.", "finite", [opt("finite", "It is not a global proof.", "Say finite."), opt("global", "A finite run does not prove the global front.", "Do not claim it."), opt("course", "The page does not run pymoo.", "The campaign stays in the repository.")])` },
  { id: "05", primary: `numeric("Whole-building median, in percent to one decimal?", "From the stored 0.0566346.", "5.7.", "Not a life-cycle total.", () => values().whole_percent, 0.05, 1, "percent")`, follow: `choice("The 5.7 percent figure is which claim?", "A1-A3.", "An A1-A3 screening median.", "A whole-life total.", "A seismic-safety result.", "a1", [opt("a1", "The boundary is part of the number.", "Keep A1-A3."), opt("lca", "Use and end of life are outside it.", "Do not widen it."), opt("safe", "The count is not a safety claim.", "Refuse that reading.")])` },
  { id: "06", primary: `numeric("How many pavement field measurements were opened?", "The model is not the road.", "Zero.", "There is no pavement course.", () => values().field_measurements, 1e-9, 0, "1")`, follow: `choice("Where is the pavement record?", "The hub.", "On the research hub, not as its own course.", "As if Course 13 were that file.", "As a measured road.", "hub", [opt("hub", "There is no pavement course.", "Use the hub."), opt("13", "Course 13 is a classroom inventory.", "Do not swap them."), opt("road", "No measurement was opened.", "Keep the zero.")])` },
  { id: "07", primary: `numeric("How many classroom courses does this pathway name, excluding pavement?", "Five.", "5.", "Pavement is a research record.", () => values().named_courses, 1e-9, 0, "1")`, follow: `choice("Finishing Course 16 establishes what?", "Boundaries.", "You can name the boundary of each study. Pathway 12 is partly open.", "A professional licence.", "That the repositories were rerun.", "open", [opt("open", "No licence is offered, and the studies are not rerun.", "The pathway is partly open."), opt("licence", "No licence is offered.", "Do not claim one."), opt("rerun", "The repositories were not rerun.", "Say so.")])` },
]));

console.log("Wrote Courses 15 and 16.");
