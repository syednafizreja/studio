import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/13-sustainable-engineering/js/lca.js";
import { problems } from "../src/learn/bank-13.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/13-sustainable-engineering/", import.meta.url));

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
  "00": "Why is carbon per kilogram not enough to compare two structural systems?",
  "02": "What is the difference between a declared unit and a functional unit?",
  "06": "What is the difference between A1-A3 and whole-life carbon?",
  "09": "Why should Module D be reported separately?",
  "20": "How would you defend the comparison to a structural engineering professor?",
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
    assert.match(html, /does not run OpenSees/);
    assert.match(html, /OpenLCA/);
    assert.match(html, /Brightway/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-13/);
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
    assert.match(html, /OpenLCA/);
    assert.match(html, /Brightway/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
    assert.match(html, /id="plot"/);
    assert.match(html, /<input /);
    assert.equal(html.includes("\u2014"), false, name);
    assert.equal(html.includes("\u2013"), false, name);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("13-sustainable-engineering"), false);
  assert.equal(studio.includes("lca.js"), false);
  const home = read(path.join(root, "index.html"));
  const pathways = read(path.join(root, "pathways.html"));
  assert.match(home, /courses\/13-sustainable-engineering\/index\.html/);
  assert.match(home, /It is not open/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.match(pathways, /Sustainable engineering and carbon assessment/);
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
    "Why is carbon per kilogram not enough to compare two structural systems?",
    "How does a functional unit change an LCA conclusion?",
    "What is the difference between A1-A3 and whole-life carbon?",
    "Why should Module D be reported separately?",
    "What makes an EPD suitable or unsuitable for a particular project?",
    "When is a generic emission factor acceptable?",
    "How can a design with greater material mass have lower whole-life impact?",
    "How should service life and replacement be handled?",
    "How does structural safety constrain carbon optimisation?",
    "What is the difference between a declared unit and a functional unit?",
    "How would you handle conflicting EPD datasets?",
    "What happens when uncertainty ranges overlap?",
    "How would you defend the comparison to a structural engineering professor?",
    "What data would be required before calling the result a building-level LCA?",
  ]) {
    assert.ok(questions.includes(phrase), phrase);
  }
  for (const name of ["Diaphragm", "ShellBench", "ShellForm", "Ribs", "Diagrid", "ShellLab"]) {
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
  assert.equal(js.ranking_reversed, 1);
  assert.equal(js.light_feasible, 0);
  assert.equal(js.steel_feasible, 1);
  assert.equal(js.rc_feasible, 1);
  assert.ok(js.steel_a_to_c < js.rc_a_to_c);
  assert.ok(js.concrete_per_kg < js.steel_per_kg);
  assert.ok(js.steel_d < 0);
  assert.ok(Math.abs((js.steel_a_to_c + js.steel_d) - js.steel_if_d_folded) < 1e-6);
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
    "exercises/functional_unit.py",
    "exercises/inventory.py",
    "exercises/modules_check.py",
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
