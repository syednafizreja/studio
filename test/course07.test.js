import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/07-finite-element-methods/js/fem.js";
import { problems } from "../src/learn/bank-07.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/07-finite-element-methods/", import.meta.url));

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
  assert.equal(problems.length, 17);
  assert.deepEqual(problems.map((item) => item.lessonId), [
    "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16",
  ]);
});

test("seventeen lessons teach the same sections", () => {
  for (let n = 0; n < 17; n += 1) {
    const id = String(n).padStart(2, "0");
    const files = readdirSync(path.join(course, "lessons")).filter((name) => name.startsWith(`${id}-`) && name.endsWith(".html"));
    assert.equal(files.length, 1, id);
    const html = read(path.join(course, "lessons", files[0]));
    assert.match(html, new RegExp(`data-lesson="${id}"`));
    assert.match(html, /src="\.\.\/js\/course\.js"/);
    assert.match(html, /does not run Python/);
    assert.match(html, /not a certificate/);
    assert.match(html, /academy-course-07/);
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
  }
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("07-finite-element-methods"), false);
  assert.equal(studio.includes("fem.js"), false);
  const home = read(path.join(root, "courses.html"));
  assert.match(home, /courses\/07-finite-element-methods\/index\.html/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.equal(home.includes('data-state="development"'), false);
  for (const name of ["stiffness.html", "discrete.html", "assembly.html", "boundary.html"]) {
    assert.match(read(path.join(course, "labs", name)), /id="force"/, name);
  }
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.equal(js.bar_nodes, 3);
  assert.ok(Math.abs(js.bar_extension_m - 0.0008) < 1e-12);
  assert.ok(Math.abs(js.bar_stress_pa - 80e6) < 1);
  assert.ok(Math.abs(js.beam_down_m - 0.0064) < 1e-9);
  assert.ok(Math.abs(js.beam_moment_n_m - 16000) < 1e-4);
  assert.ok(Math.abs(js.wrong_load_node_n - 12000) < 1e-6);
  assert.ok(Math.abs(js.quadratic_one_point_error - 2 / 3) < 1e-12);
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
    "exercises/governing.py",
    "exercises/weak_form.py",
    "exercises/shapes.py",
    "exercises/stiffness.py",
    "exercises/assembly.py",
    "exercises/boundary.py",
    "exercises/truss.py",
    "exercises/beam.py",
    "exercises/quadrature.py",
    "exercises/continuum.py",
    "exercises/cst.py",
    "exercises/mesh.py",
    "exercises/architecture.py",
    "exercises/verification.py",
    "exercises/limitations.py",
    "exercises/checklist.py",
    "solutions/hand_checks.py",
    "solutions/benchmarks.py",
    "project/solver_study.py",
    "python/check_course.py",
    "python/bench_beam.py",
    "python/examples/bar_end_load.py",
    "python/examples/truss_triangle.py",
    "python/examples/cst_patch.py",
    "python/examples/solver_agreement.py",
    "python/examples/gmsh_rectangle.py",
  ];
  for (const relative of stdlib) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8" });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const pytest = spawnSync("python", ["-m", "pytest"], { encoding: "utf8", cwd: course });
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

test("the braced NiTi figure is a stored reference, not a solver run", () => {
  const solving = read(path.join(course, "lessons", "06-solving.html"));
  const truss = read(path.join(course, "lessons", "07-truss.html"));
  const figure = read(path.join(course, "js", "niti-truss.js"));
  const reference = read(path.join(course, "js", "niti-reference.js"));
  assert.match(solving, /consistent tangent/);
  assert.match(solving, /material nonlinearity with linear geometry/);
  assert.match(truss, /id="niti-truss-figure"/);
  assert.match(truss, /src="\.\.\/js\/niti-truss\.js"/);
  assert.match(truss, /does not run the solver/);
  assert.match(truss, /31277\.761458488865/);
  assert.match(figure, /does not run OpenSees or C\+\+/);
  assert.match(reference, /This page does not run OpenSees or C\+\+/);
  assert.equal(truss.includes("\u2014"), false);
  assert.equal(figure.includes("\u2014"), false);
});
