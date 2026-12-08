import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/14-research-software-reproducibility/js/repro.js";
import { problems } from "../src/learn/bank-14.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/14-research-software-reproducibility/", import.meta.url));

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

test("the course index boots the shared learning shell", () => {
  const html = read(path.join(course, "index.html"));
  assert.match(html, /data-lesson="index"/);
  assert.match(html, /id="progress"/);
  assert.match(html, /src="js\/course\.js"/);
  assert.match(html, /<footer>/);
  assert.match(html, /class="course wide"/);
  const lessons = [
    "00-reproducible.html", "01-script.html", "02-anatomy.html", "03-git.html",
    "04-commits.html", "05-configuration.html", "06-environments.html", "07-lockfiles.html",
    "08-seeds.html", "09-hashes.html", "10-tests.html", "11-invariants.html",
    "12-metamorphic.html", "13-notebooks.html", "14-logging.html", "15-ci.html",
    "16-packaging.html", "17-manifest.html", "18-containers.html", "19-archive.html",
    "20-capstone.html",
  ];
  const labs = [
    "repository.html", "git.html", "config.html", "dependencies.html", "seed.html",
    "hash.html", "tests.html", "invariants.html", "notebook.html", "ci.html",
    "logging.html", "manifest.html", "audit.html", "capstone.html",
  ];
  assert.equal(lessons.length, 21);
  assert.equal(labs.length, 14);
  for (const file of lessons) assert.match(html, new RegExp(`lessons/${file}`));
  for (const file of labs) assert.match(html, new RegExp(`labs/${file}`));
});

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
    assert.match(html, /pytest/);
    assert.match(html, /GitHub Actions/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-14/);
    for (const [anchor, heading] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${heading}</h2>`), `${id} ${heading}`);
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
    assert.match(html, /does not run pytest, Git, Docker, or GitHub Actions/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
    assert.match(html, /id="plot"/);
    assert.match(html, /<(input|textarea|select) /);
    assert.equal(html.includes("\u2014"), false, name);
    assert.equal(html.includes("\u2013"), false, name);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("14-research-software-reproducibility"), false);
  assert.equal(studio.includes("repro.js"), false);
  const home = read(path.join(root, "index.html"));
  const pathways = read(path.join(root, "pathways.html"));
  assert.match(home, /courses\/14-research-software-reproducibility\/index\.html/);
  assert.match(home, /Sixteen taught courses/);
  assert.match(home, /It is not open/);
  assert.equal(home.includes('data-state="partial"'), true);
  assert.match(pathways, /Research software and reproducibility/);
  assert.equal(home.includes('data-state="development"'), false);
  assert.equal(home.includes("The other three paths are planned"), false);
  for (const folder of [
    "01-engineering-foundations",
    "02-python-engineering",
    "03-calculus-differential-equations",
    "04-linear-algebra-numerical-methods",
    "05-statics-structural-mechanics",
    "06-computational-geometry",
    "07-finite-element-methods",
    "08-structural-simulation",
    "09-structural-dynamics",
    "10-shell-mechanics",
    "11-computational-materials",
    "12-engineering-optimisation",
    "13-sustainable-engineering",
    "14-research-software-reproducibility",
    "15-scientific-research-publication",
    "16-research-specialisations",
  ]) {
    assert.match(home, new RegExp(folder), folder);
  }
  assert.match(pathways, /<span class="idx">09<\/span>[\s\S]{0,500}data-state="partial"/);
  assert.match(pathways, /<span class="idx">10<\/span>[\s\S]{0,700}data-state="partial"/);
  assert.match(pathways, /<span class="idx">11<\/span>[\s\S]{0,500}data-state="partial"/);
  assert.match(pathways, /<span class="idx">12<\/span>[\s\S]{0,500}data-state="partial"/);
});

test("the oral bank has seven parts and the applications stay separate", () => {
  const questions = read(path.join(course, "questions.html"));
  const applications = read(path.join(course, "applications.html"));
  const project = read(path.join(course, "lessons", "20-capstone.html"));
  const asked = questions.match(/<h2>Question /g) || [];
  assert.equal(asked.length, 83);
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
    assert.equal(found, 83, `${label} ${found}`);
  }
  for (const phrase of [
    "Does a passing test suite prove a model is valid?",
    "What is the difference between reproducibility and replicability?",
    "Why is a random seed necessary but insufficient?",
    "What does SHA-256 prove?",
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
  assert.match(read(path.join(course, "project", "RUBRIC.md")), /not a certificate/);
  assert.match(read(path.join(course, "project", "REPORT.md")), /not a validated structure/);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.equal(js.reaction_N, 48000);
  assert.equal(js.moment_Nm, 96000);
  assert.equal(js.stress_Pa, 72e6);
  assert.equal(js.equilibrium_residual_N, 0);
  assert.ok(Math.abs(js.deflection_m - (8 / 525)) < 1e-12);
  assert.ok(Math.abs(js.integrated_deflection_m - js.deflection_m) < 1e-6);
  assert.notEqual(js.integrated_deflection_m, js.deflection_m);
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
  assert.ok(notebooks.length >= 3);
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
