import assert from "node:assert/strict";
import { readdirSync, readFileSync, statSync } from "node:fs";
import test from "node:test";
import { fileURLToPath } from "node:url";

import { checksPassed, missWithoutAnswer } from "../src/learn/check-gate.js";
import { rooms } from "../src/rooms.js";
import * as bank01 from "../src/learn/bank-01.js";
import * as bank02 from "../src/learn/bank-02.js";
import * as bank03 from "../src/learn/bank-03.js";
import * as bank04 from "../src/learn/bank-04.js";
import * as bank05 from "../src/learn/bank-05.js";
import * as bank07 from "../src/learn/bank-07.js";
import * as bank08 from "../src/learn/bank-08.js";
import * as bank09 from "../src/learn/bank-09.js";
import * as bank10 from "../src/learn/bank-10.js";
import * as bank11 from "../src/learn/bank-11.js";
import * as bank12 from "../src/learn/bank-12.js";
import * as bank13 from "../src/learn/bank-13.js";
import * as bank14 from "../src/learn/bank-14.js";
import * as bank15 from "../src/learn/bank-15.js";
import * as bank16 from "../src/learn/bank-16.js";
import {
  LEGACY_COURSE_KEYS,
  LEARN_KEY,
  REVIEW_INTERVALS_MS,
  REVIEW_RETRY_MS,
  STUDIO_KEY,
  applyAttempt,
  applyReview,
  revealCheck,
  displayStatus,
  emptyCheck,
  emptyState,
  hasAnyProgress,
  itemStatus,
  loadBundle,
  noteMastery,
  noteVisit,
  progressTotals,
  reviewQueue,
  saveLearn,
  scheduleOnMastery,
  destinationHref,
  studioFrontier,
  studioRoomOpen,
} from "../src/learn/engine.js";
import { judgeChoice, judgeNumeric, parseAnswer } from "../src/learn/judge.js";
import {
  courseById,
  listedCourses,
  listedPathways,
  previousLesson,
} from "../src/learn/map.js";
import { COVER_A, COVER_B, MASS_KG, STIFFNESS_N_PER_M as SPRING_K } from "../courses/03-calculus-differential-equations/js/maths.js";
import { END_LOAD_N, STIFFNESS_N_PER_M as CHAIN_K } from "../courses/04-linear-algebra-numerical-methods/js/linalg.js";

const BANKS = [
  ["01", bank01],
  ["02", bank02],
  ["03", bank03],
  ["04", bank04],
  ["05", bank05],
  ["07", bank07],
  ["08", bank08],
  ["09", bank09],
  ["10", bank10],
  ["11", bank11],
  ["12", bank12],
  ["13", bank13],
  ["14", bank14],
  ["15", bank15],
  ["16", bank16],
];

function memory(initial = {}) {
  const data = { ...initial };
  return {
    getItem(key) {
      return Object.prototype.hasOwnProperty.call(data, key) ? data[key] : null;
    },
    setItem(key, value) {
      data[key] = String(value);
    },
    data,
  };
}

function bundleFrom(storage) {
  return loadBundle(storage, listedCourses(true), rooms.map((room) => room.id));
}

test("legacy progress is read and the original keys are not rewritten", () => {
  const storage = memory({
    "academy-course-01": JSON.stringify({ visited: ["00"], complete: ["02"] }),
    "academy-course-02": "{",
    [STUDIO_KEY]: JSON.stringify(["push", "still"]),
  });
  const beforeCourse = storage.getItem("academy-course-01");
  const beforeStudio = storage.getItem(STUDIO_KEY);
  const bundle = bundleFrom(storage);
  assert.deepEqual(bundle.legacy.courses["01"], { visited: ["00"], complete: ["02"] });
  assert.deepEqual(bundle.legacy.courses["02"], { visited: [], complete: [] });
  assert.deepEqual(bundle.legacy.studio, ["push", "still"]);
  const again = bundleFrom(storage);
  assert.deepEqual(again.legacy.courses["01"], bundle.legacy.courses["01"]);
  assert.equal(storage.getItem("academy-course-01"), beforeCourse);
  assert.equal(storage.getItem(STUDIO_KEY), beforeStudio);
  assert.equal(storage.getItem(LEARN_KEY), null);
  assert.equal(storage.getItem("academy-course-14"), null);
  assert.equal(LEGACY_COURSE_KEYS["01"], "academy-course-01");
  assert.equal(LEGACY_COURSE_KEYS["13"], "academy-course-13");
  assert.equal(LEGACY_COURSE_KEYS["14"], "academy-course-14");
});

test("a new learning record is stored only under academy-learn-v1", () => {
  const storage = memory({
    "academy-course-01": JSON.stringify({ visited: ["00"], complete: [] }),
  });
  const bundle = bundleFrom(storage);
  const next = noteVisit(bundle.learn, {
    courseId: "01",
    lessonId: "03",
    href: "courses/01-engineering-foundations/lessons/03-components.html",
    title: "Vector components and trigonometry",
    now: 50,
    day: "2026-12-02",
  });
  assert.equal(saveLearn(storage, next), true);
  assert.equal(storage.getItem("academy-course-01"), JSON.stringify({ visited: ["00"], complete: [] }));
  assert.equal(JSON.parse(storage.getItem(LEARN_KEY)).last.id, "01:03");
  const loaded = bundleFrom(storage);
  assert.equal(loaded.learn.last.href.endsWith("03-components.html"), true);
  assert.equal(hasAnyProgress(loaded, ["01"]), true);
});

test("completion and mastery stay separate", () => {
  const legacy = { visited: ["00"], complete: ["01"] };
  assert.equal(itemStatus(emptyState(), legacy, "01", "01"), "completed");
  assert.equal(itemStatus(emptyState(), legacy, "01", "00"), "in-progress");
  assert.equal(itemStatus(emptyState(), legacy, "01", "02"), "not-started");
  const mastered = noteMastery(emptyState(), "01:01", 10);
  assert.equal(itemStatus(mastered, legacy, "01", "01"), "mastery");
  assert.equal(displayStatus("in-progress", "completed"), "completed");
  assert.equal(displayStatus("mastery", "completed"), "mastery");
  const visited = noteVisit(mastered, {
    courseId: "01",
    lessonId: "01",
    href: "courses/01-engineering-foundations/lessons/01-quantities.html",
    title: "Quantities",
    now: 20,
    day: "2026-12-02",
  });
  assert.equal(visited.items["01:01"].status, "mastery");
});

test("a correct pair demonstrates mastery and a revealed answer does not", () => {
  let step = applyAttempt(emptyCheck(), "invalid");
  assert.equal(step.kind, "invalid");
  assert.equal(step.check.misses, 0);
  step = applyAttempt(emptyCheck(), "correct");
  assert.equal(step.kind, "correct-advance");
  assert.equal(step.mastery, false);
  assert.equal(step.check.stage, "follow");
  step = applyAttempt(step.check, "correct");
  assert.equal(step.kind, "mastery");
  assert.equal(step.mastery, true);
  const revealed = applyAttempt({ stage: "follow", misses: 0, revealed: true }, "correct");
  assert.equal(revealed.kind, "revealed-advance");
  assert.equal(revealed.mastery, false);
});

test("incorrect answers walk hint, step, then a near structure without revealing", () => {
  let step = applyAttempt(emptyCheck(), "incorrect");
  assert.equal(step.kind, "hint");
  step = applyAttempt(step.check, "partial");
  assert.equal(step.kind, "partial-step");
  step = applyAttempt(step.check, "incorrect");
  assert.equal(step.kind, "near");
  assert.equal(step.mastery, false);
  assert.equal(step.check.stage, "primary");
  assert.equal(step.check.misses, 3);
  assert.equal(step.workedFor, undefined);
  const shown = revealCheck(step.check);
  assert.equal(shown.kind, "shown");
  assert.equal(shown.mastery, false);
  assert.equal(shown.check.revealed, true);
  assert.equal(shown.check.stage, "primary");
  const after = applyAttempt(shown.check, "correct");
  assert.equal(after.kind, "revealed-advance");
  assert.equal(after.mastery, false);
  assert.equal(after.check.stage, "follow");
});

test("review intervals lengthen after success and shorten after a miss", () => {
  const now = 1_700_000_000_000;
  const first = scheduleOnMastery({}, "01:00", now)["01:00"];
  assert.equal(first.dueAt, now + REVIEW_INTERVALS_MS[0]);
  assert.equal(first.intervalIndex, 0);
  const kept = scheduleOnMastery({ "01:00": first }, "01:00", now + 10);
  assert.equal(kept["01:00"].dueAt, first.dueAt);
  const later = applyReview(first, true, now);
  assert.equal(later.intervalIndex, 1);
  assert.equal(later.dueAt, now + REVIEW_INTERVALS_MS[1]);
  assert.equal(later.status, "scheduled");
  const retry = applyReview(first, false, now);
  assert.equal(retry.status, "retry");
  assert.equal(retry.intervalIndex, 0);
  assert.equal(retry.dueAt, now + REVIEW_RETRY_MS);
  const back = applyReview({ dueAt: now, intervalIndex: 3, status: "scheduled" }, false, now);
  assert.equal(back.intervalIndex, 2);
  assert.equal(back.dueAt, now + REVIEW_INTERVALS_MS[2]);
  const queue = reviewQueue({
    a: { dueAt: now - 1, intervalIndex: 0, status: "scheduled" },
    b: { dueAt: now - 1, intervalIndex: 0, status: "retry" },
    c: { dueAt: now + 5, intervalIndex: 1, status: "scheduled" },
  }, now);
  assert.deepEqual(queue.map((item) => item.queue), ["due", "retry", "scheduled"]);
});

test("malformed storage is ignored and a blocked store is reported", () => {
  const storage = {
    getItem(key) {
      if (key === LEARN_KEY) return "{";
      if (key === "academy-course-04") return JSON.stringify({ visited: ["00"], complete: ["01"] });
      if (key === STUDIO_KEY) return "{";
      return null;
    },
    setItem() {
      throw new Error("should not write");
    },
  };
  const bundle = bundleFrom(storage);
  assert.equal(bundle.learn.last, null);
  assert.deepEqual(bundle.legacy.courses["04"].complete, ["01"]);
  assert.deepEqual(bundle.legacy.studio, []);
  const blocked = {
    getItem() {
      throw new Error("denied");
    },
    setItem() {
      throw new Error("denied");
    },
  };
  const failed = bundleFrom(blocked);
  assert.equal(failed.unavailable, true);
  assert.equal(failed.legacy.studio.length, 0);
  assert.equal(saveLearn(blocked, emptyState()), false);
});

test("required courses are separate from review and planned destinations are not links", () => {
  assert.deepEqual(courseById("02").recommends, ["01"]);
  assert.deepEqual(courseById("03").recommends, ["01", "02"]);
  assert.deepEqual(courseById("04").recommends, ["01", "03"]);
  assert.deepEqual(courseById("04").recommendedReview.map((item) => item.course), ["02"]);
  assert.equal(previousLesson(courseById("01"), "00"), null);
  assert.equal(previousLesson(courseById("05"), "04").id, "03");
  assert.equal(destinationHref({ publication: "planned", href: "courses/missing/index.html" }), null);
  assert.equal(destinationHref({ publication: "available", href: "studio.html#/push" }), "studio.html#/push");
  const hidden = listedPathways(false).find((item) => item.id === "04");
  assert.equal(hidden.publication, "planned");
  assert.equal(hidden.href, undefined);
  const open = listedPathways(true).find((item) => item.id === "04");
  assert.equal(open.publication, "available");
  assert.equal(open.href.includes("05-statics-structural-mechanics"), true);
  assert.equal(listedCourses(false).some((course) => course.id === "05"), false);
  assert.equal(listedCourses(true).some((course) => course.id === "05"), true);
  const geometryHidden = listedPathways(false).find((item) => item.id === "03");
  assert.equal(geometryHidden.publication, "planned");
  assert.equal(geometryHidden.href, undefined);
  const geometry = listedPathways(true).find((item) => item.id === "03");
  assert.equal(geometry.publication, "available");
  assert.equal(geometry.href.includes("06-computational-geometry"), true);
  assert.equal(listedCourses(false).some((course) => course.id === "06"), false);
  assert.equal(listedCourses(true).some((course) => course.id === "06"), true);
  assert.equal(previousLesson(courseById("06"), "01").id, "00");
});

test("course totals skip planned work and keep mastery apart from completion", () => {
  const courses = [
    { id: "p", publication: "planned", lessons: [{ id: "00", publication: "available" }] },
    {
      id: "a",
      publication: "available",
      lessons: [
        { id: "00", publication: "available" },
        { id: "01", publication: "planned" },
      ],
    },
    { id: "b", publication: "partial", lessons: [{ id: "00", publication: "available" }] },
  ];
  const totals = progressTotals(courses, (courseId) => (courseId === "b" ? "mastery" : "completed"));
  assert.equal(totals.lessonTotal, 2);
  assert.equal(totals.marked, 1);
  assert.equal(totals.mastery, 1);
  assert.equal(totals.inProgress, 0);
});

test("studio progress uses the forty rooms and the existing lock", () => {
  const ids = rooms.map((room) => room.id);
  assert.equal(ids.length, 40);
  assert.equal(new Set(ids).size, 40);
  assert.equal(studioRoomOpen(ids, [], ids[0]), true);
  assert.equal(studioRoomOpen(ids, [], ids[1]), false);
  assert.equal(studioRoomOpen(ids, [ids[0]], ids[1]), true);
  assert.equal(studioRoomOpen(ids, ids.slice(0, 10), ids[12]), false);
  assert.equal(studioFrontier(ids, []), ids[0]);
  assert.equal(studioFrontier(ids, ids.slice(0, 39)), ids[39]);
  const storage = memory({ [STUDIO_KEY]: JSON.stringify(ids.slice(0, 8)) });
  const bundle = bundleFrom(storage);
  assert.equal(bundle.legacy.studio.length, 8);
  assert.equal(hasAnyProgress(bundle, []), true);
  assert.equal(hasAnyProgress({ learn: emptyState(), legacy: { studio: [], courses: { "01": { visited: [], complete: [] } } } }, ["01"]), false);
});

test("resume uses the last stored activity", () => {
  const state = noteVisit(emptyState(), {
    courseId: "02",
    lessonId: "09",
    href: "courses/02-python-engineering/lessons/09-scipy.html",
    title: "Course 02. SciPy and numerical computation",
    now: 80,
    day: "2026-12-02",
  });
  assert.equal(state.last.id, "02:09");
  assert.equal(hasAnyProgress({ learn: state, legacy: { studio: [], courses: {} } }, ["02"]), true);
});

test("numerical checks use a tolerance and do not treat an empty entry as zero", () => {
  assert.equal(parseAnswer("").ok, false);
  assert.equal(parseAnswer("  ").ok, false);
  assert.equal(parseAnswer("1e1").ok, true);
  assert.equal(judgeNumeric("10", 10, 1e-9).verdict, "correct");
  assert.equal(judgeNumeric("-8", 8, 1e-6).verdict, "partial");
  assert.equal(judgeNumeric("8000", 8, 1e-6).verdict, "partial");
  const missed = judgeNumeric("3", 8, 1e-9);
  assert.equal(missed.verdict, "incorrect");
  assert.equal(missed.message.includes("8.000"), false);
  const choice = judgeChoice("safe", {
    correct: "model",
    because: "The printout is the model.",
    options: [{ value: "safe", label: "Safe", why: "A printed tension is not a strength check." }],
  });
  assert.equal(choice.verdict, "incorrect");
  assert.equal(choice.message.includes("strength"), true);
  assert.equal(choice.message.includes("model"), false);
});

test("every published lesson has a mastery pair from its own calculation", () => {
  assert.equal(COVER_A, 8);
  assert.equal(COVER_B, 18);
  assert.equal(MASS_KG, 2);
  assert.equal(SPRING_K, 200);
  assert.equal(CHAIN_K, 100);
  assert.equal(END_LOAD_N, 10);
  for (const [id, bank] of BANKS) {
    const course = courseById(id);
    assert.equal(bank.problems.length, course.lessons.length, id);
    for (const lesson of course.lessons) {
      const problem = bank.problems.find((item) => item.lessonId === lesson.id);
      assert.ok(problem, `${id}:${lesson.id}`);
      for (const side of [problem.primary, problem.follow]) {
        if (side.kind === "numeric") assert.equal(Number.isFinite(side.expect()), true, `${id}:${lesson.id}`);
        else assert.equal(side.options.some((option) => option.value === side.correct), true, `${id}:${lesson.id}`);
      }
      if (problem.primary.kind === "numeric" && problem.follow.kind === "numeric") {
        const left = problem.primary.expect();
        const right = problem.follow.expect();
        const limit = Math.max(problem.primary.tolerance, problem.follow.tolerance, 1e-9);
        assert.ok(Math.abs(left - right) > limit, `${id}:${lesson.id} ${left} vs ${right}`);
      }
      const text = JSON.stringify(problem);
      assert.equal(text.includes("\u2014"), false, `${id}:${lesson.id}`);
      assert.equal(text.includes("\u2013"), false, `${id}:${lesson.id}`);
    }
  }
  const project = JSON.stringify(bank01.problems.find((item) => item.lessonId === "08"));
  assert.equal(project.includes("4.062"), false);
  assert.equal(project.includes("6.223"), false);
});

test("a wrong number does not reveal the answer, and a mark waits for the checks", () => {
  assert.equal(missWithoutAnswer({ dataset: {} }).includes("8.966"), false);
  assert.equal(missWithoutAnswer({ dataset: { miss: "Stay with the equation." } }), "Stay with the equation.");
  const pending = { querySelector: () => ({ dataset: { state: "miss" } }) };
  const root = { querySelectorAll: () => [pending] };
  assert.equal(checksPassed(root), false);
  pending.querySelector = () => ({ dataset: { state: "pass" } });
  assert.equal(checksPassed(root), true);
  assert.equal(checksPassed({ querySelectorAll: () => [] }), true);
  const courseDir = new URL("../courses/", import.meta.url);
  for (const name of readdirSync(courseDir)) {
    const file = new URL(`${name}/js/course.js`, courseDir);
    let source;
    try {
      source = readFileSync(file, "utf8");
    } catch {
      continue;
    }
    assert.equal(source.includes("Yours differs by"), false, name);
    assert.match(source, /missWithoutAnswer\(form\)/, name);
    assert.match(source, /checksPassed\(\)/, name);
  }
});

test("the learning record lists every published course", () => {
  const source = readFileSync(new URL("../src/learn/home.js", import.meta.url), "utf8");
  assert.match(source, /listedCourses\(true\)/);
  assert.match(source, /listedPathways\(true\)/);
  assert.match(source, /listedLabs\(true\)/);
  assert.equal(source.includes('["01", "02", "03", "04"]'), false);
});

function assertLearnFilesHaveNoDash(directory) {
  for (const name of readdirSync(directory)) {
    const url = new URL(name, directory);
    if (statSync(fileURLToPath(url)).isDirectory()) {
      assertLearnFilesHaveNoDash(new URL(`${name}/`, directory));
      continue;
    }
    const text = readFileSync(url, "utf8");
    assert.equal(text.includes("\u2014"), false, fileURLToPath(url));
    assert.equal(text.includes("\u2013"), false, fileURLToPath(url));
  }
}

test("learning pages do not use an em dash", () => {
  assertLearnFilesHaveNoDash(new URL("../src/learn/", import.meta.url));
  for (const file of ["../index.html", "../studio.html"]) {
    const text = readFileSync(new URL(file, import.meta.url), "utf8");
    assert.equal(text.includes("\u2014"), false, file);
    assert.equal(text.includes("\u2013"), false, file);
  }
});
