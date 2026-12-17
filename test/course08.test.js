import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/08-structural-simulation/js/sim.js";
import { problems } from "../src/learn/bank-08.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/08-structural-simulation/", import.meta.url));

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
  assert.equal(problems.length, 19);
  assert.deepEqual(problems.map((item) => item.lessonId), [
    "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18",
  ]);
});

test("nineteen lessons teach the same sections", () => {
  for (let n = 0; n < 19; n += 1) {
    const id = String(n).padStart(2, "0");
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`) && name.endsWith(".html"));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-08/);
    for (const [anchor, title] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${title}</h2>`), `${id} ${title}`);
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

test("labs disclaim Python and the studio page does not load this course", () => {
  const labs = readdirSync(path.join(course, "labs")).filter((name) => name.endsWith(".html"));
  assert.equal(labs.length, 12);
  for (const name of labs) {
    const html = read(path.join(course, "labs", name));
    assert.match(html, /does not run Python/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
    assert.match(html, /id="plot"/);
    assert.equal(html.includes("\u2014"), false, name);
    assert.equal(html.includes("\u2013"), false, name);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("08-structural-simulation"), false);
  assert.equal(studio.includes("sim.js"), false);
  const home = read(path.join(root, "courses.html"));
  assert.match(home, /courses\/08-structural-simulation\/index\.html/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.equal(home.includes('data-state="development"'), false);
  const deck = read(path.join(course, "labs", "deck.html"));
  assert.match(deck, /id="deck"/);
  assert.match(deck, /bar_truss\.inp/);
  assert.match(deck, /does not run CalculiX/);
  const questions = read(path.join(course, "questions.html"));
  const asked = questions.match(/class="question"/g) || [];
  assert.ok(asked.length >= 30);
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
    assert.ok(found >= 30, `${label} ${found}`);
  }
  assert.equal(questions.includes("Model answer."), false);
  assert.equal(questions.includes("Mathematical justification."), false);
  const applications = read(path.join(course, "applications.html"));
  for (const name of ["Diaphragm", "ShellBench", "ShellForm", "Ribs", "Diagrid", "NiTi"]) {
    assert.ok(applications.includes(name), name);
  }
  assert.match(applications, /does not rerun/);
  assert.match(applications, /Classroom model/);
  assert.match(applications, /Source implementation/);
  assert.match(applications, /It is not open/);
  assert.match(applications, /Pathways 06 to 10 are available/);
  assert.match(applications, /Pathways 11 and 12 are available as Courses 15 and 16/);
  assert.match(applications, /not a claim that every CalculiX or OpenSeesPy capability has been mastered/);
  const project = read(path.join(course, "lessons", "18-project.html"));
  assert.match(project, /applications\.html/);
  assert.match(project, /Technically sound model answer/);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.ok(Math.abs(js.bar_extension_m - 0.0008) < 1e-12);
  assert.ok(Math.abs(js.bar_stress_pa - 80e6) < 1);
  assert.ok(Math.abs(js.bar_reaction_n + 40000) < 1e-6);
  assert.ok(Math.abs(js.beam_down_m - 0.0064) < 1e-9);
  assert.ok(Math.abs(js.euler_pcr_n - 1028083.7917801418) < 1e-4);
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
    "exercises/workflow.py",
    "exercises/equilibrium.py",
    "exercises/elements.py",
    "exercises/materials.py",
    "exercises/static_bar.py",
    "exercises/beam_truss.py",
    "exercises/idealisation.py",
    "exercises/euler_load.py",
    "exercises/newton_loop.py",
    "exercises/frame_check.py",
    "exercises/hysteresis.py",
    "exercises/diagnostics.py",
    "exercises/modal.py",
    "exercises/transient.py",
    "exercises/deck_read.py",
    "exercises/read_table.py",
    "solutions/hand_checks.py",
    "python/check_course.py",
    "python/examples/cantilever_opensees.py",
    "python/post/write_vtk.py",
    "project/run_project.py",
  ];
  for (const relative of stdlib) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8" });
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
