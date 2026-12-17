import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";
import { judge, len, scale, sum } from "../src/balance.js";
import { CHAPTER_CHECKS, explainTry, hintAt } from "../src/learn/explain.js";
import { CARD_CAPTION } from "../src/learn/record.js";
import { rooms } from "../src/rooms.js";
import { verificationCopy } from "../src/learn/laboratory.js";

const roomBy = (id) => rooms.find((room) => room.id === id);

test("push, still, and match keep their goals", () => {
  const push = roomBy("push");
  const still = roomBy("still");
  const match = roomBy("match");
  assert.equal(push.goal.type, "reach");
  assert.deepEqual(push.goal.center, [1.6, 0, 0]);
  assert.equal(push.goal.radius, 0.62);
  assert.equal(still.goal.type, "hold");
  assert.deepEqual(still.fixed, []);
  assert.equal(match.goal.type, "hold");
  assert.deepEqual(match.fixed, [[1, 0, 0]]);
  assert.equal(push.learn.includes("A force is a push or a pull."), true);
});

test("a miss names the leftover component", () => {
  const match = roomBy("match");
  const result = judge(match.goal, match.fixed, [0, 0, 0]);
  const told = explainTry(match, result, [0, 0, 0]);
  assert.equal(result.ok, false);
  assert.equal(told.ok, false);
  assert.match(told.text, /leftover x component is 1\.00/);
  assert.match(told.tolerance, /HOLD 0\.18/);
  assert.equal(told.lessonHref, "courses/01-engineering-foundations/lessons/04-equilibrium.html");
});

test("a missed ring names the distance, not the leftover force", () => {
  const push = roomBy("push");
  const start = [0.35, 0.25, 0];
  const result = judge(push.goal, push.fixed, start);
  const told = explainTry(push, result, start);
  assert.equal(result.ok, false);
  assert.ok(result.nearest > push.goal.radius);
  assert.match(told.text, /nearest distance is \d+\.\d{2}/);
  assert.equal(told.text.includes("leftover"), false);
  assert.equal(told.text.includes("0.35"), false);
});

test("nudge steps along the room axes", () => {
  const source = readFileSync(new URL("../src/stage.js", import.meta.url), "utf8");
  const body = source.slice(source.indexOf("function nudge"), source.indexOf("function load"));
  assert.equal(body.includes("setFromMatrixColumn"), false);
  assert.match(body, /student\[0\] \+ right/);
  assert.match(body, /student\[2\] \+ depth/);
});

test("a pass states why and links the lesson", () => {
  const still = roomBy("still");
  const result = judge(still.goal, still.fixed, [0, 0, 0]);
  const told = explainTry(still, result, [0, 0, 0]);
  assert.equal(result.ok, true);
  assert.match(told.text, /Sum of forces equals zero/);
  assert.equal(existsSync(new URL(`../${told.lessonHref}`, import.meta.url)), true);
});

test("hints do not state the cancelling vector", () => {
  for (const room of rooms) {
    assert.equal(room.hints.length >= 2, true, room.id);
    assert.equal(room.objective.length > 10, true, room.id);
    assert.equal(existsSync(new URL(`../${room.check.lessonHref}`, import.meta.url)), true, room.id);
    if (room.goal.type !== "hold" || room.goal.carry) continue;
    const cancel = scale(sum(room.fixed), -1);
    if (len(cancel) < 0.2) continue;
    const needle = cancel.map((value) => value.toFixed(2)).join(", ");
    for (const hint of room.hints) assert.equal(hint.includes(needle), false, room.id);
    const shown = hintAt(room, 0);
    assert.equal(shown.text, room.hints[0]);
  }
});

test("chapter checks reuse judge and pass", () => {
  for (const check of Object.values(CHAPTER_CHECKS)) {
    const result = judge(check.goal, check.fixed, check.student);
    assert.equal(result.ok, true, check.id);
  }
});

test("a laboratory residual is described and not invented", () => {
  assert.equal(verificationCopy("residual 0.00 kN"), "The residual is the number this page already shows. The tolerance is the one stated on the page. This disclosure does not invent a second check.");
  assert.equal(verificationCopy("Left reaction 48 kN"), "");
});

test("the record card says it is not a certificate", () => {
  assert.equal(CARD_CAPTION, "Personal learning record. Not a certificate.");
});
