/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { chapters, rooms } from "../rooms.js";
import { STUDIO_DIAGNOSTIC, gradeDiagnostic } from "./diagnostic.js";
import {
  applyReview,
  itemStatus,
  LEARN_KEY,
  loadBundle,
  reviewQueue,
  saveLearn,
  storeReview,
  STUDIO_KEY,
  studioFrontier,
} from "./engine.js";
import { judgeSide, workedSentence } from "./judge.js";
import {
  COURSES,
  PATHWAYS,
  CAMPAIGNS,
  RESEARCH,
  courseById,
  courseHref,
  lessonById,
  lessonHref,
  listedCourses,
  listedLabs,
  listedPathways,
} from "./map.js";
import {
  coursePathway,
  filterCourses,
  learningOverview,
  recentLessons,
  resolveContinue,
  sameContinue,
  summariseCourse,
  summarisePathways,
} from "./progress.js";
import { renderAcademyMap, renderDashboard, renderReviews } from "./view.js";
import {
  cardModel,
  clearsThisWeek,
  dayKey,
  noteDay,
  queueMirror,
  readRecord,
  recordHash,
  streakCount,
  writeRecord,
} from "./record.js";
import { downloadCard, progressRing } from "../ui/widgets.js";

const BANKS = {
  "01": () => import("./bank-01.js"),
  "02": () => import("./bank-02.js"),
  "03": () => import("./bank-03.js"),
  "04": () => import("./bank-04.js"),
  "05": () => import("./bank-05.js"),
  "06": () => import("./bank-06.js"),
  "07": () => import("./bank-07.js"),
  "08": () => import("./bank-08.js"),
  "09": () => import("./bank-09.js"),
  "10": () => import("./bank-10.js"),
  "11": () => import("./bank-11.js"),
  "12": () => import("./bank-12.js"),
  "13": () => import("./bank-13.js"),
  "14": () => import("./bank-14.js"),
  "15": () => import("./bank-15.js"),
  "16": () => import("./bank-16.js"),
};

function browserStorage() {
  try {
    return window.localStorage;
  } catch {
    return {
      getItem() {
        throw new Error("unavailable");
      },
      setItem() {
        throw new Error("unavailable");
      },
    };
  }
}

function roomIds() {
  return rooms.map((room) => room.id);
}

async function problemsFor(ids) {
  const found = new Map();
  const courses = [...new Set(ids.map((id) => id.split(":")[0]))];
  await Promise.all(courses.map(async (courseId) => {
    if (!BANKS[courseId]) return;
    const bank = await BANKS[courseId]();
    for (const problem of bank.problems) found.set(`${courseId}:${problem.lessonId}`, problem);
  }));
  return found;
}

function paintFooterCourses() {
  const host = document.getElementById("footer-courses");
  if (!host) return;
  const links = COURSES.filter((course) => course.publication === "available").map((course) => {
    const a = document.createElement("a");
    a.href = courseHref(course);
    a.textContent = course.short;
    return a;
  });
  host.replaceChildren(...links);
}

const COURSE_FILTERS = [
  ["all", "All courses"],
  ["in-progress", "In progress"],
  ["completed", "Completed"],
  ["not-started", "Not started"],
];

function paintHeaderContinue(store, ids) {
  const links = [...document.querySelectorAll("[data-continue='primary']")].filter((link) => !link.closest("#learn-dashboard"));
  if (!links.length) return null;
  const bundle = loadBundle(store, COURSES, ids);
  const destination = resolveContinue(COURSES, bundle);
  for (const link of links) {
    link.href = destination.href;
    link.textContent = destination.label;
    link.setAttribute("aria-label", destination.ariaLabel);
  }
  return destination;
}

function paintPublic(store, ids) {
  const host = document.getElementById("academy-progress");
  if (!host || !store) return;
  try {
    paintRecord(store, ids, host);
  } catch {
    const note = document.getElementById("storage-note");
    if (note) note.textContent = "Storage is limited to this browser. The pages still open.";
  }
}

function paintRecord(store, ids, host) {
  const bundle = loadBundle(store, COURSES, ids);
  const summaries = COURSES.map((course) => summariseCourse(course, bundle.learn, bundle.legacy.courses[course.id]));
  const before = readRecord(store);
  const record = noteDay(before, Date.now());
  if (record.days.length !== before.days.length) {
    writeRecord(store, record);
    queueMirror(store);
  }
  const lessonTotal = summaries.reduce((count, summary) => count + summary.totals.lessonTotal, 0);
  const lessonDone = summaries.reduce((count, summary) => count + summary.totals.marked + summary.totals.mastery, 0);
  host.replaceChildren(
    progressRing({ done: bundle.legacy.studio.length, total: ids.length, label: "Studio rooms cleared. Cleared is not a certificate." }),
    progressRing({ done: lessonDone, total: lessonTotal, label: "Lessons marked or mastered in this browser" }),
  );
  const local = document.createElement("p");
  const streak = streakCount(record.days, dayKey(Date.now()));
  const dayWord = streak === 1 ? "day" : "days";
  local.textContent = `Streak: ${streak} ${dayWord} in this browser. Rooms cleared this week: ${clearsThisWeek(record.clears, Date.now())}. This stays on this device.`;
  host.append(local);
  const actions = document.createElement("div");
  actions.className = "card-actions";
  const offer = (label, title) => {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = label;
    button.addEventListener("click", () => downloadCard(cardModel({
      name: record.name,
      date: dayKey(Date.now()),
      title,
      hash: recordHash(record, bundle.legacy.studio),
    })));
    actions.append(button);
  };
  for (const chapter of chapters) {
    const group = rooms.filter((item) => item.chapter === chapter.id);
    if (group.every((item) => bundle.legacy.studio.includes(item.id))) offer(`Card: ${chapter.title}`, `Studio chapter. ${chapter.title}`);
  }
  if (bundle.legacy.studio.length === ids.length) offer("Card: all forty rooms", "All forty Studio rooms");
  for (const summary of summaries) {
    if (summary.state === "completed") {
      offer(`Card: ${summary.course.short}`, summary.course.title);
    }
  }
  if (actions.childElementCount) host.append(actions);
}

function mountOpeningCheck() {
  const form = document.getElementById("opening-check");
  const status = document.getElementById("opening-check-status");
  const item = STUDIO_DIAGNOSTIC[0];
  if (!form || !status || !item) return;
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const chosen = form.querySelector(`input[name="${item.id}"]:checked`);
    if (!chosen) {
      status.textContent = "Choose one, then check.";
      return;
    }
    const graded = gradeDiagnostic([item], { [item.id]: chosen.value });
    const row = graded[0];
    status.textContent = row && row.ok
      ? "That holds. Nothing else pushes, so the force you add is zero. Open Studio and move a force with your hand."
      : "Not this one. The point stays when the forces cancel. Nothing else pushes here, so add no force.";
  });
}

function bootHome() {
  document.body.dataset.surface = "editorial";
  mountOpeningCheck();
  paintFooterCourses();
  const store = browserStorage();
  const ids = roomIds();
  const dashboard = document.getElementById("learn-dashboard");
  const map = document.getElementById("learn-map");
  const reviews = document.getElementById("learn-reviews");
  if (!dashboard || !map) {
    paintHeaderContinue(store, ids);
    paintPublic(store, ids);
    window.addEventListener("storage", (event) => {
      if (!event.key || event.key === LEARN_KEY || event.key === STUDIO_KEY || event.key.startsWith("academy-course-")) {
        paintHeaderContinue(store, ids);
        paintPublic(store, ids);
      }
    });
    return;
  }
  const courses = listedCourses(true);
  let courseFilter = "all";
  let problems = new Map();
  let reviewFeedback = new Map();
  let banksRequested = false;

  const paint = () => {
    const bundle = loadBundle(store, COURSES, ids);
    const headerDestination = paintHeaderContinue(store, ids);
    const destination = resolveContinue(COURSES, bundle);
    if (headerDestination && !sameContinue(headerDestination, destination)) {
      const link = document.querySelector("header [data-continue='primary']");
      if (link) {
        link.href = destination.href;
        link.textContent = destination.label;
        link.setAttribute("aria-label", destination.ariaLabel);
      }
    }
    const summaries = COURSES.map((course) => summariseCourse(course, bundle.learn, bundle.legacy.courses[course.id]));
    const started = summaries.some((summary) => summary.state !== "not-started");
    const statusOf = (courseId, lessonId) => itemStatus(bundle.learn, bundle.legacy.courses[courseId], courseId, lessonId);
    const frontier = studioFrontier(ids, bundle.legacy.studio);
    const visible = filterCourses(summaries, courseFilter);
    const featured = destination.courseId ? summaries.find((summary) => summary.course.id === destination.courseId) : null;
    const courseRows = visible.map((summary) => {
      const path = coursePathway(summary.course.id);
      const local = resolveContinue(COURSES, bundle, { courseId: summary.course.id });
      const same = local.href === destination.href && (destination.kind === "resume" || destination.kind === "unfinished");
      return {
        idx: summary.course.id,
        title: summary.course.title,
        href: courseHref(summary.course),
        pathway: path ? `Pathway ${path.id}. ${path.title}` : "Pathway",
        sentence: summary.sentence.text,
        actionHref: same ? destination.href : courseHref(summary.course),
        actionLabel: same ? "Continue" : summary.state === "completed" ? "Review" : "Open",
        actionAria: same ? destination.ariaLabel : `${summary.state === "completed" ? "Review" : "Open"} ${summary.course.short}. ${summary.course.title}.`,
        actionPrimary: same,
      };
    });
    const emptyCourses = courseFilter === "in-progress"
      ? "No course is in progress in this browser."
      : courseFilter === "completed"
        ? "No course is completed in this browser."
        : courseFilter === "not-started"
          ? "Every published course has a stored record."
          : "No course is published.";
    dashboard.replaceChildren(renderDashboard({
      unavailable: bundle.unavailable,
      started,
      destination: {
        ...destination,
        courseSentence: featured ? featured.sentence.text : "",
        detail: destination.kind === "next-course"
          ? "The courses with a stored record are completed. The next published course is still not started."
          : "Every published course with a stored record is completed.",
      },
      courseStart: courseHref(courseById("01")),
      pathsHref: "pathways.html",
      overview: learningOverview(summaries),
      filters: COURSE_FILTERS.map(([id, label]) => ({ id, label, pressed: id === courseFilter })),
      onFilter: (id) => {
        courseFilter = id;
        paint();
      },
      courses: courseRows,
      emptyCourses,
      pathways: summarisePathways(PATHWAYS, summaries),
      studio: { cleared: bundle.legacy.studio.length, total: ids.length, href: `studio.html#/${frontier || "push"}` },
      recent: recentLessons(COURSES, bundle.learn).slice(0, 4),
    }));
    const sheet = dashboard.closest(".sheet");
    sheet?.querySelector(":scope > .learn-feature")?.remove();
    if (started && sheet) {
      const feature = dashboard.querySelector(".learn-feature");
      if (feature) sheet.prepend(feature);
    }
    map.replaceChildren(renderAcademyMap({
      pathways: listedPathways(true),
      courses: courses.map((course) => ({
        short: course.short,
        required: course.requiredPrerequisites.filter((item) => item.course).map((item) => ({ href: courseHref(courseById(item.course)), title: courseById(item.course).short })),
        review: course.recommendedReview.filter((item) => item.course).map((item) => ({ href: courseHref(courseById(item.course)), title: courseById(item.course).short })),
        recommends: course.recommends.map((id) => ({ href: courseHref(courseById(id)), title: courseById(id).short })),
        lessons: course.lessons.map((lesson) => ({
          id: lesson.id,
          title: lesson.title,
          href: lessonHref(course, lesson),
          status: statusOf(course.id, lesson.id),
        })),
      })),
      labs: listedLabs(true),
      research: RESEARCH,
      campaigns: CAMPAIGNS,
    }));
    const queue = reviewQueue(bundle.learn.reviews, Date.now()).filter((item) => item.queue !== "scheduled" || reviewFeedback.has(item.id));
    const cards = queue.map((item) => {
      const [courseId, lessonId] = item.id.split(":");
      const course = courseById(courseId);
      const lesson = course ? lessonById(course, lessonId) : null;
      const problem = problems.get(item.id);
      return {
        id: item.id,
        queue: item.queue,
        course: course ? course.short : courseId,
        prompt: problem ? problem.primary.prompt : "Open the source lesson to review this concept.",
        href: course && lesson ? lessonHref(course, lesson) : "learning.html",
        ask: Boolean(problem) && item.queue !== "scheduled",
        problem: problem ? problem.primary : null,
        feedback: reviewFeedback.get(item.id) || null,
      };
    }).filter((card) => card.problem || card.prompt);
    if (reviews) {
      reviews.replaceChildren(renderReviews(cards, (id, answer) => answerReview(id, answer)));
    }
    paintPublic(store, ids);
    if (queue.length && !banksRequested) {
      banksRequested = true;
      problemsFor(queue.map((item) => item.id)).then((loaded) => {
        problems = loaded;
        paint();
      }).catch(() => {});
    }
  };

  const answerReview = (id, answer) => {
    const problem = problems.get(id);
    if (!problem) return;
    const judged = judgeSide(problem.primary, answer);
    if (judged.verdict === "invalid") {
      reviewFeedback.set(id, { tone: "invalid", message: judged.message });
      paint();
      return;
    }
    const correct = judged.verdict === "correct";
    const bundle = loadBundle(store, courses, ids);
    const review = bundle.learn.reviews[id];
    if (!review) return;
    saveLearn(store, storeReview(bundle.learn, id, applyReview(review, correct, Date.now())));
    const message = correct
      ? `Correct. ${problem.primary.kind === "numeric" ? workedSentence(problem.primary) : judged.message}`
      : `${judged.verdict === "partial" ? "Partly correct. " : "Incorrect. "}${problem.primary.hint}`;
    reviewFeedback.set(id, {
      tone: correct ? "correct" : judged.verdict === "partial" ? "partial" : "incorrect",
      message,
    });
    if (correct) problems.delete(id);
    paint();
  };

  window.addEventListener("storage", (event) => {
    if (!event.key || event.key === LEARN_KEY || event.key === STUDIO_KEY || event.key.startsWith("academy-course-")) paint();
  });
  paint();
}

if (typeof document !== "undefined") bootHome();
