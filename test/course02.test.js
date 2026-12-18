import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { workedTie } from "../courses/02-python-engineering/js/barbench.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/02-python-engineering/", import.meta.url));

const REQUIRED = [
  ["objectives", "Learning objectives"],
  ["previous", "Required previous knowledge"],
  ["intuition", "Beginner intuition"],
  ["technical", "Technical understanding"],
  ["engineering", "Engineering application"],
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

test("fourteen lessons teach the same sections", () => {
  for (let n = 0; n < 14; n += 1) {
    const id = String(n).padStart(2, "0");
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`) && name.endsWith(".html"));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-02/);
    for (const [anchor, title] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${title}</h2>`), `${id} ${title}`);
    }
    assert.equal(html.includes("\u2014"), false, id);
    assert.equal(html.includes("\u2013"), false, id);
    assert.equal(html.includes("4.062"), false, id);
    assert.equal(html.includes("6.223"), false, id);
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
  assert.equal(labs.length, 8);
  for (const name of labs) {
    const html = read(path.join(course, "labs", name));
    assert.match(html, /does not run Python/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("02-python-engineering"), false);
  assert.equal(studio.includes("barbench.js"), false);
  const home = read(path.join(root, "courses.html"));
  assert.match(home, /courses\/02-python-engineering\/index\.html/);
  assert.match(home, /courses\/01-engineering-foundations\/index\.html/);
  assert.match(home, /studio\.html#\/push/);
  assert.equal(home.includes('data-state="development"'), false);
  assert.match(read(path.join(course, "labs", "arrays.html")), /id="width"/);
  assert.match(read(path.join(course, "labs", "roots.html")), /id="target"/);
  assert.match(read(path.join(course, "labs", "loops.html")), /id="width"/);
  assert.match(read(path.join(course, "labs", "plots.html")), /id="width"/);
});

test("the locked tie matches the JavaScript twin", () => {
  const tie = workedTie();
  assert.equal(tie.stress_mpa, 31.25);
  assert.equal(tie.elongation_mm, 0.375);
  const ran = spawnSync("python", ["-I", path.join(course, "python", "check_tie.py")], { encoding: "utf8" });
  assert.equal(ran.status, 0, ran.stderr);
  assert.match(ran.stdout, /stress_MPa 31\.25/);
  assert.match(ran.stdout, /elongation_mm 0\.375/);
  assert.match(ran.stdout, /mean_steel 83\.75/);
  assert.match(ran.stdout, /complete 5/);
  assert.match(ran.stdout, /rejected 1/);
});

test("course Python files run", { timeout: 180000 }, () => {
  const stdlib = [
    "exercises/lesson00_environment.py",
    "exercises/lesson00_packages.py",
    "exercises/lesson01_types.py",
    "exercises/lesson02_load_cases.py",
    "exercises/lesson03_functions.py",
    "exercises/lesson04_structures.py",
    "exercises/lesson05_float_equal.py",
    "exercises/lesson06_read_bars.py",
  ];
  for (const relative of stdlib) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8" });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const hidden = spawnSync("python", ["-I", path.join(course, "exercises/lesson05_hidden_zero.py")], { encoding: "utf8" });
  assert.equal(hidden.status, 0, hidden.stderr);
  assert.match(hidden.stdout, /^0\.0/);
  const weak = spawnSync("python", ["-I", path.join(course, "exercises/lesson11_weak_assert.py")], { encoding: "utf8" });
  assert.equal(weak.status, 0, weak.stderr);
  assert.match(weak.stdout, /equal False/);

  const scientific = [
    "exercises/lesson07_numpy_tie.py",
    "exercises/lesson08_plot_tie.py",
    "exercises/lesson09_scipy_small.py",
    "exercises/lesson10_pandas_bars.py",
    "solutions/lesson05_raise.py",
    "solutions/lesson06_read_bars.py",
    "solutions/axial_bar_study.py",
    "project/axial_bar_study.py",
  ];
  for (const relative of scientific) {
    const ran = spawnSync("python", [path.join(course, relative)], { encoding: "utf8", cwd: course });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const pytest = spawnSync("python", ["-m", "pytest"], { encoding: "utf8", cwd: course });
  assert.equal(pytest.status, 0, `${pytest.stdout}\n${pytest.stderr}`);
  assert.match(read(path.join(course, "lessons/11-testing.html")), /def test_tie_stress_is_31_25_megapascal/);
  assert.match(read(path.join(course, "tests/test_barbench.py")), /def test_tie_stress_is_31_25_megapascal/);
});

test("the hanger transfer loads locally and leaves the calculation to the learner", () => {
  const dir = path.join(course, "project", "transfer");
  const study = read(path.join(dir, "study.py"));
  const spec = read(path.join(dir, "test_hanger.py"));
  const readme = read(path.join(dir, "README.md"));
  const csv = read(path.join(dir, "hanger_bars.csv"));
  const lesson = read(path.join(course, "lessons", "13-project.html"));
  assert.match(study, /NotImplementedError/);
  assert.equal(study.includes("25.462963"), false);
  assert.equal(readme.includes("25.462963"), false);
  assert.match(spec, /pytest\.approx/);
  assert.match(spec, /abs=0\.01/);
  assert.match(readme, /python -m pytest project\\transfer\\test_hanger\.py/);
  assert.match(csv, /H6,steel,1\.5,14,22,,200/);
  assert.match(csv, /H7,steel,1\.2,0,20,8,200/);
  assert.match(csv, /H8,aluminium,1\.7,16,16,9,/);
  assert.match(lesson, /href="\.\.\/project\/transfer\/study\.py"/);
  assert.match(lesson, /does not run <code>study\.py<\/code>/);
  assert.equal(lesson.includes("25.462963"), false);
  assert.equal(lesson.includes("16.41"), false);
  const ran = spawnSync("python", [path.join(dir, "study.py")], { encoding: "utf8", cwd: course });
  assert.equal(ran.status, 0, `${ran.stdout}\n${ran.stderr}`);
  assert.match(ran.stdout, /H6 partial/);
  assert.match(ran.stdout, /force_kN/);
  assert.match(ran.stdout, /H7 rejected/);
  assert.match(ran.stdout, /positive/);
  assert.match(ran.stdout, /H8 partial/);
  assert.match(ran.stdout, /young_GPa/);
  assert.match(ran.stdout, /Not replaced with zero/);
  assert.match(ran.stdout, /member_report is still an exercise/);
  assert.match(ran.stdout, /hanger_stress\.png/);
  assert.equal(ran.stdout.includes("stress_mpa"), false);
  assert.equal(existsSync(path.join(dir, "samples", "hanger_stress.png")), false);
  const stress = (11 * 1000) / ((12 * 36) / 1e6) / 1e6;
  const elongation = ((stress * 1e6) / (200 * 1e9)) * 1.6 * 1000;
  assert.ok(Math.abs(stress - 25.462963) < 1e-6);
  assert.ok(Math.abs(elongation - 0.203704) < 1e-6);
  const passing = spawnSync(
    "python",
    ["-m", "pytest", "project/transfer/test_hanger.py", "-k", "not once_you_write", "-q"],
    { encoding: "utf8", cwd: course },
  );
  assert.equal(passing.status, 0, `${passing.stdout}\n${passing.stderr}`);
  const pending = spawnSync(
    "python",
    ["-m", "pytest", "project/transfer/test_hanger.py", "-k", "once_you_write", "-q"],
    { encoding: "utf8", cwd: course },
  );
  assert.notEqual(pending.status, 0);
  assert.match(`${pending.stdout}\n${pending.stderr}`, /NotImplementedError/);
});

test("notebooks execute away from the Academy page", { timeout: 120000 }, () => {
  for (const name of ["axial_bar.ipynb", "scientific_tie.ipynb"]) {
    const notebook = JSON.parse(read(path.join(course, "notebooks", name)));
    assert.match(JSON.stringify(notebook), /does not run Python/);
    const code = notebook.cells
      .filter((cell) => cell.cell_type === "code")
      .map((cell) => (Array.isArray(cell.source) ? cell.source.join("") : cell.source))
      .join("\n");
    const ran = spawnSync("python", ["-c", code], { encoding: "utf8", cwd: course });
    assert.equal(ran.status, 0, `${name}\n${ran.stdout}\n${ran.stderr}`);
  }
});
