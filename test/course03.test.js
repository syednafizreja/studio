import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/03-calculus-differential-equations/js/maths.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/03-calculus-differential-equations/", import.meta.url));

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

test("sixteen lessons teach the same sections", () => {
  for (let n = 0; n < 16; n += 1) {
    const id = String(n).padStart(2, "0");
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`) && name.endsWith(".html"));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-03/);
    for (const [anchor, title] of REQUIRED) {
      assert.match(html, new RegExp(`<h2 id="${anchor}">${title}</h2>`), `${id} ${title}`);
    }
    assert.equal(html.includes("\u2014"), false, id);
    assert.equal(html.includes("\u2013"), false, id);
    assert.equal(html.includes("/="), false, `${id} uses /= for not-equal`);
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
  assert.equal(labs.length, 10);
  for (const name of labs) {
    const html = read(path.join(course, "labs", name));
    assert.match(html, /does not run Python/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("03-calculus-differential-equations"), false);
  assert.equal(studio.includes("maths.js"), false);
  const home = read(path.join(root, "courses.html"));
  assert.match(home, /courses\/03-calculus-differential-equations\/index\.html/);
  assert.match(home, /courses\/02-python-engineering\/index\.html/);
  assert.match(home, /courses\/01-engineering-foundations\/index\.html/);
  assert.match(home, /studio\.html#\/push/);
  assert.equal(home.includes('data-state="development"'), false);
  assert.match(read(path.join(course, "labs", "timestep.html")), /id="steps"/);
  assert.equal(read(path.join(course, "labs", "timestep.html")).includes("No slider"), false);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.equal(js.dimensions_ok, 1);
  assert.ok(js.rk4_period_error < 1e-8);
  assert.ok(js.euler_period_error > js.rk4_period_error);
  assert.ok(js.euler_energy_ratio > 1);
  assert.ok(Math.abs(js.simpson_cubic_exact - 1 / 3) < 1e-12);
  assert.ok(Math.abs(js.trapezoid_two_panels - 0.375) < 1e-12);
  assert.ok(Math.abs(js.trapezoid_two_panels - 1 / 3) > 0.01);
  const ran = spawnSync("python", ["-I", path.join(course, "python", "check_course.py")], { encoding: "utf8" });
  assert.equal(ran.status, 0, ran.stderr);
  const py = JSON.parse(ran.stdout);
  const keys = Object.keys(js).sort();
  assert.deepEqual(Object.keys(py).sort(), keys);
  for (const key of keys) {
    assert.ok(Math.abs(js[key] - py[key]) < 1e-12, key);
  }
});

test("course Python files run", { timeout: 180000 }, () => {
  const stdlib = [
    "exercises/functions_eval.py",
    "exercises/numerical_diff.py",
    "exercises/numerical_integral.py",
    "exercises/partial_diff.py",
    "exercises/newton_root.py",
    "exercises/euler_ivp.py",
    "exercises/rk4_ivp.py",
    "exercises/oscillator_response.py",
    "exercises/error_comparison.py",
    "exercises/timestep_convergence.py",
    "project/oscillator_study.py",
    "solutions/oscillator_study.py",
  ];
  for (const relative of stdlib) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8" });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const scipy = spawnSync("python", [path.join(course, "exercises/scipy_oscillator.py")], { encoding: "utf8", cwd: course });
  assert.equal(scipy.status, 0, `${scipy.stdout}\n${scipy.stderr}`);
  const pytest = spawnSync("python", ["-m", "pytest"], { encoding: "utf8", cwd: course });
  assert.equal(pytest.status, 0, `${pytest.stdout}\n${pytest.stderr}`);
});

test("notebooks execute away from the Academy page", { timeout: 120000 }, () => {
  for (const name of ["derivatives_and_integrals.ipynb", "oscillator.ipynb"]) {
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
