import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { components2d, formatForce, workedJoint } from "../courses/01-engineering-foundations/js/foundations.js";
import {
  degreeBugReport,
  gradeLayers,
  gradeMillimetres,
  jointBoard,
  lesson05Trace,
  lesson06Trace,
  loadDirection,
  predictHorizontal,
  resolutionBoard,
  unitBoard,
  vectorBoard,
} from "../courses/01-engineering-foundations/js/teach.js";
import { workedTie } from "../courses/02-python-engineering/js/barbench.js";
import {
  assertionResult,
  bisect,
  gradeGit,
  loadCaseLabels,
  meanForce,
  memberReview,
  readBarCsv,
  stressOrReject,
  tieCurve,
} from "../courses/02-python-engineering/js/teach.js";

const root = fileURLToPath(new URL("..", import.meta.url));

test("unit conversions and weight use the shared factors", () => {
  const board = unitBoard({ lengthM: 1, forceKN: 1, massKg: 50 });
  assert.equal(board.mm, 1000);
  assert.equal(board.newtons, 1000);
  assert.equal(board.weightN, 50 * 9.81);
  assert.equal(gradeMillimetres("").ok, false);
  assert.match(gradeMillimetres("").message, /empty box/);
  assert.equal(gradeMillimetres("0.2").ok, true);
  assert.equal(gradeMillimetres("205").ok, false);
  assert.equal(gradeMillimetres("200").message.includes("0.2"), false);
});

test("the vector readout and the component formula are one calculation", () => {
  const arrow = vectorBoard(6, 8);
  assert.equal(arrow.magnitude, 10);
  assert.equal(arrow.angle, 53.13010235415598);
  const flat = resolutionBoard(10, 0);
  const up = resolutionBoard(10, 90);
  assert.equal(formatForce(flat.fx), formatForce(components2d(10, 0).x));
  assert.ok(Math.abs(up.fx) < 1e-12);
  assert.equal(formatForce(up.fy), "10.000");
  const left = resolutionBoard(10, 180);
  assert.ok(left.fx < 0);
  const turn = resolutionBoard(10, 360);
  assert.ok(Math.abs(turn.fx - flat.fx) < 1e-9);
  assert.ok(Math.abs(turn.fy - flat.fy) < 1e-9);
  const predicted = predictHorizontal("down");
  assert.equal(predicted.ok, true);
  assert.equal(predictHorizontal("up").ok, false);
});

test("the joint panel balances, and the degree bug is not the worked joint", () => {
  const panel = jointBoard({ loadKN: 6, aboveNegativeXDeg: 20, abovePositiveXDeg: 50 });
  assert.equal(panel.ok, true);
  assert.ok(panel.joint.residualMagnitude < 1e-9);
  assert.notEqual(formatForce(panel.joint.tensionA), formatForce(workedJoint().tensionA));
  const worked = jointBoard({ loadKN: 10, aboveNegativeXDeg: 30, abovePositiveXDeg: 45 });
  assert.equal(formatForce(worked.joint.tensionA), "7.321");
  assert.equal(formatForce(worked.joint.tensionB), "8.966");
  const bug = degreeBugReport();
  assert.equal(bug.different, true);
  assert.equal(String(bug.wrongA).includes("7.321"), false);
  const move = loadDirection(10, 12);
  assert.equal(move.up, true);
  const parallel = jointBoard({ loadKN: 6, aboveNegativeXDeg: 10, abovePositiveXDeg: 170 });
  assert.equal(parallel.ok, false);
});

test("sorting and traces stay tied to the lesson files", () => {
  const graded = gradeLayers({
    sag: "physical",
    pieces: "model",
    add: "computation",
    break: "evidence",
    wind: "model",
    file: "computation",
  });
  assert.equal(graded.every((row) => row.state === "pass"), true);
  assert.equal(gradeLayers({ sag: "evidence" })[0].state, "miss");
  assert.match(lesson05Trace()[2].after, /490\.5 N/);
  assert.match(lesson06Trace().map((step) => step.line).join("\n"), /det = cos_a \* sin_b - cos_b \* sin_a/);
  assert.match(lesson06Trace()[4].after, /7\.321 kN/);
});

test("course 02 panels reject missing data and keep the tie stresses", () => {
  const parsed = readBarCsv("name,force_kN\nT1,25\nT2,\nT3,12\n");
  assert.equal(parsed.kept.length, 2);
  assert.equal(parsed.rejected.length, 1);
  assert.equal(parsed.rejected[0].reason.includes("zero"), true);
  assert.equal(meanForce(parsed.kept), 18.5);
  const blank = memberReview({ name: "T9", force_kN: Number.NaN, length_m: 1, width_mm: 10, depth_mm: 10, material: "steel", young_GPa: 200 });
  assert.equal(blank.ok, false);
  assert.equal(stressOrReject(0, 10).ok, false);
  assert.equal(stressOrReject(0, 10).message.includes("zero"), true);
  const curve = tieCurve();
  const labels = loadCaseLabels();
  assert.equal(curve.length, 6);
  assert.equal(curve[0].stress_mpa, labels[0].stress_mpa);
  const stretched = curve.map((point) => point.stress_mpa);
  assert.deepEqual(stretched, tieCurve().map((point) => point.stress_mpa));
  const root = bisect(20);
  assert.ok(Math.abs(root.at(-1).mid - Math.SQRT2) < 1e-4);
  const tie = workedTie();
  assert.equal(assertionResult(tie.stress_mpa, tie.stress_mpa, 1e-9).pass, true);
  assert.equal(assertionResult(tie.stress_mpa, tie.stress_mpa + 5, 1e-6).pass, false);
  assert.equal(gradeGit(["edit", "stage", "commit", "push"]), true);
  assert.equal(gradeGit(["push", "edit", "stage", "commit"]), false);
});

test("every foundation lesson and laboratory mounts one panel", () => {
  const expected = {
    "courses/01-engineering-foundations/lessons": ["layers", "units", "vector", "resolve", "joint", "trace", "codejoint", "bug", "rubric"],
    "courses/02-python-engineering/lessons": ["environment", "types", "flow", "functions", "records", "debug", "files", "array", "plot", "root", "table", "tests", "git", "study"],
  };
  for (const [folder, widgets] of Object.entries(expected)) {
    const files = readdirSync(path.join(root, folder)).filter((name) => name.endsWith(".html")).sort();
    assert.equal(files.length, widgets.length, folder);
    files.forEach((name, index) => {
      const html = readFileSync(path.join(root, folder, name), "utf8");
      assert.match(html, new RegExp(`data-beginner="${widgets[index]}"`), name);
      assert.equal(html.includes("\u2014"), false, name);
    });
  }
  const labs = {
    "courses/01-engineering-foundations/labs/vectors.html": "vector",
    "courses/02-python-engineering/labs/loops.html": "flow",
    "courses/02-python-engineering/labs/functions.html": "functions",
    "courses/02-python-engineering/labs/arrays.html": "array",
    "courses/02-python-engineering/labs/matrices.html": "springs",
    "courses/02-python-engineering/labs/roots.html": "root",
    "courses/02-python-engineering/labs/sweep.html": "flow",
    "courses/02-python-engineering/labs/tolerance.html": "tests",
    "courses/02-python-engineering/labs/plots.html": "plot",
  };
  for (const [file, widget] of Object.entries(labs)) {
    const html = readFileSync(path.join(root, file), "utf8");
    assert.match(html, new RegExp(`data-beginner="${widget}"`));
    assert.match(html, /does not run Python|Python is not running/);
  }
});
