import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

import {
  LEARN_KEY,
  STUDIO_KEY,
  emptyState,
  loadBundle,
  normaliseState,
  noteMastery,
  noteVisit,
  saveLearn,
} from "../src/learn/engine.js";
import { COURSES, courseById, lessonHref } from "../src/learn/map.js";
import {
  filterCourses,
  learningOverview,
  lessonAt,
  pathwayLine,
  recentLessons,
  progressSentence,
  resolveContinue,
  summariseCourse,
  summarisePathways,
} from "../src/learn/progress.js";
import { PATHWAYS } from "../src/learn/map.js";
import { readingKind } from "../src/learn/reading.js";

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

function bundle(learn, legacyCourses = {}, studio = []) {
  return { learn: learn || emptyState(), legacy: { courses: legacyCourses, studio }, unavailable: false };
}

function lesson(course, id) {
  return course.lessons.find((item) => item.id === id);
}

function visit(state, course, id, at) {
  return noteVisit(state, {
    courseId: course.id,
    lessonId: id,
    href: lessonHref(course, lesson(course, id)),
    title: `${course.short}. ${lesson(course, id).title}`,
    now: at,
    day: "2026-12-04",
  });
}

const c01 = courseById("01");
const c02 = courseById("02");
const c14 = courseById("14");
const shuffled = [c02, c14, c01];

test("a new learner has no resume destination", () => {
  const dest = resolveContinue(COURSES, bundle(emptyState()));
  assert.equal(dest.kind, "start");
  assert.equal(dest.label, "Start learning");
  assert.equal(dest.href, "courses.html");
  assert.equal(dest.lessonId, "");
  const overview = learningOverview(COURSES.map((course) => summariseCourse(course, emptyState(), null)));
  assert.deepEqual(overview, {
    coursesStarted: 0,
    coursesCompleted: 0,
    lessonsMarked: 0,
    lessonsMastered: 0,
    lessonsVisited: 0,
  });
});

test("a visit without a mark is in progress and is not a completed course", () => {
  const learn = visit(emptyState(), c01, "03", 40);
  const summary = summariseCourse(c01, learn, { visited: ["03"], complete: [] });
  assert.equal(summary.state, "in-progress");
  assert.equal(summary.totals.inProgress, 1);
  assert.equal(summary.totals.marked, 0);
  assert.equal(summary.totals.mastery, 0);
  assert.match(summary.sentence.text, /Started\. 1 lesson visited\. 0 of 9 lessons marked\./);
  const dest = resolveContinue(COURSES, bundle(learn));
  assert.equal(dest.kind, "resume");
  assert.equal(dest.courseId, "01");
  assert.equal(dest.lessonId, "03");
  assert.equal(dest.href, lessonHref(c01, lesson(c01, "03")));
});

test("a marked lesson stays marked and is not counted as a visit", () => {
  const summary = summariseCourse(c01, emptyState(), { visited: ["00"], complete: ["00"] });
  assert.equal(summary.totals.marked, 1);
  assert.equal(summary.totals.inProgress, 0);
  assert.equal(summary.state, "in-progress");
  const dest = resolveContinue(shuffled, bundle(emptyState(), { "01": { visited: ["00"], complete: ["00"] } }));
  assert.equal(dest.reason, "unfinished");
  assert.equal(dest.courseId, "01");
  assert.equal(dest.lessonId, "01");
});

test("mastery is separate from marking", () => {
  const learn = noteMastery(emptyState(), "01:01", 80);
  const summary = summariseCourse(c01, learn, { visited: [], complete: [] });
  assert.equal(summary.lessons.find((item) => item.id === "01").status, "mastery");
  assert.equal(summary.totals.mastery, 1);
  assert.equal(summary.totals.marked, 0);
  assert.equal(summary.state, "in-progress");
  const dest = resolveContinue(COURSES, bundle(learn));
  assert.equal(dest.lessonId, "01");
  assert.equal(dest.reason, "latest-activity");
});

test("the later timestamp wins across courses", () => {
  let learn = visit(emptyState(), c01, "00", 10);
  learn = visit(learn, c02, "04", 90);
  const dest = resolveContinue(COURSES, bundle(learn));
  assert.equal(dest.courseId, "02");
  assert.equal(dest.lessonId, "04");
});

test("equal timestamps follow the stored last lesson", () => {
  const first = lessonHref(c01, lesson(c01, "02"));
  const second = lessonHref(c02, lesson(c02, "00"));
  const learn = {
    ...emptyState(),
    last: { id: "02:00", href: second, title: "Course 02", at: 100 },
    recent: [
      { id: "02:00", href: second, title: "Course 02", at: 100 },
      { id: "01:02", href: first, title: "Course 01", at: 100 },
    ],
    items: {
      "01:02": { status: "in-progress", check: { stage: "primary", misses: 0, revealed: false }, masteryAt: null },
      "02:00": { status: "in-progress", check: { stage: "primary", misses: 0, revealed: false }, masteryAt: null },
    },
  };
  const dest = resolveContinue([c02, c01], bundle(learn));
  assert.equal(dest.courseId, "02");
  assert.equal(dest.lessonId, "00");
});

test("equal timestamps with no last pointer use course id then lesson id", () => {
  const learn = {
    ...emptyState(),
    recent: [
      { id: "02:00", href: lessonHref(c02, lesson(c02, "00")), title: "Two", at: 100 },
      { id: "01:03", href: lessonHref(c01, lesson(c01, "03")), title: "One", at: 100 },
    ],
  };
  const dest = resolveContinue([c02, c01], bundle(learn));
  assert.equal(dest.courseId, "01");
  assert.equal(dest.lessonId, "03");
});

test("legacy records without timestamps do not follow array order", () => {
  const legacy = {
    "02": { visited: ["01"], complete: [] },
    "01": { visited: ["04"], complete: ["00"] },
  };
  const dest = resolveContinue([c14, c02, c01], bundle(emptyState(), legacy));
  assert.equal(dest.reason, "unfinished");
  assert.equal(dest.courseId, "01");
  assert.equal(dest.lessonId, "04");
  assert.equal(dest.href.includes("/labs/"), false);
});

test("a missing timestamp and missing fields still resolve", () => {
  const learn = normaliseState({
    items: { "01:00": { status: "in-progress" } },
    last: { id: "01:00", href: lessonHref(c01, lesson(c01, "00")), title: "Entering" },
  });
  assert.equal(learn.last.at, 0);
  const dest = resolveContinue(COURSES, bundle(learn, { "02": { visited: ["03"] } }));
  assert.equal(dest.reason, "unfinished");
  assert.equal(dest.courseId, "01");
  assert.equal(dest.lessonId, "00");
});

test("corrupt learning JSON does not hide a readable course record", () => {
  const storage = memory({
    [LEARN_KEY]: "{",
    "academy-course-04": JSON.stringify({ visited: ["02"], complete: [] }),
    [STUDIO_KEY]: "{",
  });
  const loaded = loadBundle(storage, COURSES, ["push"]);
  const dest = resolveContinue(COURSES, loaded);
  assert.equal(dest.courseId, "04");
  assert.equal(dest.lessonId, "02");
  assert.equal(storage.getItem("academy-course-04"), JSON.stringify({ visited: ["02"], complete: [] }));
});

test("an unknown course id and a missing lesson URL are not opened", () => {
  const gone = "courses/01-engineering-foundations/lessons/gone.html";
  const learn = {
    ...emptyState(),
    last: { id: "99:00", href: gone, title: "Missing", at: 50 },
    items: { "99:00": { status: "in-progress", check: { stage: "primary", misses: 0, revealed: false }, masteryAt: null } },
  };
  const dest = resolveContinue(COURSES, bundle(learn));
  assert.equal(dest.kind, "start");
  assert.equal(dest.href.includes("gone.html"), false);
  const found = lessonAt(COURSES, gone, "01:00");
  assert.equal(found.lesson.id, "00");
  assert.equal(lessonHref(found.course, found.lesson).includes("gone.html"), false);
});

test("the first and last lessons of a course can both be the resume point", () => {
  const first = resolveContinue(COURSES, bundle(visit(emptyState(), c01, "00", 5)));
  assert.equal(first.lessonId, "00");
  assert.equal(first.href, lessonHref(c01, lesson(c01, "00")));
  const last = resolveContinue(COURSES, bundle(visit(emptyState(), c14, "20", 5)));
  assert.equal(last.courseId, "14");
  assert.equal(last.lessonId, "20");
  assert.equal(last.href, lessonHref(c14, lesson(c14, "20")));
});

test("a completed course is not described as unfinished", () => {
  const ids = c01.lessons.map((item) => item.id);
  const summary = summariseCourse(c01, emptyState(), { visited: ids, complete: ids });
  assert.equal(summary.state, "completed");
  assert.equal(summary.totals.mastery, 0);
  assert.match(summary.sentence.text, /Completed\. 9 of 9 lessons marked or mastered\. 0 mastery checks passed\./);
  const dest = resolveContinue([c01], bundle(emptyState(), { "01": { visited: ids, complete: ids } }));
  assert.equal(dest.kind, "catalogue");
  assert.equal(dest.href, "courses.html");
  const next = resolveContinue(COURSES, bundle(emptyState(), { "01": { complete: ids } }));
  assert.equal(next.kind, "next-course");
  assert.equal(next.courseId, "02");
  assert.equal(next.href.includes("/lessons/"), false);
});

test("visits without mastery do not complete a course", () => {
  const ids = c01.lessons.map((item) => item.id);
  const summary = summariseCourse(c01, emptyState(), { visited: ids, complete: [] });
  assert.equal(summary.state, "in-progress");
  assert.equal(summary.totals.marked, 0);
  assert.equal(summary.totals.mastery, 0);
  assert.equal(summary.totals.inProgress, ids.length);
  const dest = resolveContinue([c01], bundle(emptyState(), { "01": { visited: ids, complete: [] } }));
  assert.equal(dest.lessonId, "08");
  assert.equal(dest.reason, "unfinished");
});

test("every lesson can be marked while mastery stays at zero", () => {
  const ids = c02.lessons.map((item) => item.id);
  const summary = summariseCourse(c02, emptyState(), { visited: [], complete: ids });
  assert.equal(summary.state, "completed");
  assert.equal(summary.totals.marked, ids.length);
  assert.equal(summary.totals.mastery, 0);
});

test("a laboratory address is not a lesson and does not complete one", () => {
  assert.equal(readingKind("/courses/02-python-engineering/labs/arrays.html", "lab", "course lab wide"), "laboratory");
  const learn = {
    ...emptyState(),
    last: {
      id: "01:lab",
      href: "courses/01-engineering-foundations/labs/vectors.html",
      title: "Vector laboratory",
      at: 70,
    },
  };
  const dest = resolveContinue(COURSES, bundle(learn));
  assert.equal(dest.kind, "start");
  assert.equal(dest.href.includes("/labs/"), false);
  const summary = summariseCourse(c01, learn, null);
  assert.equal(summary.state, "not-started");
  assert.equal(summary.totals.marked, 0);
});

test("progress for one course does not invent progress for the others", () => {
  const legacy = { "14": { visited: ["20"], complete: [] } };
  const summaries = COURSES.map((course) => summariseCourse(course, emptyState(), legacy[course.id]));
  const overview = learningOverview(summaries);
  assert.equal(overview.coursesStarted, 1);
  assert.equal(overview.coursesCompleted, 0);
  assert.equal(summaries.filter((item) => item.state === "not-started").length, 13);
  const dest = resolveContinue(COURSES, bundle(emptyState(), legacy));
  assert.equal(dest.courseId, "14");
  assert.equal(dest.lessonId, "20");
  const paths = summarisePathways(PATHWAYS, summaries);
  const partial = paths.find((path) => path.id === "10");
  assert.equal(partial.publication, "partial");
  assert.match(partial.text, /^Partly open\./);
  assert.equal(partial.text.includes("finished"), false);
});

test("a later read sees newer progress and does not rewrite the old keys", () => {
  const storage = memory({
    "academy-course-01": JSON.stringify({ visited: ["00"], complete: [] }),
    [STUDIO_KEY]: JSON.stringify(["push"]),
  });
  const beforeCourse = storage.getItem("academy-course-01");
  const beforeStudio = storage.getItem(STUDIO_KEY);
  const first = resolveContinue(COURSES, loadBundle(storage, COURSES, ["push"]));
  assert.equal(first.courseId, "01");
  const saved = visit(emptyState(), c14, "02", 15);
  assert.equal(saveLearn(storage, saved), true);
  const second = resolveContinue(COURSES, loadBundle(storage, COURSES, ["push"]));
  assert.equal(second.courseId, "14");
  assert.equal(second.lessonId, "02");
  assert.notEqual(second.href, first.href);
  assert.equal(storage.getItem("academy-course-01"), beforeCourse);
  assert.equal(storage.getItem(STUDIO_KEY), beforeStudio);
  assert.equal(storage.getItem(LEARN_KEY).includes("\"extra\""), false);
});

test("an older record with an unknown field is left unread rather than rewritten", () => {
  const raw = JSON.stringify({ version: 1, items: {}, extra: { keep: true }, last: null });
  const storage = memory({ [LEARN_KEY]: raw });
  resolveContinue(COURSES, loadBundle(storage, COURSES, []));
  assert.equal(storage.getItem(LEARN_KEY), raw);
});

test("studio room progress is not an academy continue destination", () => {
  const dest = resolveContinue(COURSES, bundle(emptyState(), {}, ["push", "still"]));
  assert.equal(dest.kind, "start");
  assert.equal(dest.href, "courses.html");
});

test("filters and pathway wording stay attached to the real states", () => {
  const summaries = [
    summariseCourse(c01, emptyState(), { visited: ["00"], complete: [] }),
    summariseCourse(c02, emptyState(), { visited: c02.lessons.map((item) => item.id), complete: c02.lessons.map((item) => item.id) }),
  ];
  assert.equal(filterCourses(summaries, "in-progress").length, 1);
  assert.equal(filterCourses(summaries, "completed")[0].course.id, "02");
  assert.equal(filterCourses(summaries, "not-started").length, 0);
  assert.equal(filterCourses(summaries, "all").length, 2);
  assert.equal(pathwayLine({ publication: "partial", courseCount: 2, completed: 2 }), "Partly open. 2 of 2 courses completed in this browser.");
  assert.equal(pathwayLine({ publication: "planned", courseCount: 0, completed: 0 }), "Planned. No course is published on this pathway.");
});

test("homepage, course boot, and the lesson shell call the same resolver", () => {
  const home = readFileSync(new URL("../src/learn/home.js", import.meta.url), "utf8");
  const boot = readFileSync(new URL("../src/learn/course-boot.js", import.meta.url), "utf8");
  const view = readFileSync(new URL("../src/learn/view.js", import.meta.url), "utf8");
  assert.equal(home.includes("resolveContinue"), true);
  assert.equal(boot.includes("resolveContinue"), true);
  assert.equal(home.includes('continueHref = "studio.html#/push"'), false);
  assert.equal(boot.includes("continueTitle: open"), false);
  assert.equal(view.includes('data-continue": "primary"'), true);
  const learn = visit(emptyState(), c02, "11", 33);
  const stored = bundle(learn, { "01": { visited: ["00"], complete: ["00"] } });
  const header = resolveContinue(COURSES, stored);
  const dashboard = resolveContinue(COURSES, stored);
  const index = resolveContinue(COURSES, stored);
  const lesson = resolveContinue(COURSES, stored);
  assert.equal(header.href, dashboard.href);
  assert.equal(header.href, index.href);
  assert.equal(header.href, lesson.href);
  assert.equal(header.label, "Continue");
  assert.equal(header.courseId, "02");
  assert.equal(header.lessonId, "11");
  const local = resolveContinue(COURSES, stored, { courseId: "01" });
  assert.equal(local.courseId, "01");
  assert.notEqual(local.href, header.href);
});

test("blocked storage resolves to the catalogue without throwing", () => {
  const blocked = {
    getItem() {
      throw new Error("denied");
    },
    setItem() {
      throw new Error("denied");
    },
  };
  const loaded = loadBundle(blocked, COURSES, ["push"]);
  assert.equal(loaded.unavailable, true);
  const dest = resolveContinue(COURSES, loaded);
  assert.equal(dest.kind, "start");
  assert.equal(dest.href, "courses.html");
  const sentence = progressSentence({ lessonTotal: 9, marked: 0, mastery: 0, inProgress: 1 });
  assert.equal(sentence.state, "In progress");
  assert.equal(sentence.done, 0);
});

test("recent lessons use the current file and skip a laboratory", () => {
  const course = courseById("01");
  const list = recentLessons(COURSES, {
    recent: [
      { id: "01:00", href: "courses/01-engineering-foundations/labs/vectors.html", title: "lab", at: 3 },
      { id: "01:00", href: "courses/01-engineering-foundations/lessons/gone.html", title: "stale", at: 2 },
      { id: "99:00", href: "missing.html", title: "missing", at: 1 },
    ],
  });
  assert.equal(list.length, 1);
  assert.equal(list[0].href, lessonHref(course, course.lessons[0]));
  assert.equal(list[0].title.includes(course.lessons[0].title), true);
});
