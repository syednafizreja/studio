import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { shownShearMode, snapshot } from "../courses/09-structural-dynamics/js/dynamics.js";
import { problems } from "../src/learn/bank-09.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/09-structural-dynamics/", import.meta.url));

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
  assert.equal(problems.length, 21);
  assert.deepEqual(problems.map((item) => item.lessonId), [
    "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
  ]);
});

test("twenty-one lessons teach the same sections", () => {
  for (let n = 0; n < 21; n += 1) {
    const id = String(n).padStart(2, "0");
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`) && name.endsWith(".html"));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-09/);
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
  assert.equal(labs.length, 16);
  for (const name of labs) {
    const html = read(path.join(course, "labs", name));
    assert.match(html, /does not run Python/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
    assert.match(html, /id="plot"/);
    assert.equal(html.includes("\u2014"), false, name);
    assert.equal(html.includes("\u2013"), false, name);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("09-structural-dynamics"), false);
  assert.equal(studio.includes("dynamics.js"), false);
  const home = read(path.join(root, "courses.html"));
  assert.match(home, /courses\/09-structural-dynamics\/index\.html/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.equal(home.includes('data-state="development"'), false);
  assert.match(read(path.join(course, "labs", "participation.html")), /id="mass"/);
  assert.match(read(path.join(course, "labs", "signal.html")), /id="scale"/);
  assert.match(read(path.join(course, "labs", "timestep.html")), /id="steps"/);
  assert.match(read(path.join(course, "labs", "opensees.html")), /id="mass"/);
  assert.match(read(path.join(course, "labs", "opensees.html")), /id="stiffness"/);
  assert.match(read(path.join(course, "labs", "opensees.html")), /does not run OpenSeesPy/);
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
  for (const name of ["Diaphragm", "ShellBench", "ShellForm", "Ribs", "Diagrid", "NiTi"]) {
    assert.ok(applications.includes(name), name);
  }
  assert.match(applications, /does not rerun/);
  assert.match(applications, /Classroom model/);
  assert.match(applications, /Source implementation/);
  assert.match(applications, /It is not open/);
  const project = read(path.join(course, "lessons", "20-project.html"));
  assert.match(project, /applications\.html/);
  assert.match(project, /Technically sound model answer/);
});

test("a two-storey building does not invent a third mode", () => {
  const shown = shownShearMode(2, 3);
  assert.equal(shown.outside, true);
  assert.equal(shown.mode, 2);
  assert.equal(shown.shape.length, 2);
  assert.ok(Math.abs(shown.shape[1] - (1 - Math.sqrt(5)) / 2) < 1e-12);
  const third = shownShearMode(3, 3);
  assert.equal(third.outside, false);
  assert.equal(third.shape.length, 3);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.ok(Math.abs(js.free_half_m + 0.01) < 1e-12);
  assert.ok(Math.abs(js.resonance_amp_m - 0.01) < 1e-12);
  assert.ok(Math.abs(js.roof_static_m - 0.003) < 1e-12);
  assert.ok(Math.abs(js.diaphragm_ua_m - 0.00112) < 1e-12);
  assert.ok(Math.abs(js.diaphragm_ub_m - 0.00352) < 1e-12);
  assert.equal(js.plastic_refusal_n, 3000);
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
    "exercises/free_vibration.py",
    "exercises/damping.py",
    "exercises/harmonic.py",
    "exercises/base_excitation.py",
    "exercises/spectrum.py",
    "exercises/signal.py",
    "exercises/shear.py",
    "exercises/modes.py",
    "exercises/participation.py",
    "exercises/combine.py",
    "exercises/rayleigh.py",
    "exercises/newmark.py",
    "exercises/hysteresis.py",
    "exercises/diaphragm.py",
    "solutions/hand_checks.py",
    "python/check_course.py",
    "project/run_project.py",
  ];
  for (const relative of stdlib) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8" });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const pytest = spawnSync("python", ["-m", "pytest", "-q"], { encoding: "utf8", cwd: course });
  assert.equal(pytest.status, 0, `${pytest.stdout}\n${pytest.stderr}`);
});

test("the project separates the quasi-static NiTi brace from the oscillator", () => {
  const project = read(path.join(course, "lessons", "20-project.html"));
  assert.match(project, /Quasi-static NiTi brace/);
  assert.match(project, /not an OpenSeesPy run/);
  assert.match(project, /run_niti_brace\.py/);
  assert.match(project, /does not run that script/);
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
