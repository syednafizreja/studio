import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/06-computational-geometry/js/geometry.js";
import { problems } from "../src/learn/bank-06.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/06-computational-geometry/", import.meta.url));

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
  assert.equal(problems.length, 16);
  assert.deepEqual(problems.map((item) => item.lessonId), [
    "00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15",
  ]);
});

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
    assert.match(html, /academy-course-06/);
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
  assert.equal(studio.includes("06-computational-geometry"), false);
  assert.equal(studio.includes("geometry.js"), false);
  const home = read(path.join(root, "index.html"));
  assert.match(home, /courses\/06-computational-geometry\/index\.html/);
  assert.match(home, /courses\/05-statics-structural-mechanics\/index\.html/);
  assert.match(home, /It is not open/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.equal(home.includes("Partly open"), false);
  assert.equal(home.includes('data-state="development"'), false);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.ok(Math.abs(js.member_length_m - Math.sqrt(52)) < 1e-9);
  assert.equal(js.arch_radius_m, 5);
  assert.equal(js.parabola_kappa_per_m, 0.25);
  assert.equal(js.bezier_y_m, 2);
  assert.equal(js.bspline_y_m, 3);
  assert.equal(js.shell_crown_m, 1.2);
  assert.ok(Math.abs(js.shell_k1_per_m - (-0.15)) < 1e-9);
  assert.ok(Math.abs(js.shell_K - 0.04) < 1e-9);
  assert.equal(js.coarse_nodes, 20);
  assert.equal(js.coarse_triangles, 24);
  assert.equal(js.coarse_euler, 1);
  assert.equal(js.fine_nodes, 63);
  assert.ok(Math.abs(js.chord_error_coarse_m - 0.075) < 1e-12);
  assert.equal(js.shell_normal_y, 1);
  const ran = spawnSync("python", [path.join(course, "python", "check_course.py")], { encoding: "utf8" });
  assert.equal(ran.status, 0, ran.stderr);
  const py = JSON.parse(ran.stdout);
  const keys = Object.keys(js).sort();
  assert.deepEqual(Object.keys(py).sort(), keys);
  for (const key of keys) {
    assert.ok(Math.abs(js[key] - py[key]) < 1e-9, `${key} js ${js[key]} py ${py[key]}`);
  }
});

test("course Python files run", { timeout: 180000 }, () => {
  const stdlib = [
    "exercises/coordinates.py",
    "exercises/transforms.py",
    "exercises/intersections.py",
    "exercises/curves.py",
    "exercises/curvature.py",
    "exercises/surfaces.py",
    "exercises/parameters.py",
    "exercises/mesh_counts.py",
    "exercises/mesh_quality.py",
    "exercises/export_mesh.py",
    "exercises/gmsh_panel.py",
    "exercises/gmsh_shell.py",
    "solutions/hand_checks.py",
    "project/shell_study.py",
    "python/check_course.py",
  ];
  for (const relative of stdlib) {
    const isolated = relative.startsWith("python/") || relative.includes("numpy") ? [] : ["-I"];
    const ran = spawnSync("python", [...isolated, path.join(course, relative)], { encoding: "utf8" });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  for (const relative of ["exercises/numpy_grid.py", "exercises/scipy_curve.py", "exercises/plot_shell.py"]) {
    const ran = spawnSync("python", [path.join(course, relative)], { encoding: "utf8", cwd: course });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  assert.equal(existsSync(path.join(course, "samples", "shell.svg")), true);
  const pytest = spawnSync("python", ["-m", "pytest"], { encoding: "utf8", cwd: course });
  assert.equal(pytest.status, 0, `${pytest.stdout}\n${pytest.stderr}`);
});

test("the notebook executes away from the Academy page", () => {
  const notebook = JSON.parse(read(path.join(course, "notebooks", "shell_geometry.ipynb")));
  assert.match(JSON.stringify(notebook), /does not run Python/);
  const code = notebook.cells
    .filter((cell) => cell.cell_type === "code")
    .map((cell) => (Array.isArray(cell.source) ? cell.source.join("") : cell.source))
    .join("\n");
  const ran = spawnSync("python", ["-c", code], { encoding: "utf8", cwd: course });
  assert.equal(ran.status, 0, `${ran.stdout}\n${ran.stderr}`);
});
