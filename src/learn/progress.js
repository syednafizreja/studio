/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   One reading of the learning record. Writes nothing.
   academy-learn-v1 and academy-course-01 through academy-course-14 keep their names. */

import { itemStatus, progressTotals, readCourseRecord } from "./engine.js";
import { pathwayOf } from "./front.js";
import { courseHref, lessonHref } from "./map.js";

function countPhrase(count, one, many) {
  return `${count} ${count === 1 ? one : many}`;
}

export function progressSentence(totals) {
  const total = Number(totals?.lessonTotal) || 0;
  const marked = Number(totals?.marked) || 0;
  const mastery = Number(totals?.mastery) || 0;
  const visited = Number(totals?.inProgress) || 0;
  const settled = marked + mastery;
  let state = "Not started";
  if (total > 0 && settled >= total) state = "Completed";
  else if (visited + settled > 0) state = "In progress";
  const visitedText = countPhrase(visited, "lesson visited", "lessons visited");
  const markedText = `${marked} of ${total} lessons marked`;
  const masteryText = countPhrase(mastery, "mastery check passed", "mastery checks passed");
  let text = `Not started. ${visitedText}. ${markedText}.`;
  if (state === "Completed") text = `Completed. ${settled} of ${total} lessons marked or mastered. ${masteryText}.`;
  else if (state === "In progress" && marked === 0 && mastery === 0) text = `Started. ${visitedText}. ${markedText}.`;
  else if (state === "In progress") text = `In progress. ${visitedText}. ${markedText}. ${masteryText}.`;
  return { state, done: settled, total, visited, marked, mastery, text };
}

export function summariseCourse(course, learn, legacyRecord) {
  const known = (course?.lessons || []).map((lesson) => lesson.id);
  const record = readCourseRecord(legacyRecord, known);
  const statusOf = (lessonId) => itemStatus(learn, record, course.id, lessonId);
  const totals = progressTotals([course], (_courseId, lessonId) => statusOf(lessonId));
  const lessons = (course.lessons || [])
    .filter((lesson) => lesson.publication !== "planned")
    .map((lesson) => ({
      id: lesson.id,
      file: lesson.file,
      title: lesson.title,
      href: lessonHref(course, lesson),
      status: statusOf(lesson.id),
    }));
  const sentence = progressSentence(totals);
  const state = sentence.state === "Completed" ? "completed" : sentence.state === "In progress" ? "in-progress" : "not-started";
  return { course, totals, lessons, state, sentence };
}

export function learningOverview(summaries) {
  return {
    coursesStarted: summaries.filter((summary) => summary.state !== "not-started").length,
    coursesCompleted: summaries.filter((summary) => summary.state === "completed").length,
    lessonsMarked: summaries.reduce((count, summary) => count + summary.totals.marked, 0),
    lessonsMastered: summaries.reduce((count, summary) => count + summary.totals.mastery, 0),
    lessonsVisited: summaries.reduce((count, summary) => count + summary.totals.inProgress, 0),
  };
}

export function filterCourses(summaries, filter) {
  if (filter === "in-progress" || filter === "completed" || filter === "not-started") {
    return summaries.filter((summary) => summary.state === filter);
  }
  return summaries.slice();
}

function publicationWord(publication) {
  if (publication === "available") return "Available now";
  if (publication === "partial") return "Partly open";
  if (publication === "planned") return "Planned";
  return "Unspecified";
}

export function summarisePathways(pathways, summaries) {
  return (pathways || []).map((path) => {
    const mine = summaries.filter((summary) => (path.courses || []).includes(summary.course.id));
    const completed = mine.filter((summary) => summary.state === "completed").length;
    const started = mine.filter((summary) => summary.state === "in-progress").length;
    return {
      id: path.id,
      title: path.title,
      publication: path.publication,
      href: path.href || null,
      courseCount: mine.length,
      completed,
      started,
      notStarted: mine.length - completed - started,
      text: pathwayLine({
        publication: path.publication,
        courseCount: mine.length,
        completed,
      }),
    };
  });
}

export function pathwayLine({ publication, courseCount, completed }) {
  const word = publicationWord(publication);
  if (!courseCount) return `${word}. No course is published on this pathway.`;
  return `${word}. ${completed} of ${courseCount} ${courseCount === 1 ? "course" : "courses"} completed in this browser.`;
}

function normalPath(href) {
  return String(href || "").replace(/\\/g, "/").split("#")[0].split("?")[0];
}

function lookupId(courses, id) {
  if (typeof id !== "string" || !id.includes(":")) return null;
  const [courseId, lessonId] = id.split(":");
  const course = courses.find((item) => item.id === courseId && item.publication !== "planned");
  const lesson = course?.lessons?.find((item) => item.id === lessonId && item.publication !== "planned");
  if (!course || !lesson) return null;
  return { course, lesson };
}

export function recentLessons(courses, learn) {
  const seen = new Set();
  const list = [];
  for (const entry of learn?.recent || []) {
    if (normalPath(entry?.href).includes("/labs/")) continue;
    const found = lessonAt(courses, entry?.href, entry?.id);
    if (!found) continue;
    const key = `${found.course.id}:${found.lesson.id}`;
    if (seen.has(key)) continue;
    seen.add(key);
    list.push({
      href: lessonHref(found.course, found.lesson),
      title: `${found.course.short}. ${found.lesson.title}`,
      id: key,
    });
  }
  return list;
}

export function lessonAt(courses, href, id) {
  const path = normalPath(href);
  if (path) {
    for (const course of courses) {
      if (!course || course.publication === "planned") continue;
      for (const lesson of course.lessons || []) {
        if (lesson.publication === "planned") continue;
        const full = lessonHref(course, lesson);
        if (path === full || path.endsWith(`/${course.folder}/lessons/${lesson.file}`)) {
          return { course, lesson };
        }
      }
    }
  }
  return lookupId(courses, id);
}

function timedAt(value) {
  return Number.isFinite(value) && value > 0;
}

function consider(list, courses, href, id, at, pool) {
  if (!timedAt(at)) return;
  const found = lessonAt(courses, href, id);
  if (!found || (pool && !pool.has(found.course.id))) return;
  if (normalPath(href).includes("/labs/")) return;
  list.push({
    course: found.course,
    lesson: found.lesson,
    at,
    key: `${found.course.id}:${found.lesson.id}`,
  });
}

function bestTimed(courses, bundle, pool) {
  const learn = bundle?.learn || {};
  const list = [];
  if (learn.last) consider(list, courses, learn.last.href, learn.last.id, learn.last.at, pool);
  for (const entry of learn.recent || []) consider(list, courses, entry.href, entry.id, entry.at, pool);
  for (const [key, item] of Object.entries(learn.items || {})) {
    consider(list, courses, "", key, item?.masteryAt, pool);
  }
  if (!list.length) return null;
  const max = Math.max(...list.map((item) => item.at));
  const top = list.filter((item) => item.at === max);
  const lastHref = normalPath(learn.last?.href);
  const lastFound = learn.last && !lastHref.includes("/labs/") ? lessonAt(courses, learn.last.href, learn.last.id) : null;
  const lastId = lastFound ? `${lastFound.course.id}:${lastFound.lesson.id}` : "";
  if (lastId && timedAt(learn.last.at) && learn.last.at === max && (!pool || pool.has(lastFound.course.id))) {
    const preferred = top.find((item) => item.key === lastId);
    if (preferred) return preferred;
  }
  top.sort((a, b) => {
    if (a.course.id !== b.course.id) return a.course.id < b.course.id ? -1 : 1;
    if (a.lesson.id !== b.lesson.id) return a.lesson.id < b.lesson.id ? -1 : 1;
    return 0;
  });
  return top[0];
}

function resume(course, lesson, reason) {
  return {
    kind: "resume",
    href: lessonHref(course, lesson),
    label: "Continue",
    ariaLabel: `Continue: ${course.short}. ${lesson.title}.`,
    courseId: course.id,
    lessonId: lesson.id,
    courseShort: course.short,
    courseTitle: course.title,
    lessonTitle: lesson.title,
    reason,
  };
}

function courseLink(kind, course, label, reason) {
  return {
    kind,
    href: courseHref(course),
    label,
    ariaLabel: `${label}. ${course.short}. ${course.title}.`,
    courseId: course.id,
    lessonId: "",
    courseShort: course.short,
    courseTitle: course.title,
    lessonTitle: "",
    reason,
  };
}

const CATALOGUE = {
  kind: "catalogue",
  href: "courses.html",
  label: "Browse courses",
  ariaLabel: "Browse the course catalogue.",
  courseId: "",
  lessonId: "",
  courseShort: "",
  courseTitle: "",
  lessonTitle: "",
  reason: "catalogue",
};

const START = {
  kind: "start",
  href: "courses.html",
  label: "Start learning",
  ariaLabel: "Start learning. Browse the course catalogue.",
  courseId: "",
  lessonId: "",
  courseShort: "",
  courseTitle: "",
  lessonTitle: "",
  reason: "no-progress",
};

function byCourseId(a, b) {
  if (a.course.id === b.course.id) return 0;
  return a.course.id < b.course.id ? -1 : 1;
}

function unfinishedLesson(summary) {
  if (summary.state !== "in-progress") return null;
  const open = summary.lessons.filter((lesson) => lesson.status === "in-progress");
  if (open.length) return open[open.length - 1];
  return summary.lessons.find((lesson) => lesson.status !== "completed" && lesson.status !== "mastery") || null;
}

export function resolveContinue(courses, bundle, options = {}) {
  const listed = (Array.isArray(courses) ? courses : []).filter((course) => course && course.publication !== "planned");
  const poolList = options.courseId ? listed.filter((course) => course.id === options.courseId) : listed;
  const pool = new Set(poolList.map((course) => course.id));
  const learn = bundle?.learn || {};
  const legacy = bundle?.legacy?.courses || {};
  const summaries = poolList.map((course) => summariseCourse(course, learn, legacy[course.id]));
  const timed = bestTimed(listed, bundle, pool);
  if (timed) return resume(timed.course, timed.lesson, "latest-activity");

  const open = summaries.filter((summary) => summary.state === "in-progress").sort(byCourseId);
  for (const summary of open) {
    const lesson = unfinishedLesson(summary);
    if (!lesson) continue;
    return {
      kind: "unfinished",
      href: lesson.href,
      label: "Continue",
      ariaLabel: `Continue: ${summary.course.short}. ${lesson.title}.`,
      courseId: summary.course.id,
      lessonId: lesson.id,
      courseShort: summary.course.short,
      courseTitle: summary.course.title,
      lessonTitle: lesson.title,
      reason: "unfinished",
    };
  }

  if (options.courseId) {
    const summary = summaries[0];
    if (!summary) return { ...CATALOGUE, reason: "unknown-course" };
    if (summary.state === "completed") return courseLink("review", summary.course, "Review", "course-complete");
    return courseLink("open", summary.course, "Open", "not-started");
  }

  if (!summaries.some((summary) => summary.state !== "not-started")) return { ...START };
  const next = summaries.filter((summary) => summary.state === "not-started").sort(byCourseId)[0];
  if (next) return courseLink("next-course", next.course, `Open ${next.course.short}`, "next-not-started");
  return { ...CATALOGUE, reason: "all-complete" };
}

export function sameContinue(a, b) {
  return Boolean(a && b && a.href === b.href && a.label === b.label);
}

export function coursePathway(courseId) {
  return pathwayOf(courseId);
}
