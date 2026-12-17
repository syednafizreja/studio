import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { LESSONS as manuscriptLessons, snapshot as manuscript } from "../courses/15-scientific-research-publication/js/manuscript.js";
import { LESSONS as specialisationLessons, snapshot as specialisation } from "../courses/16-research-specialisations/js/specialisation.js";

const root = fileURLToPath(new URL("..", import.meta.url));

function walk(dir) {
  const found = [];
  for (const name of readdirSync(dir)) {
    if (name === "__pycache__" || name === ".pytest_cache") continue;
    const full = path.join(dir, name);
    if (statSync(full).isDirectory()) found.push(...walk(full));
    else found.push(full);
  }
  return found;
}

function read(file) {
  return readFileSync(file, "utf8");
}

test("Courses 15 and 16 load a lesson list before any check", () => {
  assert.equal(manuscriptLessons.length, 8);
  assert.equal(specialisationLessons.length, 8);
  assert.equal(manuscriptLessons[0][0], "00");
  assert.equal(specialisationLessons[0][0], "00");
  const course15 = read(path.join(root, "courses/15-scientific-research-publication/js/course.js"));
  const course16 = read(path.join(root, "courses/16-research-specialisations/js/course.js"));
  assert.match(course15, /import \{ LESSONS,/);
  assert.match(course16, /import \{ LESSONS,/);
  assert.equal(course15.includes("lesson.id === id"), false);
  assert.equal(course16.includes("lesson.id === id"), false);
});

test("the manuscript beam matches the Python twin", () => {
  const js = manuscript();
  assert.equal(js.reaction_N, 48000);
  assert.equal(js.moment_Nm, 96000);
  assert.equal(js.stress_MPa, 72);
  assert.ok(Math.abs(js.deflection_m - 8 / 525) < 1e-12);
  const run = spawnSync("python", ["-I", "python/manuscript.py"], {
    cwd: path.join(root, "courses/15-scientific-research-publication"),
    encoding: "utf8",
  });
  assert.equal(run.status, 0, run.stderr);
  const py = JSON.parse(run.stdout);
  assert.equal(py.reaction_N, js.reaction_N);
  assert.equal(py.moment_Nm, js.moment_Nm);
  assert.equal(py.stress_MPa, js.stress_MPa);
  assert.ok(Math.abs(py.deflection_m - js.deflection_m) < 1e-9);
});

test("the stored carbon marks match the Python rounding", () => {
  const js = specialisation();
  assert.equal(js.whole_percent, 5.7);
  assert.equal(js.floor_percent, 14.3);
  assert.equal(js.lighter_buildings, 32);
  assert.equal(js.shake_table_tests, 0);
  assert.equal(js.field_measurements, 0);
  const run = spawnSync("python", ["-I", "python/specialisation.py"], {
    cwd: path.join(root, "courses/16-research-specialisations"),
    encoding: "utf8",
  });
  assert.equal(run.status, 0, run.stderr);
  const py = JSON.parse(run.stdout);
  assert.equal(py.whole_percent, 5.7);
  assert.equal(py.floor_percent, 14.3);
});

test("pathways 11 and 12 stay inside their claims", () => {
  for (const folder of ["15-scientific-research-publication", "16-research-specialisations"]) {
    const course = path.join(root, "courses", folder);
    for (const file of walk(course)) {
      if (!file.endsWith(".html") && !file.endsWith(".js") && !file.endsWith(".py") && !file.endsWith(".md")) continue;
      const text = read(file);
      assert.equal(text.includes("\u2014"), false, file);
      assert.equal(text.includes("\u2013"), false, file);
    }
    const index = read(path.join(course, "index.html"));
    assert.match(index, /data-lesson="index"/);
    assert.match(index, /not a certificate/);
    assert.equal(index.includes("Pathways 11 and 12 stay planned"), false);
  }
  const publication = read(path.join(root, "courses/15-scientific-research-publication/index.html"));
  assert.match(publication, /Publication is not offered/);
  const special = read(path.join(root, "courses/16-research-specialisations/index.html"));
  assert.match(special, /not rerun/);
});
