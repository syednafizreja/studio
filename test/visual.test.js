import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { COURSES, lessonHref } from "../src/learn/map.js";
import { sceneFor, visualPlan } from "../src/atlas/visual/plan.js";
import { classroomChain } from "../courses/04-linear-algebra-numerical-methods/js/linalg.js";
import { beamReactions, BEAM_P_N } from "../courses/05-statics-structural-mechanics/js/statics.js";
import { assembleBar, BAR_N_N } from "../courses/07-finite-element-methods/js/fem.js";
import { twoCableJoint } from "../courses/01-engineering-foundations/js/foundations.js";
import { teachingGp, gridPoints } from "../courses/12-engineering-optimisation/js/opt.js";
import { steelModules, STEEL_AREA_M2, DISTANCE_KM } from "../courses/13-sustainable-engineering/js/lca.js";
import { DEFAULTS, samples } from "../courses/14-research-software-reproducibility/js/repro.js";

test("every registry lesson has one visual plan", () => {
  let count = 0;
  for (const course of COURSES) {
    for (const lesson of course.lessons) {
      count += 1;
      const plan = visualPlan(course.id, lesson.id);
      assert.equal(plan.scene, sceneFor(course.id, lesson.id));
      assert.equal(plan.status, "interactive");
      assert.equal(plan.interaction, true);
      const html = readFileSync(new URL(`../${lessonHref(course, lesson)}`, import.meta.url), "utf8");
      assert.match(html, /src\/atlas\/visual\/mount\.js/);
      assert.equal(html.includes("\u2014"), false, lessonHref(course, lesson));
    }
  }
  assert.equal(count > 248, true);
  const map = readFileSync(new URL("../docs/visual-learning/LESSON_VISUAL_MAP.md", import.meta.url), "utf8");
  assert.match(map, new RegExp(`Count: ${count} lessons in ${COURSES.length} courses`));
  for (const course of COURSES) {
    for (const lesson of course.lessons) {
      assert.equal(map.includes(`Lesson ID: ${course.id}-${lesson.id}`), true, lesson.id);
    }
  }
});

test("the lesson visuals use the course functions", () => {
  const joint = twoCableJoint({ loadKN: 10, thetaADeg: 150, thetaBDeg: 45 });
  assert.ok(joint.residualMagnitude < 1e-9);
  const chain = classroomChain(2);
  assert.ok(Math.abs(chain.displacements[1] - 0.1) < 1e-9);
  assert.ok(Math.abs(chain.displacements[2] - 0.2) < 1e-9);
  const [left, right] = beamReactions();
  assert.ok(Math.abs(left + right - BEAM_P_N) < 1e-6);
  const one = assembleBar(1, 0, BAR_N_N);
  const four = assembleBar(4, 0, BAR_N_N);
  assert.ok(Math.abs(one.displacement[1] - four.displacement[4]) < 1e-9);
  assert.equal(sceneFor("01", "00"), "sag");
  const opening = readFileSync(new URL("../src/atlas/visual/scenes.js", import.meta.url), "utf8");
  const sag = opening.slice(opening.indexOf("sag:"), opening.indexOf("units:"));
  assert.equal(sag.includes("workedJoint"), false);
  assert.equal(sag.includes("7.321"), false);
  assert.equal(sceneFor("11", "16"), "identify");
  assert.equal(sceneFor("11", "12"), "return-map");
  assert.equal(sceneFor("12", "12"), "opt-gp");
  assert.equal(sceneFor("12", "15"), "opt-pareto");
  assert.equal(sceneFor("13", "06"), "lca-stages");
  assert.equal(sceneFor("13", "19"), "lca-limit");
  assert.equal(sceneFor("14", "09"), "repro-mark");
  assert.equal(sceneFor("14", "11"), "repro-compare");
  const fit = teachingGp(0.32);
  assert.ok(fit.absError < 1e-6);
  const off = teachingGp(0.36);
  assert.ok(off.absError >= 0);
  const points = gridPoints();
  assert.equal(points.length, 9);
  assert.ok(points.some((point) => !point.dominated));
  const parts = steelModules(STEEL_AREA_M2, DISTANCE_KM);
  assert.ok(Math.abs(parts.aToC - (parts.a1a3 + parts.a4 + parts.a5 + parts.b4 + parts.cStage)) < 1e-9);
  const first = samples({ ...DEFAULTS, seed: 1, sample_count: 2 })[0].loadFactor;
  const second = samples({ ...DEFAULTS, seed: 2, sample_count: 2 })[0].loadFactor;
  assert.notEqual(first, second);
});
