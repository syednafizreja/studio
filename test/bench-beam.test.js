/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import test from "node:test";
import { fileURLToPath } from "node:url";

import { benchReactionSolve } from "../courses/04-linear-algebra-numerical-methods/js/linalg.js";
import { revealCheck, applyAttempt } from "../src/learn/engine.js";
import { judgeSide } from "../src/learn/judge.js";
import { transfer as transfer03 } from "../src/learn/bank-03.js";
import { transfer as transfer04 } from "../src/learn/bank-04.js";
import { transfer as transfer05 } from "../src/learn/bank-05.js";
import { transfer as transfer06 } from "../src/learn/bank-06.js";
import { transfer as transfer07 } from "../src/learn/bank-07.js";
import {
  consistentUniformLoad,
  eulerBernoulliStiffness,
  exactUdlDown,
  hermiteShape,
  udlAt,
  udlDownM,
  udlFieldReport,
  udlMomentNm,
} from "../courses/07-finite-element-methods/js/fem.js";
import {
  BENCH,
  benchAccumulatedN,
  benchDeflectionDownM,
  benchEquilibrium,
  benchFlexuralRigidityNm2,
  benchMidspanDownM,
  benchMomentNm,
  benchReactionN,
  benchSecondMomentM4,
  benchShearN,
  benchStations,
  benchTotalLoadN,
} from "../src/mechanics/bench-beam.js";

test("the shared beam is one equilibrium, one curve, and one analytical deflection", () => {
  const reaction = BENCH.intensity_N_per_m * BENCH.length_m / 2;
  assert.equal(benchReactionN(), reaction);
  assert.equal(benchTotalLoadN(), reaction * 2);
  assert.equal(benchShearN(0), reaction);
  assert.equal(benchShearN(BENCH.length_m), -reaction);
  assert.ok(Math.abs(benchShearN(BENCH.length_m / 2)) < 1e-9);
  assert.ok(Math.abs(benchMomentNm(0)) < 1e-9);
  assert.ok(Math.abs(benchMomentNm(BENCH.length_m)) < 1e-9);
  assert.equal(benchMomentNm(BENCH.length_m / 2), BENCH.intensity_N_per_m * BENCH.length_m ** 2 / 8);
  assert.equal(benchDeflectionDownM(0), 0);
  assert.ok(Math.abs(benchDeflectionDownM(BENCH.length_m)) < 1e-12);
  const closed = 5 * BENCH.intensity_N_per_m * BENCH.length_m ** 4 / (384 * benchFlexuralRigidityNm2());
  assert.ok(Math.abs(benchMidspanDownM() - closed) < 1e-12);
  assert.ok(Math.abs(benchDeflectionDownM(BENCH.length_m / 2) - closed) < 1e-12);
  const solved = benchReactionSolve();
  assert.ok(Math.abs(solved.solved_N[0] - reaction) < 1e-6);
  assert.ok(Math.abs(solved.solved_N[1] - reaction) < 1e-6);
  assert.ok(solved.residual_N < 1e-6);
  const sample = benchStations(4);
  assert.equal(sample.segment_m, 1.5);
  assert.equal(sample.points.length, 5);
  assert.match(sample.kind, /not a Gmsh mesh/);
  const system = benchEquilibrium();
  const left = system.matrix[0][0] * reaction + system.matrix[0][1] * reaction - system.rhs[0];
  const moment = system.matrix[1][0] * reaction + system.matrix[1][1] * reaction - system.rhs[1];
  assert.ok(Math.abs(left) < 1e-9);
  assert.ok(Math.abs(moment) < 1e-6);
});

test("beam elements move toward the analytical midspan and do not claim a measurement", () => {
  const exact = benchMidspanDownM();
  const coarse = udlAt(1, BENCH.length_m / 2);
  const fine = udlAt(8, BENCH.length_m / 2);
  assert.ok(Math.abs(fine - exact) < Math.abs(coarse - exact));
  assert.ok(Math.abs(fine - exact) / exact < 0.01);
  const transfer = benchMidspanDownM(2500);
  assert.ok(Math.abs(transfer - exact * (2500 / BENCH.intensity_N_per_m)) < 1e-12);
  const python = spawnSync("python", ["-I", fileURLToPath(new URL("../courses/07-finite-element-methods/python/bench_beam.py", import.meta.url))], { encoding: "utf8" });
  assert.equal(python.status, 0, python.stderr);
  assert.match(python.stdout, /reaction_N 12000\.000000/);
  assert.match(python.stdout, /midspan_moment_Nm 18000\.000000/);
  const mm = (exact * 1000).toFixed(6);
  assert.match(python.stdout, new RegExp(`midspan_mm ${mm}`));
  assert.match(python.stdout, /Not a finite-element run/);
  assert.match(python.stdout, /second_moment_m4 0\.000033333333/);
  assert.match(python.stdout, /transfer_2500_midspan_mm 6\.328125/);
  assert.match(python.stdout, /mid_shear_N 0\.000000/);
  const outside = spawnSync("python", ["-I", "-c", "import importlib.util, sys; spec = importlib.util.spec_from_file_location('bench_beam_check', sys.argv[1]); module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); module.deflection_down_m(-0.2)", fileURLToPath(new URL("../courses/07-finite-element-methods/python/bench_beam.py", import.meta.url))], { encoding: "utf8" });
  assert.notEqual(outside.status, 0);
  assert.match(`${outside.stderr}`, /outside the span|must be positive/);
  for (const relative of ["../src/mechanics/bench-beam.js", "../src/mechanics/bench-panel.js", "../courses/07-finite-element-methods/js/fem.js"]) {
    const source = readFileSync(new URL(relative, import.meta.url), "utf8");
    assert.equal(source.includes("\u2014"), false, relative);
    assert.equal(source.includes("\u2013"), false, relative);
  }
});

test("section, equilibrium, and the quartic are checked without calling the element solver", () => {
  const widthM = 50 / 1000;
  const depthM = 200 / 1000;
  const inertia = widthM * depthM ** 3 / 12;
  assert.ok(Math.abs(benchSecondMomentM4() - inertia) < 1e-18);
  assert.ok(Math.abs(inertia * 30000 - 1) < 1e-9);
  const rigidity = 200e9 * inertia;
  assert.ok(Math.abs(benchFlexuralRigidityNm2() - rigidity) < 1e-4);
  const intensity = 4000;
  const span = 6;
  const reaction = intensity * span / 2;
  const total = intensity * span;
  assert.equal(benchReactionN(), reaction);
  assert.equal(benchTotalLoadN(), total);
  assert.equal(benchAccumulatedN(2), intensity * 2);
  assert.equal(benchAccumulatedN(2, 2500), 5000);
  assert.equal(benchReactionN(2500), 7500);
  assert.equal(benchMomentNm(3, 2500), 11250);
  assert.ok(Math.abs(benchDeflectionDownM(3, 2500) - 0.006328125) < 1e-12);
  const slope = (place) => intensity * (span ** 3 - 6 * span * place ** 2 + 4 * place ** 3) / (24 * rigidity);
  assert.ok(Math.abs(slope(0) - 0.0054) < 1e-12);
  assert.ok(Math.abs(slope(span) + 0.0054) < 1e-12);
  assert.ok(Math.abs(slope(span / 2)) < 1e-12);
  assert.ok(Math.abs(benchDeflectionDownM(1) - benchDeflectionDownM(span - 1)) < 1e-12);
  const system = benchEquilibrium();
  assert.deepEqual(system.matrix, [[1, 1], [0, span]]);
  assert.ok(Math.abs(system.rhs[1] - total * span / 2) < 1e-9);
  const constants = spawnSync("python", ["-I", "-c", "import importlib.util, sys\ndef load(path, name):\n    spec = importlib.util.spec_from_file_location(name, path)\n    module = importlib.util.module_from_spec(spec)\n    spec.loader.exec_module(module)\n    return module\nbeam, statics, materials = (load(path, name) for path, name in zip(sys.argv[1:], ['bench', 'statics', 'materials']))\nchecks = [statics.UDL_W_N_PER_M == beam.INTENSITY_N_PER_M, statics.BEAM_L_M == beam.LENGTH_M, statics.WIDTH_M == beam.WIDTH_M, statics.DEPTH_M == beam.DEPTH_M, statics.E_PA == beam.MODULUS_PA, materials.UDL_N_PER_M == beam.INTENSITY_N_PER_M, materials.BEAM_L_M == beam.LENGTH_M, materials.WIDTH_M == beam.WIDTH_M, materials.DEPTH_M == beam.DEPTH_M, materials.E_PA == beam.MODULUS_PA, statics.BEAM_P_N != statics.UDL_W_N_PER_M * statics.BEAM_L_M]\nif not all(checks):\n    raise SystemExit('shared parameters drifted')\nprint('python-constants-match')", fileURLToPath(new URL("../courses/07-finite-element-methods/python/bench_beam.py", import.meta.url)), fileURLToPath(new URL("../courses/05-statics-structural-mechanics/python/statics.py", import.meta.url)), fileURLToPath(new URL("../courses/07-finite-element-methods/python/academy_fem/materials.py", import.meta.url))], { encoding: "utf8" });
  assert.equal(constants.status, 0, constants.stderr);
  assert.match(constants.stdout, /python-constants-match/);
});

test("the beam element matches the Hermite stiffness and stays in equilibrium on more than one mesh", () => {
  const length = 2;
  const rigidity = benchFlexuralRigidityNm2();
  const factor = rigidity / length ** 3;
  const matrix = eulerBernoulliStiffness(length);
  const pattern = [
    [12, 6 * length, -12, 6 * length],
    [6 * length, 4 * length ** 2, -6 * length, 2 * length ** 2],
    [-12, -6 * length, 12, -6 * length],
    [6 * length, 2 * length ** 2, -6 * length, 4 * length ** 2],
  ];
  pattern.forEach((row, i) => {
    row.forEach((value, j) => {
      assert.ok(Math.abs(matrix[i][j] - factor * value) < 1e-6);
      assert.ok(Math.abs(matrix[i][j] - matrix[j][i]) < 1e-9);
    });
  });
  const load = consistentUniformLoad(-4000, 6);
  assert.ok(Math.abs(load[0] + 12000) < 1e-9);
  assert.ok(Math.abs(load[1] + 12000) < 1e-9);
  assert.ok(Math.abs(load[2] + 12000) < 1e-9);
  assert.ok(Math.abs(load[3] - 12000) < 1e-9);
  const left = hermiteShape(-1, 6);
  const right = hermiteShape(1, 6);
  assert.ok(Math.abs(left[0] - 1) < 1e-12 && Math.abs(left[1]) < 1e-12 && Math.abs(left[2]) < 1e-12 && Math.abs(left[3]) < 1e-12);
  assert.ok(Math.abs(right[2] - 1) < 1e-12 && Math.abs(right[0]) < 1e-12);
  for (const count of [1, 2, 4, 8]) {
    const report = udlFieldReport(count);
    assert.ok(Math.abs(report.leftReactionN - 12000) < 1e-3, `left ${count}`);
    assert.ok(Math.abs(report.rightReactionN - 12000) < 1e-3, `right ${count}`);
    assert.ok(report.freeResidualN < 1e-3, `residual ${count} ${report.freeResidualN}`);
    assert.ok(Math.abs(report.leftDownM) < 1e-12);
    assert.ok(Math.abs(report.rightDownM) < 1e-12);
  }
  const eps = 1e-4;
  const node = 3;
  const before = udlDownM(2, node - eps);
  const at = udlDownM(2, node);
  const after = udlDownM(2, node + eps);
  assert.ok(Math.abs(at - exactUdlDown(node)) < 1e-9);
  const leftSlope = (at - before) / eps;
  const rightSlope = (after - at) / eps;
  assert.ok(Math.abs(leftSlope - rightSlope) < 1e-4);
  assert.ok(Math.abs(udlMomentNm(1, 3) - 12000) < 1e-6);
  for (const count of [2, 4, 8]) {
    const recovered = 18000 + 4000 * (6 / count) ** 2 / 12;
    assert.ok(Math.abs(udlMomentNm(count, 3) - recovered) < 1e-6, `${count} ${udlMomentNm(count, 3)}`);
  }
});

test("full-field error comes from the solved curve and matches the independent quartic integral", () => {
  const closed = (count) => 1 / (count ** 4 * Math.sqrt(31));
  const simpson = (count) => {
    const panels = 400;
    const step = BENCH.length_m / panels;
    let numerator = 0;
    let denominator = 0;
    for (let index = 0; index <= panels; index += 1) {
      const weight = index === 0 || index === panels ? 1 : index % 2 === 0 ? 2 : 4;
      const place = index * step;
      const gap = udlDownM(count, place) - benchDeflectionDownM(place);
      numerator += weight * gap * gap;
      denominator += weight * benchDeflectionDownM(place) * benchDeflectionDownM(place);
    }
    return Math.sqrt(numerator / denominator);
  };
  const reports = [1, 2, 4, 8].map((count) => udlFieldReport(count));
  reports.forEach((report, index) => {
    const count = report.elements;
    assert.ok(Math.abs(report.relativeL2 - closed(count)) < 1e-8, `${count} ${report.relativeL2}`);
    assert.ok(Math.abs(report.relativeL2 - simpson(count)) < 1e-6, `${count} simpson`);
    assert.ok(Math.abs(report.relativeEnergy - 1 / (count ** 2 * Math.sqrt(6))) < 1e-8, `${count} energy ${report.relativeEnergy}`);
    if (index > 0) {
      assert.ok(report.relativeL2 < reports[index - 1].relativeL2 / 10);
      assert.ok(report.relativeEnergy < reports[index - 1].relativeEnergy / 3);
    }
  });
  const coarse = reports[0];
  const fine = reports[3];
  assert.ok(Math.abs(coarse.midDownM - 0.0081) < 1e-6);
  assert.ok(Math.abs(fine.midDownM - fine.exactMidM) / fine.exactMidM < 1e-8);
  assert.ok(fine.relativeL2 > Math.abs(fine.midDownM - fine.exactMidM) / fine.exactMidM);
  const lesson = readFileSync(new URL("../courses/07-finite-element-methods/lessons/14-verification.html", import.meta.url), "utf8");
  assert.equal(lesson.includes("cubic solution of a uniform load"), false);
  assert.match(lesson, /quartic/);
  const questions = readFileSync(new URL("../courses/07-finite-element-methods/questions.html", import.meta.url), "utf8");
  assert.equal(questions.includes("exact deflection is a cubic"), false);
});

test("transfer items ask for a new station or a new quantity, and a revealed answer is not mastery", () => {
  assert.ok(Math.abs(transfer03.expect() - 5) < 1e-9);
  assert.equal(transfer03.id, "03:transfer:accumulated");
  assert.ok(Math.abs(transfer04.expect() - 45) < 1e-9);
  assert.equal(transfer04.id, "04:transfer:moment-rhs");
  assert.ok(Math.abs(transfer05.expect() - 10) < 1e-9);
  assert.equal(transfer05.id, "05:transfer:station");
  assert.ok(Math.abs(transfer06.expect() - 2.4) < 1e-12);
  assert.equal(transfer06.id, "06:transfer:station");
  assert.ok(Math.abs(transfer07.expect() - 8.1) < 1e-6);
  assert.equal(transfer07.id, "07:transfer:one-element");
  const wrong = judgeSide(transfer07, "10.125");
  assert.equal(wrong.verdict, "incorrect");
  assert.match(wrong.message, /analytical midspan/);
  assert.equal(wrong.message.includes("8.100"), false);
  assert.equal(judgeSide(transfer07, "8.1").verdict, "correct");
  assert.equal(judgeSide(transfer03, "15").message.includes("whole 6 m"), true);
  assert.equal(judgeSide(transfer06, "1.2").message.includes("one segment"), true);
  const shown = revealCheck({ stage: "primary", misses: 2, revealed: false });
  assert.equal(shown.kind, "shown");
  assert.equal(shown.mastery, false);
  assert.equal(shown.check.revealed, true);
  const after = applyAttempt(shown.check, "correct");
  assert.equal(after.kind, "revealed-advance");
  assert.equal(after.mastery, false);
});
