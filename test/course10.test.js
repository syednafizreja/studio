import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/10-shell-mechanics/js/shell.js";
import { problems } from "../src/learn/bank-10.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/10-shell-mechanics/", import.meta.url));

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
  "00": "Shell, plate, beam, and solid",
  "06": "Constitutive assumptions for this course",
  "08": "Force-density matrix",
  "14": "Eigenvalue buckling statement",
  "19": "Defending the educational project",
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

test("the learning bank has one problem for every lesson", () => {
  assert.equal(problems.length, 20);
  assert.deepEqual(problems.map((item) => item.lessonId), [
    "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19",
  ]);
});

test("twenty lessons teach the same sections", () => {
  for (let n = 0; n < 20; n += 1) {
    const id = String(n).padStart(2, "0");
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`) && name.endsWith(".html"));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-10/);
    for (const [anchor, title] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${title}</h2>`), `${id} ${title}`);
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
    assert.match(html, /does not run CalculiX/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
    assert.match(html, /id="plot"/);
    assert.match(html, /<input /);
    assert.equal(html.includes("\u2014"), false, name);
    assert.equal(html.includes("\u2013"), false, name);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("10-shell-mechanics"), false);
  assert.equal(studio.includes("shell.js"), false);
  const home = read(path.join(root, "courses.html"));
  assert.match(home, /courses\/10-shell-mechanics\/index\.html/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.match(read(path.join(course, "index.html")), /finite element shell analysis and buckling/);
  assert.equal(home.includes('data-state="development"'), false);
  const questions = read(path.join(course, "questions.html"));
  const asked = questions.match(/class="question"/g) || [];
  assert.ok(asked.length >= 40);
  const labels = [
    "Examiner's intention.",
    "Prerequisites.",
    "Technically sound model answer.",
    "Relevant mathematical or software explanation.",
    "Common weak answer.",
    "Challenging follow-up.",
    "Expected defence.",
  ];
  for (const label of labels) {
    const found = questions.split(label).length - 1;
    assert.ok(found >= 40, `${label} ${found}`);
  }
  assert.equal(questions.includes("Model answer."), false);
  assert.equal(questions.includes("Mathematical justification."), false);
  const applications = read(path.join(course, "applications.html"));
  for (const name of ["Diaphragm", "ShellBench", "ShellForm", "Ribs", "Diagrid"]) {
    assert.ok(applications.includes(name), name);
  }
  assert.match(applications, /does not rerun/);
  assert.match(applications, /Classroom model/);
  assert.match(applications, /Source implementation/);
  assert.match(applications, /It is not open/);
  const project = read(path.join(course, "lessons", "19-project.html"));
  assert.match(project, /applications\.html/);
  assert.match(project, /Technically sound model answer/);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.ok(Math.abs(js.edge_zone_m - 0.2) < 1e-12);
  assert.ok(Math.abs(js.cyl_mean_1_per_m + 0.125) < 1e-12);
  assert.ok(Math.abs(js.tripod_z_m - 1) < 1e-12);
  assert.ok(Math.abs(js.cable_z_m + 0.5) < 1e-12);
  assert.ok(Math.abs(js.cantilever_tip_m + 0.001) < 1e-12);
  assert.ok(Math.abs(js.scordelis_target - 0.3024) < 1e-12);
  assert.ok(js.arch_peak_n > js.arch_imperfect_peak_n);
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
    "exercises/curvature.py",
    "exercises/network.py",
    "exercises/membrane.py",
    "exercises/stiffness.py",
    "exercises/arch.py",
    "exercises/buckling.py",
    "exercises/mesh_inspect.py",
    "exercises/scordelis_target.py",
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
