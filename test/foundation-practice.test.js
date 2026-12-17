/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

import { barReport, conditionNumberSymmetric2x2, twoSpringChain } from "../courses/02-python-engineering/js/barbench.js";
import { components2d, jointFromWords, twoCableJoint } from "../courses/01-engineering-foundations/js/foundations.js";
import * as bank01 from "../src/learn/bank-01.js";
import * as bank02 from "../src/learn/bank-02.js";
import { LEARN_KEY, applyAttempt, emptyCheck, normaliseState, revealCheck } from "../src/learn/engine.js";
import { formatShow, judgeSide } from "../src/learn/judge.js";
import { courseById } from "../src/learn/map.js";

const BANKS = [
  ["01", bank01],
  ["02", bank02],
];

function hidden(side) {
  return formatShow(side.expect(), side.digits ?? 4);
}

function visibleText(side) {
  return [side.prompt, side.hint, side.step, side.near, side.because].filter((line) => typeof line === "string").join("\n");
}

function handAngles(load, thetaADeg, thetaBDeg) {
  const thetaA = (thetaADeg * Math.PI) / 180;
  const thetaB = (thetaBDeg * Math.PI) / 180;
  const det = Math.cos(thetaA) * Math.sin(thetaB) - Math.cos(thetaB) * Math.sin(thetaA);
  const tensionA = (-load * Math.cos(thetaB)) / det;
  const tensionB = (load * Math.cos(thetaA)) / det;
  const rx = tensionA * Math.cos(thetaA) + tensionB * Math.cos(thetaB);
  const ry = tensionA * Math.sin(thetaA) + tensionB * Math.sin(thetaB) - load;
  return { tensionA, tensionB, residual: Math.hypot(rx, ry) };
}

function handStress(widthMm, depthMm, forceKn) {
  const area = (widthMm * depthMm) / 1e6;
  return (forceKn * 1000) / area / 1e6;
}

test("foundation follows, retrieval, and transfer keep the target out of the prompt and the miss", () => {
  for (const [id, bank] of BANKS) {
    const course = courseById(id);
    const ids = [];
    assert.ok(Array.isArray(bank.retrieval) && bank.retrieval.length >= 4, id);
    assert.equal(bank.transfer.level, "transfer", id);
    assert.ok(bank.transfer.rubric.length >= 7, id);
    const items = [
      ...bank.problems.flatMap((problem) => [problem.primary, problem.follow]),
      ...bank.retrieval,
      bank.transfer,
    ];
    for (const item of items) {
      assert.equal(typeof item.id, "string", id);
      ids.push(item.id);
      if (item.kind === "choice") {
        assert.equal(item.options.some((option) => option.value === item.correct), true, item.id);
        const wrong = item.options.find((option) => option.value !== item.correct);
        const judged = judgeSide(item, wrong.value);
        assert.equal(judged.verdict, "incorrect");
        assert.equal(judged.message.includes(item.options.find((option) => option.value === item.correct).label), false, item.id);
        continue;
      }
      assert.equal(item.kind, "numeric", item.id);
      assert.equal(typeof item.unit, "string", item.id);
      assert.equal(Number.isFinite(item.expect()), true, item.id);
      assert.equal(item.tolerance >= 0, true, item.id);
      const target = hidden(item);
      assert.equal(visibleText(item).includes(target), false, `${id} ${item.id} ${target}`);
      const missed = judgeSide(item, "1234567");
      assert.equal(missed.verdict, "incorrect");
      assert.equal(missed.message.includes(target), false, `${item.id} miss`);
      if (item.fault) {
        for (const sample of [item.expect(), item.expect() + 50, 0]) {
          const note = item.fault(sample);
          if (note) assert.equal(String(note).includes(target), false, `${item.id} fault`);
        }
      }
    }
    assert.equal(new Set(ids).size, ids.length, id);
    for (const problem of bank.problems) {
      const lesson = course.lessons.find((entry) => entry.id === problem.lessonId);
      const html = readFileSync(new URL(`../courses/${course.folder}/lessons/${lesson.file}`, import.meta.url), "utf8");
      if (problem.follow.kind === "numeric") {
        const printed = hidden(problem.follow);
        assert.equal(html.includes(printed), false, `${id}:${problem.lessonId} prints ${printed}`);
      }
    }
  }
});

test("a third miss stays on the item until the learner asks for the worked solution", () => {
  let step = applyAttempt(emptyCheck(), "incorrect");
  step = applyAttempt(step.check, "incorrect");
  step = applyAttempt(step.check, "incorrect");
  assert.equal(step.kind, "near");
  assert.equal(step.check.revealed, false);
  assert.equal(step.check.misses, 3);
  const stored = normaliseState({
    items: { "01:03": { status: "in-progress", check: step.check, masteryAt: null } },
  });
  assert.equal(stored.items["01:03"].check.misses, 3);
  assert.equal(stored.items["01:03"].check.revealed, false);
  const shown = revealCheck(stored.items["01:03"].check);
  assert.equal(shown.kind, "shown");
  assert.equal(shown.mastery, false);
  const entered = applyAttempt(shown.check, "correct");
  assert.equal(entered.kind, "revealed-advance");
  assert.equal(entered.mastery, false);
});

test("diagnostic notes name the mistake and not the hidden target", () => {
  const component = bank01.problems.find((item) => item.lessonId === "03").follow;
  const cosine = judgeSide(component, String(component.fault ? "" : ""));
  assert.equal(cosine.verdict, "invalid");
  const swapped = judgeSide(component, components2d(12, 25).x.toFixed(3));
  assert.equal(swapped.verdict, "incorrect");
  assert.match(swapped.message, /sine/i);
  assert.equal(swapped.message.includes(hidden(component)), false);
  const radians = judgeSide(component, String(12 * Math.sin(25)));
  assert.match(radians.message, /radians/i);
  assert.equal(radians.message.includes(hidden(component)), false);

  const fx = bank01.retrieval[2];
  const flipped = judgeSide(fx, String(Math.abs(fx.expect())));
  assert.equal(flipped.verdict, "partial");
  assert.match(flipped.message, /sign/i);
  assert.equal(flipped.message.includes(hidden(fx)), false);

  const length = bank01.retrieval[0];
  const stillMm = judgeSide(length, "850");
  assert.equal(stillMm.verdict, "partial");
  assert.match(stillMm.message, /1000|unit/i);
  assert.equal(stillMm.message.includes(hidden(length)), false);

  const area = bank02.problems.find((item) => item.lessonId === "01").follow;
  const metres = judgeSide(area, String((16 * 32) / 1e6));
  assert.equal(metres.verdict, "incorrect");
  assert.match(metres.message, /square metres/i);
  assert.equal(metres.message.includes("512"), false);

  const loop = bank02.retrieval[0];
  assert.equal(loop.kind, "choice");
  const page = judgeSide(loop, "page");
  assert.equal(page.verdict, "incorrect");
  assert.match(page.message, /does not run Python/i);
  assert.equal(page.message.includes("skipped"), false);
});

test("new joints balance and new bars match an independent calculation", () => {
  const cases = [
    [7, 160, 40, false],
    [6, 25, 50, true],
    [15, 40, 50, true],
    [11, 35, 55, true],
    [4, 20, 70, true],
    [12, 25, 55, true],
  ];
  for (const [load, left, right, verbal] of cases) {
    const library = verbal
      ? jointFromWords({ loadKN: load, aboveNegativeXDeg: left, abovePositiveXDeg: right })
      : twoCableJoint({ loadKN: load, thetaADeg: left, thetaBDeg: right });
    const hand = handAngles(load, verbal ? 180 - left : left, verbal ? right : right);
    assert.equal(library.tensionA > 0, true, load);
    assert.equal(library.tensionB > 0, true, load);
    assert.ok(library.residualMagnitude < 1e-9, load);
    assert.ok(Math.abs(hand.tensionA - library.tensionA) < 1e-9, load);
    assert.ok(Math.abs(hand.tensionB - library.tensionB) < 1e-9, load);
    assert.ok(hand.residual < 1e-9, load);
  }
  const transfer = jointFromWords({ loadKN: 12, aboveNegativeXDeg: 25, abovePositiveXDeg: 55 });
  assert.ok(Math.abs(bank01.transfer.expect() - transfer.tensionB) < 1e-12);
  assert.ok(Math.abs(bank01.transfer.expect() - transfer.tensionA) > 0.2);

  const bars = [
    [22, 28, 11, bank02.problems.find((item) => item.lessonId === "02").follow],
    [18, 22, 6.5, bank02.transfer],
    [13, 17, 6, bank02.retrieval[4]],
  ];
  for (const [width, depth, force, item] of bars) {
    const report = barReport({
      name: "check",
      material: "steel",
      length_m: 1,
      width_mm: width,
      depth_mm: depth,
      force_kN: force,
      young_GPa: 200,
    });
    assert.ok(Math.abs(item.expect() - handStress(width, depth, force)) < 1e-9);
    assert.ok(Math.abs(report.stress_mpa - handStress(width, depth, force)) < 1e-9);
  }
  const chain = twoSpringChain(150000, 250000, 1, 1);
  const trace = chain.k11 + chain.k22;
  const det = chain.k11 * chain.k22 - chain.k12 * chain.k12;
  const root = Math.sqrt(trace * trace - 4 * det);
  const ratio = Math.max(Math.abs(0.5 * (trace + root)), Math.abs(0.5 * (trace - root)))
    / Math.min(Math.abs(0.5 * (trace + root)), Math.abs(0.5 * (trace - root)));
  const condition = bank02.problems.find((item) => item.lessonId === "07").follow.expect();
  assert.ok(Math.abs(condition - conditionNumberSymmetric2x2(chain.k11, chain.k12, chain.k22)) < 1e-12);
  assert.ok(Math.abs(condition - ratio) < 1e-9);
  assert.equal(Number.isFinite(condition), true);

  const project = JSON.stringify({
    problem: bank01.problems.find((item) => item.lessonId === "08"),
    retrieval: bank01.retrieval,
    transfer: bank01.transfer,
  });
  assert.equal(project.includes("4.062"), false);
  assert.equal(project.includes("6.223"), false);
  const lesson08 = readFileSync(new URL("../courses/01-engineering-foundations/lessons/08-mini-project.html", import.meta.url), "utf8");
  assert.equal(lesson08.includes(hidden(bank01.transfer)), false);
  const lesson13 = readFileSync(new URL("../courses/02-python-engineering/lessons/13-project.html", import.meta.url), "utf8");
  assert.equal(lesson13.includes(hidden(bank02.transfer)), false);
});

test("a revealed answer is not mastery on any course bank", async () => {
  for (let n = 1; n <= 16; n += 1) {
    const id = String(n).padStart(2, "0");
    const bank = await import(`../src/learn/bank-${id}.js`);
    const side = bank.problems[0].primary;
    assert.equal(typeof side.hint, "string", id);
    assert.equal(typeof side.step, "string", id);
    assert.equal(typeof side.near, "string", id);
    let step = applyAttempt(emptyCheck(), "incorrect");
    assert.equal(step.kind, "hint", id);
    step = applyAttempt(step.check, "incorrect");
    assert.equal(step.kind, "step", id);
    step = applyAttempt(step.check, "incorrect");
    assert.equal(step.kind, "near", id);
    assert.equal(step.mastery, false, id);
    assert.equal(step.check.stage, "primary", id);
    assert.equal(step.check.misses, 3, id);
    assert.equal(step.check.revealed, false, id);
    const shown = revealCheck(step.check);
    assert.equal(shown.kind, "shown", id);
    assert.equal(shown.mastery, false, id);
    assert.equal(shown.check.revealed, true, id);
    const after = applyAttempt(shown.check, "correct");
    assert.equal(after.kind, "revealed-advance", id);
    assert.equal(after.mastery, false, id);
    assert.equal(after.check.stage, "follow", id);
  }
});

test("practice answers stay in memory and do not add a storage key", () => {
  const boot = readFileSync(new URL("../src/learn/course-boot.js", import.meta.url), "utf8");
  const banks = readFileSync(new URL("../src/learn/bank-01.js", import.meta.url), "utf8")
    + readFileSync(new URL("../src/learn/bank-02.js", import.meta.url), "utf8");
  assert.equal(boot.includes("academy-practice"), false);
  assert.equal(boot.includes("eval("), false);
  assert.equal(banks.includes("eval("), false);
  const start = boot.indexOf("onSubmit: (index, answer, reason)");
  const end = boot.indexOf("practiceFocus = index", start);
  assert.equal(boot.slice(start, end).includes("saveLearn"), false);
  assert.match(boot, /academy-learn-v1|LEARN_KEY/);
  assert.equal(LEARN_KEY, "academy-learn-v1");
  const state = normaliseState({ items: {}, reviews: {} });
  assert.equal(Object.keys(state).includes("practice"), false);
});
