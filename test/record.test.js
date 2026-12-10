import assert from "node:assert/strict";
import test from "node:test";
import { LEARN_KEY, STUDIO_KEY } from "../src/learn/engine.js";
import { gradeCourse01, gradeDiagnostic, STUDIO_DIAGNOSTIC, STUDIO_SKIP_IDS } from "../src/learn/diagnostic.js";
import {
  CARD_CAPTION,
  addSkip,
  cardModel,
  clearsThisWeek,
  dayKey,
  exportBundle,
  importBundle,
  masteryFromSkip,
  noteClear,
  readRecord,
  streakCount,
  writeRecord,
} from "../src/learn/record.js";

function memory() {
  const bag = new Map();
  return {
    getItem(key) { return bag.has(key) ? bag.get(key) : null; },
    setItem(key, value) { bag.set(key, String(value)); },
  };
}

test("export and import keep the old keys and do not turn a skip into mastery", () => {
  const source = memory();
  source.setItem(STUDIO_KEY, JSON.stringify(["push"]));
  source.setItem(LEARN_KEY, JSON.stringify({ version: 1, items: {}, reviews: {}, recent: [], days: [], last: null }));
  writeRecord(source, addSkip({ name: "Ada", skips: [], log: [], days: [], clears: [] }, STUDIO_SKIP_IDS));
  const payload = exportBundle(source);
  assert.equal(payload.note, CARD_CAPTION);
  const target = memory();
  const merged = importBundle(target, payload);
  assert.deepEqual(JSON.parse(target.getItem(STUDIO_KEY)), ["push"]);
  assert.equal(target.getItem(LEARN_KEY).includes("\"version\":1"), true);
  assert.equal(merged.skips.includes("still"), true);
  assert.equal(JSON.parse(target.getItem(STUDIO_KEY)).includes("still"), false);
  assert.equal(masteryFromSkip(merged, "01:00"), false);
  assert.equal(readRecord(target).name, "Ada");
});

test("a streak and a week stay local counts", () => {
  const today = dayKey(new Date(2026, 11, 10).getTime());
  const yesterday = dayKey(new Date(2026, 11, 9).getTime());
  assert.equal(streakCount([yesterday, today], today), 2);
  assert.equal(streakCount([], today), 0);
  const now = Date.now();
  const record = noteClear({ name: "", skips: [], log: [], days: [], clears: [] }, "push", now);
  assert.equal(clearsThisWeek(record.clears, now), 1);
});

test("the studio diagnostic uses judge and a pass is the opening skip", () => {
  const passed = gradeDiagnostic(STUDIO_DIAGNOSTIC, { still: "none", match: "opposite", weight: "up" });
  assert.equal(passed.every((item) => item.ok), true);
  const failed = gradeDiagnostic(STUDIO_DIAGNOSTIC, { still: "push", match: "same", weight: "down" });
  assert.equal(failed.some((item) => item.ok), false);
});

test("course 01 diagnostic uses the course helper", () => {
  const passed = gradeCourse01({ joint: "near-zero", length: "five", cancel: "zero" });
  assert.equal(passed.every((item) => item.ok), true);
  assert.equal(passed[0].residual < 1e-6, true);
});

test("a card names the learner and refuses a certificate", () => {
  const card = cardModel({ name: "Ada", date: "2026-12-10", title: "Studio chapter. Arrows", hash: "abc" });
  assert.equal(card.caption, "Personal learning record. Not a certificate.");
  assert.match(card.hashNote, /Not SHA-256/);
  assert.equal(card.name, "Ada");
});
