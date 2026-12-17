import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { snapshot } from "../courses/05-statics-structural-mechanics/js/statics.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const course = fileURLToPath(new URL("../courses/05-statics-structural-mechanics/", import.meta.url));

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
    assert.match(html, /academy-course-05/);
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
  assert.equal(labs.length, 14);
  for (const name of labs) {
    const html = read(path.join(course, "labs", name));
    assert.match(html, /does not run Python/);
    assert.match(html, /src="\.\.\/js\/labs\.js"/);
    if (["supports.html", "fbd.html", "equilibrium.html", "joints.html", "sections.html", "frame.html", "bending.html", "axial.html", "section.html", "deflection.html"].includes(name)) {
      assert.match(html, /<input /, name);
    }
  }
  const diagrams = read(path.join(course, "labs", "shear-moment.html"));
  assert.match(diagrams, /id="load"/);
  assert.match(diagrams, /id="station"/);
  const drawing = read(path.join(course, "js", "labs.js"));
  assert.match(drawing, /shearPointN\(place, "left", loadN\)/);
  assert.equal(drawing.includes("shearBase - 8 * 4"), false);
  const studio = read(path.join(root, "studio.html"));
  assert.equal(studio.includes("05-statics-structural-mechanics"), false);
  assert.equal(studio.includes("statics.js"), false);
  const home = read(path.join(root, "courses.html"));
  assert.match(home, /courses\/05-statics-structural-mechanics\/index\.html/);
  assert.match(home, /courses\/04-linear-algebra-numerical-methods\/index\.html/);
  assert.equal(home.includes('data-state="partial"'), false);
  assert.equal(home.includes("Partly open"), false);
  assert.equal(home.includes('data-state="development"'), false);
});

test("the classroom snapshot matches the JavaScript twin", () => {
  const js = snapshot();
  assert.equal(js.reaction_left_kN, 8);
  assert.equal(js.reaction_right_kN, 4);
  assert.equal(js.moment_peak_kNm, 16);
  assert.equal(js.rafter_compression_kN, 7.5);
  assert.equal(js.chord_kN, 4.5);
  assert.equal(js.tie_kN, 20);
  assert.equal(js.boom_compression_kN, 16);
  assert.equal(js.bar_stress_MPa, 80);
  assert.equal(js.beam_indeterminacy_bending, 2);
  assert.ok(Math.abs(js.bending_stress_MPa - 48) < 1e-9);
  assert.ok(Math.abs(js.shear_stress_MPa - 1.2) < 1e-9);
  assert.ok(Math.abs(js.deflection_at_load_mm - 6.4) < 1e-9);
  assert.ok(Math.abs(js.deflection_at_4m_mm - 5.6) < 1e-9);
  assert.equal(js.force_residual_N, 0);
  assert.equal(js.bar_energy_J, 16);
  assert.equal(js.zero_force_kN, 0);
  assert.equal(js.collinear_third_kN, 0);
  assert.ok(Math.abs(js.contraflexure_m - 3) < 1e-9);
  assert.ok(Math.abs(js.cantilever_tip_mm - 4.8) < 1e-9);
  assert.ok(Math.abs(js.truss_apex_mm - 0.57) < 1e-9);
  assert.ok(Math.abs(js.shaft_shear_MPa - 15.915494309189533) < 1e-9);
  assert.ok(Math.abs(js.euler_free_kN * 4 - js.euler_pinned_kN) < 1e-9);
  const ran = spawnSync("python", ["-I", path.join(course, "python", "check_course.py")], { encoding: "utf8" });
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
    "exercises/reactions.py",
    "exercises/truss_joints.py",
    "exercises/shear_moment.py",
    "exercises/frame_bracket.py",
    "exercises/axial_bar.py",
    "exercises/bending_stress.py",
    "exercises/deflection.py",
    "exercises/torsion.py",
    "exercises/euler_column.py",
    "exercises/energy_bar.py",
    "exercises/shear_sign_bug.py",
    "exercises/plot_beam.py",
    "solutions/shear_sign_fixed.py",
    "project/determinate_study.py",
  ];
  for (const relative of stdlib) {
    const ran = spawnSync("python", ["-I", path.join(course, relative)], { encoding: "utf8" });
    assert.equal(ran.status, 0, `${relative}\n${ran.stdout}\n${ran.stderr}`);
  }
  const scipy = spawnSync("python", [path.join(course, "exercises/elastic_curve_scipy.py")], { encoding: "utf8", cwd: course });
  assert.equal(scipy.status, 0, `${scipy.stdout}\n${scipy.stderr}`);
  const numpy = spawnSync("python", [path.join(course, "exercises/numpy_equilibrium.py")], { encoding: "utf8", cwd: course });
  assert.equal(numpy.status, 0, `${numpy.stdout}\n${numpy.stderr}`);
  const pytest = spawnSync("python", ["-m", "pytest"], { encoding: "utf8", cwd: course });
  assert.equal(pytest.status, 0, `${pytest.stdout}\n${pytest.stderr}`);
});

test("bending requires the moment diagram and does not require the next lesson", () => {
  const bending = read(path.join(course, "lessons", "09-bending.html"));
  const deflection = read(path.join(course, "lessons", "10-deflection.html"));
  assert.match(bending, /Lesson 06, for the moment diagram/);
  assert.match(bending, /Deflection is lesson 10, and it uses this result/);
  assert.equal(bending.includes("Lessons 06 and 10."), false);
  assert.match(deflection, /lesson 09 for I/);
});

test("notebooks execute away from the Academy page", () => {
  for (const name of ["beam_and_truss.ipynb", "stress_and_deflection.ipynb"]) {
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
