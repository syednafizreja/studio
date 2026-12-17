import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import test from "node:test";
import { fileURLToPath } from "node:url";
import {
  MINI_PROJECT,
  WORKED_JOINT,
  add,
  addQuantities,
  cableVerdict,
  components2d,
  components3d,
  convertUnit,
  direction2d,
  direction3d,
  dot,
  equilibriumMeaning,
  formatForce,
  formatScientific,
  gradeNumeric,
  jointFromWords,
  magnitude,
  miniProject,
  parseForce,
  scale,
  scientificParts,
  sub,
  sum,
  systemReport,
  twoCableJoint,
  unit,
  vec,
  verbalCableAngles,
  weightN,
  workedJoint,
} from "../courses/01-engineering-foundations/js/foundations.js";

test("magnitude, addition, and the unit vector", () => {
  assert.equal(magnitude(vec(3, 4, 0)), 5);
  assert.equal(magnitude(vec(1, 2, 2)), 3);
  assert.deepEqual(add(vec(1, 2, 0), vec(3, 4, 1)), vec(4, 6, 1));
  assert.deepEqual(sub(vec(3, 4, 0), vec(1, 1, 0)), vec(2, 3, 0));
  assert.deepEqual(sum([vec(1, 0, 0), vec(0, 2, 0), vec(0, 0, 3)]), vec(1, 2, 3));
  assert.deepEqual(unit(vec(3, 0, 0)), vec(1, 0, 0));
  assert.equal(dot(vec(1, 0, 0), vec(0, 1, 0)), 0);
  assert.equal(dot(vec(1, 2, 3), vec(4, 5, 6)), 32);
  assert.throws(() => unit(vec(0, 0, 0)), RangeError);
});

test("plane components use theta from the positive x-axis", () => {
  const right = components2d(10, 0);
  const up = components2d(10, 90);
  const left = components2d(10, 180);
  const down = components2d(10, -90);
  const upRight = components2d(10, 30);
  const upLeft = components2d(10, 150);
  assert.ok(Math.abs(right.x - 10) < 1e-12);
  assert.ok(Math.abs(right.y) < 1e-12);
  assert.ok(Math.abs(up.x) < 1e-12);
  assert.ok(Math.abs(up.y - 10) < 1e-12);
  assert.ok(Math.abs(left.x + 10) < 1e-12);
  assert.ok(Math.abs(down.y + 10) < 1e-12);
  assert.ok(Math.abs(upRight.x - 10 * Math.cos(Math.PI / 6)) < 1e-12);
  assert.ok(Math.abs(upRight.y - 5) < 1e-12);
  assert.ok(upLeft.x < 0);
  assert.ok(upLeft.y > 0);
  assert.ok(Math.abs(magnitude(upLeft) - 10) < 1e-12);
  assert.ok(Math.abs(magnitude(components2d(10, 450)) - 10) < 1e-12);
  assert.ok(Math.abs(components2d(10, 450).y - 10) < 1e-12);
  assert.ok(Math.abs(direction2d(upLeft) - 150) < 1e-9);
});

test("lesson 03 does not treat 10 times 8.660 as 86.603", () => {
  const fx = components2d(10, 30).x;
  const unrounded = 10 * fx;
  assert.equal(formatForce(fx), "8.660");
  assert.equal(formatForce(unrounded), "86.603");
  assert.equal((10 * 8.66).toFixed(3), "86.600");
  assert.ok(Math.abs(unrounded - 100 * Math.cos(Math.PI / 6)) < 1e-9);
  const html = readFileSync(new URL("../courses/01-engineering-foundations/lessons/03-components.html", import.meta.url), "utf8");
  assert.equal(html.includes("10 × 8.660 + 0 × 5 = 86.603"), false);
  assert.match(html, /10 × 8\.660 \+ 0 × 5 = 86\.600/);
  assert.match(html, /10 × 8\.660 is not 86\.603/);
  assert.match(html, /86\.602540/);
});

test("three-dimensional components round-trip", () => {
  const alongX = components3d(10, 0, 0);
  const alongZ = components3d(10, 90, 0);
  const alongY = components3d(10, 0, 90);
  assert.ok(Math.abs(alongX.x - 10) < 1e-12);
  assert.ok(Math.abs(alongZ.z - 10) < 1e-12);
  assert.ok(Math.abs(alongY.y - 10) < 1e-12);
  const sample = components3d(8, 20, 35);
  const back = direction3d(sample);
  assert.ok(Math.abs(back.azimuthDeg - 20) < 1e-9);
  assert.ok(Math.abs(back.elevationDeg - 35) < 1e-9);
  assert.equal(direction3d(vec(0, 4, 0)).azimuthDeg, null);
  assert.ok(Math.abs(magnitude(sample) - 8) < 1e-12);
});

test("units stay inside one family", () => {
  assert.equal(convertUnit(10, "kN", "N"), 10000);
  assert.equal(convertUnit(2400, "mm", "m"), 2.4);
  assert.equal(convertUnit(5000, "N", "kN"), 5);
  assert.equal(convertUnit(250, "g", "kg"), 0.25);
  assert.throws(() => convertUnit(10, "kN", "mm"), /cannot convert kN to mm/);
  assert.deepEqual(addQuantities([{ value: 10, unit: "kN" }, { value: 2.5, unit: "kN" }]), {
    value: 12.5,
    unit: "kN",
  });
  assert.throws(() => addQuantities([{ value: 10, unit: "kN" }, { value: 2, unit: "m" }]), /cannot add m to kN/);
  assert.ok(Math.abs(weightN(50) - 490.5) < 1e-9);
  assert.throws(() => weightN(-1), RangeError);
});

test("scientific notation and parsing reject a bad entry", () => {
  assert.deepEqual(scientificParts(2400), { mantissa: 2.4, exponent: 3 });
  assert.deepEqual(scientificParts(1000), { mantissa: 1, exponent: 3 });
  const small = scientificParts(0.0024);
  assert.ok(Math.abs(small.mantissa - 2.4) < 1e-12);
  assert.equal(small.exponent, -3);
  assert.equal(formatScientific(10000, 1), "1.0 × 10^4");
  assert.equal(parseForce("  -2.5 "), -2.5);
  assert.equal(parseForce("1e3"), 1000);
  for (const bad of ["", "10kN", "ten", "Infinity", "NaN", "1+2", "--1"]) {
    assert.throws(() => parseForce(bad), Error, bad);
  }
  assert.throws(() => parseForce(10), TypeError);
});

test("the worked cable joint matches the hand algebra", () => {
  const angles = verbalCableAngles(WORKED_JOINT);
  assert.equal(angles.thetaADeg, 150);
  assert.equal(angles.thetaBDeg, 45);
  const load = 10;
  const cos30 = Math.sqrt(3) / 2;
  const sin30 = 0.5;
  const cos45 = Math.sqrt(2) / 2;
  const tensionB = load / ((sin30 * cos45) / cos30 + cos45);
  const tensionA = tensionB * (cos45 / cos30);
  const got = workedJoint();
  assert.ok(Math.abs(got.tensionA - tensionA) < 1e-12);
  assert.ok(Math.abs(got.tensionB - tensionB) < 1e-12);
  assert.ok(got.tensionA > 0);
  assert.ok(got.tensionB > 0);
  assert.ok(got.residualMagnitude < 1e-12);
  assert.equal(formatForce(got.tensionA), "7.321");
  assert.equal(formatForce(got.tensionB), "8.966");
  assert.equal(cableVerdict(got.tensionA), "tension");
  const horizontal = got.forceA.x + got.forceB.x;
  const vertical = got.forceA.y + got.forceB.y - load;
  assert.ok(Math.abs(horizontal) < 1e-12);
  assert.ok(Math.abs(vertical) < 1e-12);
});

test("a steeper cable and a doubled load move the worked joint as the algebra requires", () => {
  const steeper = twoCableJoint({ loadKN: 10, thetaADeg: 150, thetaBDeg: 60 });
  assert.ok(Math.abs(steeper.tensionA - 5) < 1e-12);
  assert.ok(Math.abs(steeper.tensionB - 5 * Math.sqrt(3)) < 1e-12);
  assert.ok(steeper.tensionA < workedJoint().tensionA);
  assert.ok(steeper.tensionB < workedJoint().tensionB);
  const doubled = twoCableJoint({ loadKN: 20, thetaADeg: 150, thetaBDeg: 45 });
  assert.ok(Math.abs(doubled.tensionA - 2 * workedJoint().tensionA) < 1e-12);
  assert.ok(Math.abs(doubled.tensionB - 2 * workedJoint().tensionB) < 1e-12);
});

test("parallel cables and a negative load are rejected", () => {
  assert.throws(() => twoCableJoint({ loadKN: 10, thetaADeg: 90, thetaBDeg: 90 }), RangeError);
  assert.throws(() => twoCableJoint({ loadKN: -1, thetaADeg: 150, thetaBDeg: 45 }), RangeError);
  assert.throws(() => twoCableJoint({ loadKN: 10, thetaADeg: "150", thetaBDeg: 45 }), TypeError);
  const compression = twoCableJoint({ loadKN: 10, thetaADeg: 60, thetaBDeg: 45 });
  assert.equal(cableVerdict(compression.tensionB), "compression");
  assert.ok(compression.residualMagnitude < 1e-9);
});

test("the symmetric joint and the mini project balance", () => {
  const symmetric = twoCableJoint({ loadKN: 5, thetaADeg: 135, thetaBDeg: 45 });
  assert.ok(Math.abs(symmetric.tensionA - 5 / Math.sqrt(2)) < 1e-12);
  assert.ok(Math.abs(symmetric.tensionB - symmetric.tensionA) < 1e-12);
  assert.equal(formatForce(symmetric.tensionA), "3.536");
  const mini = miniProject();
  assert.equal(MINI_PROJECT.loadKN, 8);
  assert.equal(verbalCableAngles(MINI_PROJECT).thetaADeg, 140);
  assert.equal(verbalCableAngles(MINI_PROJECT).thetaBDeg, 60);
  assert.ok(mini.tensionA > 0);
  assert.ok(mini.tensionB > 0);
  assert.ok(mini.residualMagnitude < 1e-12);
  assert.equal(cableVerdict(mini.tensionA), "tension");
});

test("the laboratory report is the vector sum, not a separate label", () => {
  const report = systemReport([
    { name: "Cable A", ...components2d(10, 30) },
    { name: "Load", ...vec(0, -10, 0) },
  ]);
  assert.equal(report.vectors[0].name, "Cable A");
  assert.ok(Math.abs(report.resultant.x - report.vectors[0].components.x) < 1e-12);
  assert.ok(Math.abs(report.resultantMagnitude - magnitude(report.resultant)) < 1e-12);
  assert.match(equilibriumMeaning(0), /not a statement that a structure is safe/);
  assert.match(equilibriumMeaning(2), /do not cancel/);
  const graded = gradeNumeric("7.32", workedJoint().tensionA, 0.01);
  assert.equal(graded.ok, true);
  assert.equal(gradeNumeric("4", workedJoint().tensionA, 0.05).ok, false);
});

test("the displayed joint strings are produced by the calculation", () => {
  const got = workedJoint();
  const report = systemReport([
    { name: "Cable A", ...got.forceA },
    { name: "Cable B", ...got.forceB },
    { name: "Load", ...got.load },
  ]);
  assert.equal(formatForce(report.residual.x), "0.000");
  assert.equal(formatForce(report.residual.y), "0.000");
  assert.match(equilibriumMeaning(report.residualMagnitude), /forces cancel/);
  const scaled = scale(got.forceA, 1);
  assert.deepEqual(scaled, got.forceA);
});

test("Python prints the same joint, units, and magnitude", () => {
  const script = fileURLToPath(new URL("../courses/01-engineering-foundations/python/check_agreement.py", import.meta.url));
  const ran = spawnSync("python", ["-I", script], { encoding: "utf8" });
  if (ran.error) throw ran.error;
  assert.equal(ran.status, 0, ran.stderr);
  const got = JSON.parse(ran.stdout);
  const worked = workedJoint();
  const mini = miniProject();
  assert.ok(Math.abs(got.tensionA - worked.tensionA) < 1e-9);
  assert.ok(Math.abs(got.tensionB - worked.tensionB) < 1e-9);
  assert.ok(got.residual < 1e-9);
  assert.ok(Math.abs(got.miniA - mini.tensionA) < 1e-9);
  assert.ok(Math.abs(got.miniB - mini.tensionB) < 1e-9);
  assert.ok(got.miniResidual < 1e-9);
  assert.equal(got.magnitude345, 5);
  assert.ok(Math.abs(got.fx30 - components2d(10, 30).x) < 1e-12);
  assert.ok(Math.abs(got.fy30 - components2d(10, 30).y) < 1e-12);
  assert.equal(got.kNtoN, 10000);
  assert.equal(got.mmToM, 2.4);
  assert.ok(Math.abs(got.weight50 - weightN(50)) < 1e-12);
  assert.equal(got.formatA, formatForce(worked.tensionA));
  assert.equal(got.formatB, formatForce(worked.tensionB));
});

test("jointFromWords is the only route from the spoken angles", () => {
  const direct = jointFromWords(WORKED_JOINT);
  assert.equal(direct.thetaADeg, 150);
  assert.equal(direct.thetaBDeg, 45);
  assert.throws(() => verbalCableAngles({ aboveNegativeXDeg: 180, abovePositiveXDeg: 45 }), RangeError);
});
