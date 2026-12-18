/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import test from "node:test";
import { fileURLToPath } from "node:url";

import { benchReactionSolve } from "../courses/04-linear-algebra-numerical-methods/js/linalg.js";
import { udlAt } from "../courses/07-finite-element-methods/js/fem.js";
import {
  BENCH,
  benchDeflectionDownM,
  benchEquilibrium,
  benchFlexuralRigidityNm2,
  benchMidspanDownM,
  benchMomentNm,
  benchReactionN,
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
  const source = readFileSync(new URL("../src/mechanics/bench-beam.js", import.meta.url), "utf8");
  assert.equal(source.includes("\u2014"), false);
  assert.equal(source.includes("\u2013"), false);
});
