import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath, pathToFileURL } from "node:url";
import { formatForce, twoCableJoint, workedJoint } from "../courses/01-engineering-foundations/js/foundations.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/01-engineering-foundations/", import.meta.url));

const REQUIRED = [
  ["objectives", "Learning objectives"],
  ["previous", "Required previous knowledge"],
  ["intuitive", "Intuitive understanding"],
  ["engineering", "Engineering understanding"],
  ["mathematics", "Mathematical formulation"],
  ["worked", "Worked example"],
  ["experiment", "Interactive experiment"],
  ["practice", "Practice"],
  ["verification", "Verification check"],
  ["mistakes", "Common mistakes"],
  ["viva", "Viva questions"],
  ["summary", "Summary"],
  ["next", "Next"],
];

function read(url) {
  return readFileSync(fileURLToPath(url), "utf8");
}

function walk(dir) {
  const found = [];
  for (const name of readdirSync(dir)) {
    const full = path.join(dir, name);
    if (statSync(full).isDirectory()) found.push(...walk(full));
    else found.push(full);
  }
  return found;
}

test("nine lessons teach the same sections", () => {
  for (let n = 0; n < 9; n += 1) {
    const id = String(n).padStart(2, "0");
    const files = readdirSync(`${course}lessons`).filter((name) => name.startsWith(id));
    assert.equal(files.length, 1, id);
    const html = readFileSync(path.join(course, "lessons", files[0]), "utf8");
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    for (const [anchor, title] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${title}</h2>`), `${id} ${title}`);
    }
    const python = /<h2 id="python">Python<\/h2>/.test(html);
    assert.equal(python, n >= 5, `${id} python heading`);
    assert.equal(html.includes("\u2014"), false, id);
    assert.equal(html.includes("\u2013"), false, id);
    assert.match(html, /academy-course-01|src="\.\.\/js\/course\.js"/);
  }
});

test("lesson 08 withholds the mini-project digits", () => {
  const html = read(new URL("../courses/01-engineering-foundations/lessons/08-mini-project.html", import.meta.url));
  assert.equal(html.includes("4.062"), false);
  assert.equal(html.includes("6.223"), false);
  assert.match(html, /data-source="miniA"/);
  assert.match(html, /data-source="miniB"/);
  assert.equal(html.match(/data-hide-expected="1"/g).length, 2);
  assert.equal(html.includes("The check does not give the tension."), true);
  assert.match(html, /140 degrees/);
  assert.match(html, /not a certificate/);
  assert.match(html, /zero equilibrium residual/);
});

test("lesson 04 asks for cable B before it names a determinant", () => {
  const lesson04 = read(new URL("../courses/01-engineering-foundations/lessons/04-equilibrium.html", import.meta.url));
  const courseJs = read(new URL("../courses/01-engineering-foundations/js/course.js", import.meta.url));
  const formAt = lesson04.indexOf('data-source="workedB"');
  assert.ok(formAt > 0);
  assert.ok(formAt < lesson04.indexOf("determinant"));
  assert.ok(formAt < lesson04.indexOf("7.321"));
  assert.match(lesson04, /data-hide-expected="1"/);
  assert.match(lesson04, /cos 45°, sin 30°, and cos 30°/);
  assert.equal(lesson04.includes("5 / (2 sin 45°) = 3.536"), false);
  assert.match(courseJs, /missWithoutAnswer\(form\)/);
  assert.equal(courseJs.includes("Yours differs by"), false);
  assert.equal(formatForce(workedJoint().tensionB, 3), "8.966");
});

test("lesson 04 and lesson 06 keep the worked joint and the viva", () => {
  const lesson04 = read(new URL("../courses/01-engineering-foundations/lessons/04-equilibrium.html", import.meta.url));
  const lesson06 = read(new URL("../courses/01-engineering-foundations/lessons/06-first-program.html", import.meta.url));
  const solution = read(new URL("../courses/01-engineering-foundations/solutions/lesson06_cable_joint.py", import.meta.url));
  for (const text of [lesson04, lesson06]) {
    assert.match(text, /7\.321/);
    assert.match(text, /8\.966/);
    assert.match(text, /Why can a joint be in equilibrium even when every cable is under tension/);
    assert.match(text, /Why must we resolve forces into components|Why must you resolve the forces into components/);
    assert.match(text, /Why does the sign of a component matter/);
    assert.match(text, /difference between an equilibrium equation and a numerical solution/);
    assert.match(text, /incorrect angle convention/);
    assert.match(text, /prove that the actual physical structure is safe/);
  }
  assert.match(lesson04, /How can you verify that a calculation of these tensions is correct/);
  assert.match(lesson06, /How can you verify that a Python calculation is correct/);
  const det = "det = cos_a * sin_b - cos_b * sin_a";
  assert.equal(lesson06.includes(det), true);
  assert.equal(solution.includes(det), true);
  assert.match(lesson06, /does not run Python|page does not run Python|does not execute Python|JavaScript/i);
});

test("course files avoid dash punctuation and resolve local links", () => {
  const files = walk(course).filter((path) => /\.(html|css|js|md|py|ipynb)$/.test(path));
  assert.ok(files.length >= 30, String(files.length));
  for (const path of files) {
    const text = readFileSync(path, "utf8");
    assert.equal(text.includes("\u2014"), false, path);
    assert.equal(text.includes("\u2013"), false, path);
  }
  const pages = files.filter((path) => path.endsWith(".html"));
  for (const path of pages) {
    const text = readFileSync(path, "utf8");
    const hrefs = [...text.matchAll(/href="([^"]+)"/g)].map((match) => match[1]);
    for (const href of hrefs) {
      if (/^(https?:|data:|#|mailto:)/.test(href)) continue;
      const clean = href.split("#")[0];
      if (!clean) continue;
      const target = fileURLToPath(new URL(clean, pathToFileURL(path)));
      assert.equal(existsSync(target), true, `${path} -> ${href}`);
    }
  }
});

test("the laboratory reads the shared calculation", () => {
  const lab = read(new URL("../courses/01-engineering-foundations/js/lab.js", import.meta.url));
  const page = read(new URL("../courses/01-engineering-foundations/labs/vectors.html", import.meta.url));
  for (const name of ["systemReport", "formatForce", "workedJoint", "equilibriumMeaning"]) {
    assert.equal(lab.includes(name), true, name);
  }
  assert.equal(lab.includes("7.321"), false);
  assert.equal(page.includes("7.321"), false);
  assert.match(page, /vendor\/three\/three\.module\.js/);
  assert.match(page, /Plane|plane/);
  const css = read(new URL("../courses/01-engineering-foundations/css/course.css", import.meta.url));
  assert.match(css, /focus-visible/);
  assert.match(css, /prefers-reduced-motion/);
  assert.match(css, /max-width: 860px/);
});

test("the homepage links the course and leaves Studio in place", () => {
  const home = read(new URL("../index.html", import.meta.url));
  const lesson = read(new URL("../studio.html", import.meta.url));
  assert.match(home, /courses\/01-engineering-foundations\/index\.html/);
  const courseIndex = read(new URL("../courses/01-engineering-foundations/index.html", import.meta.url));
  assert.match(courseIndex, /labs\/vectors\.html/);
  assert.match(home, /href="studio\.html#\/push"/);
  assert.match(lesson, /src="src\/app\.js"/);
  assert.equal(home.includes("src/app.js"), false);
  assert.equal(lesson.includes("courses/01-engineering-foundations"), false);
});

test("the Python solution matches the JavaScript joint", () => {
  const worked = twoCableJoint({ loadKN: 10, thetaADeg: 150, thetaBDeg: 45 });
  const mini = twoCableJoint({ loadKN: 8, thetaADeg: 140, thetaBDeg: 60 });
  const script = fileURLToPath(new URL("../courses/01-engineering-foundations/solutions/lesson06_cable_joint.py", import.meta.url));
  const ran = spawnSync("python", ["-I", script], { encoding: "utf8" });
  assert.equal(ran.status, 0, ran.stderr);
  const numbers = [...ran.stdout.matchAll(/-?\d+\.\d+/g)].map((match) => Number(match[0]));
  assert.ok(Math.abs(numbers[0] - worked.tensionA) < 1e-9);
  assert.ok(Math.abs(numbers[1] - worked.tensionB) < 1e-9);
  assert.equal(formatForce(worked.tensionA), "7.321");
  assert.equal(formatForce(worked.tensionB), "8.966");

  const miniScript = fileURLToPath(new URL("../courses/01-engineering-foundations/solutions/lesson08_mini_project.py", import.meta.url));
  const miniRun = spawnSync("python", ["-I", miniScript], { encoding: "utf8" });
  assert.equal(miniRun.status, 0, miniRun.stderr);
  const miniNumbers = [...miniRun.stdout.matchAll(/-?\d+\.\d+/g)].map((match) => Number(match[0]));
  assert.ok(Math.abs(miniNumbers[0] - mini.tensionA) < 1e-9);
  assert.ok(Math.abs(miniNumbers[1] - mini.tensionB) < 1e-9);
  assert.equal(formatForce(mini.tensionA), "4.062");
  assert.equal(formatForce(mini.tensionB), "6.223");

  const bug = fileURLToPath(new URL("../courses/01-engineering-foundations/exercises/lesson07_degrees_bug.py", import.meta.url));
  const bugRun = spawnSync("python", ["-I", bug], { encoding: "utf8" });
  assert.equal(bugRun.status, 0, bugRun.stderr);
  assert.equal(bugRun.stdout.includes("7.321"), false);
  assert.equal(bugRun.stdout.includes(formatForce(worked.tensionA)), false);
});

test("the notebook is honest and valid", () => {
  const raw = read(new URL("../courses/01-engineering-foundations/notebooks/cable_joint_equilibrium.ipynb", import.meta.url));
  const notebook = JSON.parse(raw);
  assert.ok(notebook.cells.length >= 3);
  const source = notebook.cells.map((cell) => (Array.isArray(cell.source) ? cell.source.join("") : cell.source)).join("\n");
  assert.match(source, /does not run Python/);
  assert.match(source, /worked_joint/);
});

void root;
