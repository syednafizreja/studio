import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/12-engineering-optimisation/js/opt.js";
import { problems } from "../src/learn/bank-12.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/12-engineering-optimisation/", import.meta.url));

const REQUIRED = [
  ["objectives", "Learning objectives"],
  ["previous", "Required previous knowledge"],
  ["intuition", "Intuition"],
  ["technical", "Mathematical derivation"],
  ["engineering", "Engineering and computational application"],
  ["worked", "Worked example"],
  ["python", "Python"],
  ["experiment", "Interactive experiment"],
  ["practice", "Practice"],
  ["verification", "Verification check"],
  ["mistakes", "Common mistakes"],
  ["viva", "Viva questions"],
  ["research", "Where this skill is used"],
  ["summary", "Summary"],
  ["next", "Next"],
];

const VIVA_ON_LESSON = {
  "00": "What is engineering optimisation?",
  "13": "When is grouped cross-validation more appropriate than random cross-validation?",
  "19": "What is the expensive model in the diagrid study?",
  "20": "How would you defend a surrogate-assisted design decision to a structural engineering professor?",
};

function walk(dir) {
  const found = [];
  for (const name of readdirSync(dir)) {
    if (name === ".venv" || name === "__pycache__" || name === ".pytest_cache") continue;
    const full = path.join(dir, name);
    if (statSync(full).isDirectory()) found.push(...walk(full));
    else found.push(full);
  }
  return found;
}

function read(file) {
  return readFileSync(file, "utf8");
}

test("every lesson is present and linked", () => {
  assert.equal(problems.length, 21);
  assert.deepEqual(problems.map((item) => item.lessonId), [
    "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
    "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
  ]);
  for (const id of problems.map((item) => item.lessonId)) {
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /does not run scikit-learn/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-12/);
    for (const [anchor, heading] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${heading}</h2>`), `${id} ${heading}`);
    }
    if (VIVA_ON_LESSON[id]) {
      const title = VIVA_ON_LESSON[id].replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      assert.match(html, new RegExp(`<summary>${title}</summary>`), id);
    }
    assert.equal(html.includes("\u2014"), false, id);
    assert.equal(html.includes("\u2013"), false, id);
  }
});

test("downloads and lesson links resolve", () => {
  const pages = walk(course).filter((file) => file.endsWith(".html") || file.endsWith(".md"));
  for (const file of pages) {
    const html = read(file);
    assert.equal(html.includes("\u2014"), false, file);
    assert.equal(html.includes("\u2013"), false, file);
    const hrefs = [...html.matchAll(/href="([^"]+)"/g)].map((match) => match[1]);
    for (const href of hrefs) {
      if (/^(https?:|mailto:|data:)/.test(href)) continue;
      const clean = href.split("#")[0].split("?")[0];
      if (!clean) continue;
      const target = path.resolve(path.dirname(file), clean);
      assert.equal(existsSync(target), true, `${path.relative(course, file)} -> ${href}`);
    }
  }
});

test("labs disclaim the programs they do not run", () => {
  const labs = readdirSync(path.join(course, "labs")).filter((name) => name.endsWith(".html"));
  assert.equal(labs.length, 14);
  for (const name of labs) {
    const html = read(path.join(course, "labs", name));
    assert.match(html, /does not run Python/);
    assert.match(html, /does not run OpenSees/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
    assert.match(html, /id="plot"/);
    assert.match(html, /<input /);
    assert.equal(html.includes("\u2014"), false, name);
    assert.equal(html.includes("\u2013"), false, name);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("12-engineering-optimisation"), false);
  assert.equal(studio.includes("opt.js"), false);
  const home = read(path.join(root, "courses.html"));
  const pathways = read(path.join(root, "pathways.html"));
  assert.match(home, /courses\/12-engineering-optimisation\/index\.html/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.match(pathways, /Optimisation and uncertainty/);
  assert.equal(home.includes('data-state="development"'), false);
});

test("the oral bank has seven parts and the applications stay separate", () => {
  const questions = read(path.join(course, "questions.html"));
  const applications = read(path.join(course, "applications.html"));
  const project = read(path.join(course, "lessons", "20-project.html"));
  const asked = questions.match(/<h2>Question /g) || [];
  assert.ok(asked.length >= 45);
  for (const label of [
    "Examiner's intention.",
    "Prerequisites.",
    "Technically sound model answer.",
    "Mathematical or computational justification.",
    "Common weak answer.",
    "Challenging follow-up.",
    "Expected defence.",
  ]) {
    const found = questions.split(label).length - 1;
    assert.ok(found >= 45, `${label} ${found}`);
  }
  assert.equal(questions.includes("Model answer."), false);
  assert.equal(questions.includes("Mathematical justification."), false);
  for (const phrase of [
    "Why can a surrogate have a high R^2 but still be unsafe for candidate selection?",
    "When is grouped cross-validation more appropriate than random cross-validation?",
    "What does predictive variance in a Gaussian process actually mean?",
    "Why is an upper-confidence-bound calculation not automatically a calibrated safety guarantee?",
    "How can a Pareto front be misleading?",
    "Why can a technically feasible optimum be impractical?",
    "What happens when the optimiser searches outside the surrogate's training domain?",
    "Why must expensive analyses verify selected candidates?",
    "When would a deterministic constraint be inadequate?",
    "What does an NSGA-II seed comparison reveal?",
    "How can a carbon objective change when the functional unit changes?",
    "How would you defend a surrogate-assisted design decision to a structural engineering professor?",
  ]) {
    assert.ok(questions.includes(phrase), phrase);
  }
  for (const name of ["Diaphragm", "ShellBench", "ShellForm", "Ribs", "Diagrid"]) {
    assert.ok(applications.includes(name), name);
  }
  assert.match(applications, /does not rerun/);
  assert.match(applications, /Classroom model/);
  assert.match(applications, /Source implementation/);
  assert.match(applications, /It is not open/);
  assert.match(project, /applications\.html/);
  assert.match(project, /Technically sound model answer/);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.ok(js.false_safe_count >= 1);
  assert.ok(Math.abs(js.coverage - 0.95) > 1e-6);
  assert.ok(js.gp_std_outside_MPa > js.gp_std_MPa);
  assert.equal(js.dataset_rows, 80);
  const ran = spawnSync("python", ["-I", path.join(course, "python", "check_course.py")], { encoding: "utf8" });
  assert.equal(ran.status, 0, ran.stderr);
  const py = JSON.parse(ran.stdout);
  const keys = Object.keys(js).sort();
  assert.deepEqual(Object.keys(py).sort(), keys);
  for (const key of keys) {
    const gap = Math.abs(js[key] - py[key]);
    const tol = 1e-8 + 1e-9 * Math.max(Math.abs(js[key]), Math.abs(py[key]));
    assert.ok(gap <= tol, `${key} js ${js[key]} py ${py[key]}`);
  }
});

test("course Python files run", () => {
  const scripts = [
    "exercises/beam.py",
    "exercises/scaling.py",
    "exercises/gradient.py",
    "exercises/sampling.py",
    "exercises/coverage.py",
    "solutions/hand_checks.py",
    "python/check_course.py",
    "project/run_project.py",
  ];
  for (const relative of scripts) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8", cwd: course });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const pytest = spawnSync("python", ["-m", "pytest", "-q"], { encoding: "utf8", cwd: course });
  assert.equal(pytest.status, 0, `${pytest.stdout}\n${pytest.stderr}`);
});

test("the project states the parameter export and the deterministic sensitivity", () => {
  const project = read(path.join(course, "lessons", "20-project.html"));
  assert.match(project, /not copied by hand/);
  assert.match(project, /379\.9999999999356/);
  assert.match(project, /34386\.88287583367/);
  assert.match(project, /not a reliability assessment/);
});

test("the notebooks execute away from the Academy page", () => {
  const notebooks = readdirSync(path.join(course, "notebooks")).filter((name) => name.endsWith(".ipynb"));
  assert.ok(notebooks.length >= 2);
  for (const name of notebooks) {
    const notebook = JSON.parse(read(path.join(course, "notebooks", name)));
    assert.match(JSON.stringify(notebook), /does not run Python/, name);
    const code = notebook.cells
      .filter((cell) => cell.cell_type === "code")
      .map((cell) => (Array.isArray(cell.source) ? cell.source.join("") : cell.source))
      .join("\n");
    const ran = spawnSync("python", ["-I", "-c", code], { encoding: "utf8", cwd: course });
    assert.equal(ran.status, 0, `${name}\n${ran.stdout}\n${ran.stderr}`);
  }
});
