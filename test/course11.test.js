import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/11-computational-materials/js/materials.js";
import { problems } from "../src/learn/bank-11.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/11-computational-materials/", import.meta.url));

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
  "00": "What a constitutive model is",
  "08": "The elastic predictor",
  "12": "Forward and reverse thresholds",
  "18": "The SelfCentering gap",
  "20": "What a reviewer would still demand",
};

function walk(dir) {
  const found = [];
  for (const name of readdirSync(dir)) {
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
  for (const [id, title] of REQUIRED) {
    assert.equal(typeof title, "string");
  }
  for (const id of problems.map((item) => item.lessonId)) {
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-11/);
    for (const [anchor, heading] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${heading}</h2>`), `${id} ${heading}`);
    }
    if (VIVA_ON_LESSON[id]) assert.match(html, new RegExp(`<summary>${VIVA_ON_LESSON[id]}</summary>`), id);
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

test("labs disclaim Python and the studio page does not load this course", () => {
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
  assert.equal(studio.includes("11-computational-materials"), false);
  assert.equal(studio.includes("materials.js"), false);
  const home = read(path.join(root, "courses.html"));
  const pathways = read(path.join(root, "pathways.html"));
  assert.match(home, /courses\/11-computational-materials\/index\.html/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.match(pathways, /Computational materials/);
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
  for (const name of ["Diaphragm", "ShellBench", "ShellForm", "Ribs", "Diagrid"]) {
    assert.ok(applications.includes(name), name);
  }
  assert.match(applications, /does not rerun/);
  assert.match(applications, /Classroom model/);
  assert.match(applications, /Source implementation/);
  assert.match(applications, /It is not open/);
  assert.match(applications, /9\.7165991902836/);
  assert.match(project, /applications\.html/);
  assert.match(project, /Technically sound model answer/);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.ok(js.tangent_rel_error > 0);
  assert.ok(js.tangent_rel_error < 1e-7);
  assert.ok(Math.abs(js.flag_gap_MPa - 270) < 1e-12);
  assert.ok(Math.abs(js.forward_stress_MPa - 391.90283400809716) < 1e-9);
  assert.ok(js.elastic_force_N > js.superelastic_force_N);
  assert.ok(js.superelastic_force_N > js.bilinear_force_N);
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
  const stdlib = [
    "exercises/bar.py",
    "exercises/plastic.py",
    "exercises/niti_cycle.py",
    "exercises/tangent.py",
    "exercises/identify.py",
    "solutions/hand_checks.py",
    "python/check_course.py",
    "project/run_project.py",
  ];
  for (const relative of stdlib) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8", cwd: course });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const pytest = spawnSync("python", ["-m", "pytest", "-q"], { encoding: "utf8", cwd: course });
  assert.equal(pytest.status, 0, `${pytest.stdout}\n${pytest.stderr}`);
});

test("lessons 18 and 19 state the material contract and the two force ledgers", () => {
  const structural = read(path.join(course, "lessons", "18-structural.html"));
  const response = read(path.join(course, "lessons", "19-response.html"));
  assert.match(structural, /setTrialStrain/);
  assert.match(structural, /commitState/);
  assert.match(structural, /NiTiSuperelastic/);
  assert.match(structural, /OpenSeesPy wheel does not load this class/);
  assert.match(response, /not the same quantity/);
  assert.match(response, /3807\.17216487557/);
  assert.match(response, /does not run OpenSees/);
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
