/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { rooms } from "../rooms.js";
import {
  applyReview,
  daysInWindow,
  hasAnyProgress,
  itemStatus,
  loadBundle,
  localDay,
  progressTotals,
  reviewQueue,
  saveLearn,
  storeReview,
  studioFrontier,
} from "./engine.js";
import { judgeSide, workedSentence } from "./judge.js";
import {
  RESEARCH,
  courseById,
  courseHref,
  lessonById,
  lessonHref,
  listedCourses,
  listedLabs,
  listedPathways,
} from "./map.js";
import { renderAcademyMap, renderDashboard, renderReviews } from "./view.js";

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

function bootHome() {
  const dashboard = document.getElementById("learn-dashboard");
  const map = document.getElementById("learn-map");
  const reviews = document.getElementById("learn-reviews");
  if (!dashboard || !map) return;
  const linkCourse05 = Boolean(document.querySelector('a[href*="05-statics-structural-mechanics"]'));
  const courses = listedCourses(linkCourse05);
  const store = browserStorage();
  const ids = roomIds();
  let problems = new Map();
  let reviewFeedback = new Map();
  let banksRequested = false;

  const paint = () => {
    const bundle = loadBundle(store, courses, ids);
    const started = hasAnyProgress(bundle, courses.map((course) => course.id));
    const statusOf = (courseId, lessonId) => itemStatus(bundle.learn, bundle.legacy.courses[courseId], courseId, lessonId);
    const frontier = studioFrontier(ids, bundle.legacy.studio);
    const frontierRoom = rooms.find((room) => room.id === frontier);
    let continueHref = "studio.html#/push";
    let continueTitle = "Studio";
    if (bundle.learn.last) {
      continueHref = bundle.learn.last.href;
      continueTitle = bundle.learn.last.title;
    } else if (bundle.legacy.studio.length && frontierRoom) {
      continueHref = `studio.html#/${frontierRoom.id}`;
      continueTitle = frontierRoom.title;
    }
    const milestones = [];
    if (bundle.legacy.studio.length > 0) milestones.push("A Studio room is cleared.");
    if (bundle.legacy.studio.length === ids.length) milestones.push("All 40 Studio rooms are cleared.");
    let anyMastery = false;
    const courseRows = courses.map((course) => {
      const totals = progressTotals([course], statusOf);
      if (totals.mastery > 0) anyMastery = true;
      const record = bundle.legacy.courses[course.id];
      if (record && course.lessons.length > 0 && record.complete.length === course.lessons.length) {
        milestones.push(`${course.short} is marked in this browser.`);
      }
      return {
        short: course.short,
        href: courseHref(course),
        marked: totals.marked,
        mastery: totals.mastery,
        total: totals.lessonTotal,
      };
    });
    if (anyMastery) milestones.push("A mastery check is passed.");
    dashboard.replaceChildren(renderDashboard({
      unavailable: bundle.unavailable,
      started,
      continueHref,
      continueTitle,
      courseStart: courseHref(courseById("01")),
      days: started ? daysInWindow(bundle.learn.days, localDay()) : 0,
      courses: courseRows,
      studio: { cleared: bundle.legacy.studio.length, total: ids.length, href: `studio.html#/${frontier || "push"}` },
      milestones,
      recent: bundle.learn.recent.slice(0, 4),
    }));
    map.replaceChildren(renderAcademyMap({
      pathways: listedPathways(linkCourse05),
      courses: courses.map((course) => ({
        short: course.short,
        recommends: course.recommends.map((id) => ({ href: courseHref(courseById(id)), title: courseById(id).short })),
        lessons: course.lessons.map((lesson) => ({
          id: lesson.id,
          title: lesson.title,
          href: lessonHref(course, lesson),
          status: statusOf(course.id, lesson.id),
        })),
      })),
      labs: listedLabs(linkCourse05),
      research: RESEARCH,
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
        href: course && lesson ? lessonHref(course, lesson) : "index.html#your-learning",
        ask: Boolean(problem) && item.queue !== "scheduled",
        problem: problem ? problem.primary : null,
        feedback: reviewFeedback.get(item.id) || null,
      };
    }).filter((card) => card.problem || card.prompt);
    if (reviews) {
      reviews.replaceChildren(renderReviews(cards, (id, answer) => answerReview(id, answer)));
    }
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

  paint();
}

if (typeof document !== "undefined") bootHome();
