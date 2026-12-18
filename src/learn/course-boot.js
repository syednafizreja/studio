/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Attaches the shared record to a course page. Writes only academy-learn-v1. */

import {
  applyAttempt,
  applyReview,
  revealCheck,
  emptyCheck,
  itemStatus,
  LEARN_KEY,
  loadBundle,
  localDay,
  noteMastery,
  noteVisit,
  progressTotals,
  saveLearn,
  storeCheck,
  storeReview,
  STUDIO_KEY,
} from "./engine.js";
import { judgeSide, sideOf, toleranceSentence, workedSentence } from "./judge.js";
import {
  COURSES,
  courseById,
  courseFromPath,
  courseHref,
  lessonById,
  lessonHref,
  previousLesson,
  siteRootFromPath,
} from "./map.js";
import { resolveContinue, summariseCourse } from "./progress.js";
import { applyReading, readingKind, refreshProgress, relocateCourseBar } from "./reading.js";
import { renderCoursePanel, renderLessonChrome, renderMastery, renderPractice, renderReviews } from "./view.js";
import { mountSiteChrome } from "../ui/chrome.js";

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

function ensureCss() {
  if (document.querySelector("link[data-learn-css]")) return;
  const link = document.createElement("link");
  link.rel = "stylesheet";
  link.href = new URL("./learn.css", import.meta.url).href;
  link.dataset.learnCss = "1";
  document.head.append(link);
}

function here(href) {
  return siteRootFromPath(location.pathname) + href;
}

function bindHeaderContinue(bundle) {
  const destination = resolveContinue(COURSES, bundle);
  const header = document.querySelector("header");
  if (!header) return destination;
  let link = header.querySelector("[data-continue='primary']");
  if (!link) {
    link = document.createElement("a");
    link.className = "learn-primary learn-header-continue";
    link.dataset.continue = "primary";
    const progress = header.querySelector("#progress");
    (progress || header.querySelector("a.mark") || header).insertAdjacentElement("afterend", link);
  }
  link.href = here(destination.href);
  link.textContent = destination.label;
  link.setAttribute("aria-label", destination.ariaLabel);
  return destination;
}

function objectiveText() {
  const heading = document.getElementById("objectives");
  const list = heading?.nextElementSibling;
  const item = list?.tagName === "UL" ? list.querySelector("li") : null;
  return item ? item.textContent.trim() : "";
}

function feedbackFor(attempt, judged, side, problem) {
  if (attempt.kind === "invalid") {
    return { tone: "invalid", title: "Enter a value", message: judged.message, invalid: true };
  }
  if (attempt.kind === "correct-advance" || attempt.kind === "mastery") {
    const message = side.kind === "numeric" ? workedSentence(side) : judged.message;
    return {
      tone: attempt.kind === "mastery" ? "mastery" : "correct",
      title: attempt.kind === "mastery" ? "Mastery check passed" : "Correct",
      message,
    };
  }
  if (attempt.kind === "revealed-advance") {
    return {
      tone: "worked",
      title: "Worked example available",
      message: "The worked value was entered. A new problem checks the same idea.",
    };
  }
  if (attempt.kind === "hint" || attempt.kind === "partial-hint") {
    const partial = attempt.kind === "partial-hint";
    return {
      tone: partial ? "partial" : "hint",
      title: partial ? "Partly correct" : "Incorrect",
      extra: "Hint available",
      message: judged.message,
      hint: side.hint,
      openHint: true,
      invalid: true,
    };
  }
  if (attempt.kind === "step" || attempt.kind === "partial-step") {
    const partial = attempt.kind === "partial-step";
    return {
      tone: "step",
      title: partial ? "Partly correct" : "Incorrect",
      message: judged.message,
      hint: side.hint,
      step: side.step,
      openHint: true,
      openStep: true,
      invalid: true,
    };
  }
  if (attempt.kind === "near" || attempt.kind === "partial-near") {
    const partial = attempt.kind === "partial-near";
    return {
      tone: "step",
      title: partial ? "Partly correct" : "Incorrect",
      message: judged.message,
      hint: side.hint,
      step: side.step,
      near: side.near || "Keep the unknown in the equation. The final number stays hidden until you ask for the worked solution.",
      openHint: true,
      openStep: true,
      openNear: true,
      invalid: true,
    };
  }
  if (attempt.kind === "shown") {
    return {
      tone: "worked",
      title: "Worked solution",
      message: "The worked value is open because you asked for it. Entering it now does not count as an independent solution.",
      worked: workedSentence(side),
      openWorked: true,
    };
  }
  return {
    tone: "incorrect",
    title: "Incorrect",
    message: judged.message || "The check did not accept that entry.",
  };
}

function markSurface() {
  const body = document.body;
  if (!body) return;
  const lab = body.classList.contains("lab") || body.hasAttribute("data-lab") || body.dataset.lesson === "lab";
  body.dataset.surface = lab ? "laboratory" : "editorial";
}

export async function bootLearning() {
  if (typeof document === "undefined") return;
  try {
    markSurface();
    mountSiteChrome(document);
    const main = document.getElementById("main");
    if (main && !main.hasAttribute("tabindex")) main.tabIndex = -1;
    ensureCss();
    const course = courseFromPath(location.pathname);
    if (!course) return;
    const lessonId = document.body?.dataset.lesson || "";
    const kind = readingKind(location.pathname, lessonId, document.body?.className || "");
    const store = browserStorage();
    let bundle = loadBundle(store, COURSES, []);
    const totalsFor = (source) => progressTotals([course], (_courseId, id) => itemStatus(source.learn, source.legacy.courses[course.id], course.id, id));
    let totals = totalsFor(bundle);
    applyReading(document, { course, totals, kind });
    relocateCourseBar(document);
    if (kind === "index") paintIndex(course, bundle);
    refreshProgress(document, totals);
    const repaintHeader = () => bindHeaderContinue(loadBundle(store, COURSES, []));
    repaintHeader();
    window.addEventListener("storage", (event) => {
      if (!event.key || event.key === LEARN_KEY || event.key === STUDIO_KEY || event.key.startsWith("academy-course-")) {
        const fresh = loadBundle(store, COURSES, []);
        if (kind === "index") paintIndex(course, fresh);
        refreshProgress(document, totalsFor(fresh));
        repaintHeader();
      }
    });
    if (kind !== "lesson" || !lessonById(course, lessonId)) return;
    const lesson = lessonById(course, lessonId);
    const now = Date.now();
    bundle.learn = noteVisit(bundle.learn, {
      courseId: course.id,
      lessonId,
      href: lessonHref(course, lesson),
      title: `${course.short}. ${lesson.title}`,
      now,
      day: localDay(now),
    });
    saveLearn(store, bundle.learn);
    totals = totalsFor(bundle);
    refreshProgress(document, totals);
    bindHeaderContinue(bundle);
    const bank = BANKS[course.id] ? await BANKS[course.id]() : { problems: [] };
    const problem = bank.problems.find((item) => item.lessonId === lessonId) || null;
    const key = `${course.id}:${lessonId}`;
    const chromeHost = document.createElement("div");
    const masteryHost = document.createElement("div");
    const reviewHost = document.createElement("div");
    const article = document.querySelector("main article") || document.querySelector("main") || document.body;
    const stand = article.querySelector(".stand");
    const visual = article.querySelector(".visual-studio");
    const anchor = visual || stand || article.querySelector("h1") || article;
    anchor.insertAdjacentElement("afterend", chromeHost);
    const practiceHost = document.createElement("div");
    article.append(masteryHost, reviewHost, practiceHost);
    const practiceFeedback = [];
    let practiceFocus = null;
    const mark = document.getElementById("mark-complete");

    const paint = (feedback) => {
      bundle = loadBundle(store, COURSES, []);
      const destination = bindHeaderContinue(bundle);
      refreshProgress(document, totalsFor(bundle));
      const status = itemStatus(bundle.learn, bundle.legacy.courses[course.id], course.id, lessonId);
      const previous = previousLesson(course, lessonId);
      chromeHost.replaceChildren(renderLessonChrome({
        status,
        objective: objectiveText(),
        previous: previous ? { href: previous.file, title: previous.title } : null,
        continueHref: null,
      }));
      const item = bundle.learn.items[key];
      const done = status === "mastery" || item?.check?.stage === "done";
      const stage = item?.check?.stage === "follow" ? "follow" : "primary";
      const next = course.lessons[course.lessons.findIndex((entry) => entry.id === lessonId) + 1];
      masteryHost.replaceChildren(renderMastery({
        problem,
        side: problem ? sideOf(problem, done ? "follow" : stage) : null,
        tolerance: problem ? toleranceSentence(sideOf(problem, stage)) : "",
        done,
        takeaway: problem ? workedSentence(problem.follow) : "",
        next: next ? { href: next.file, title: `Next: ${next.title}` } : { href: here(courseHref(course)), title: "Back to the course" },
        feedback,
        canReveal: !done && (item?.check?.misses >= 1 || item?.check?.revealed === true) && !feedback?.worked,
        onSubmit: (answer) => submit(answer),
        onReveal: () => reveal(),
      }));
      paintReview(null);
      paintPractice();
      if (feedback) document.getElementById("learn-feedback")?.focus();
    };

    const paintPractice = () => {
      const lastId = course.lessons[course.lessons.length - 1]?.id;
      const show = Boolean(bank.retrieval) && lessonId === lastId;
      if (!show || !bank.retrieval) {
        practiceHost.replaceChildren();
        return;
      }
      const items = bank.retrieval.map((item, index) => ({
        ...item,
        feedback: practiceFeedback[index] || null,
        draft: practiceFeedback[index]?.draft || "",
      }));
      if (bank.transfer) {
        const index = items.length;
        items.push({
          ...bank.transfer,
          title: bank.transfer.title || "Transfer",
          feedback: practiceFeedback[index] || null,
          draft: practiceFeedback[index]?.draft || "",
        });
      }
      practiceHost.replaceChildren(renderPractice({
        id: "learn-practice",
        label: "Retrieval and transfer",
        title: "Retrieval and transfer",
        note: "These problems use new numbers. A pass here is one response in this browser. It is not an oral defence and it does not establish engineering mastery. The written box is kept only until you leave the page. This page does not run Python.",
        items,
        onSubmit: (index, answer, reason) => {
          const source = index < bank.retrieval.length ? bank.retrieval[index] : bank.transfer;
          const judged = judgeSide(source, answer);
          practiceFeedback[index] = {
            tone: judged.verdict === "correct" ? "correct" : "incorrect",
            message: judged.verdict === "correct"
              ? "That matches this item. The lesson mark is unchanged."
              : judged.message,
            draft: reason || "",
          };
          practiceFocus = index;
          paintPractice();
        },
      }));
      if (practiceFocus != null) {
        document.getElementById(`learn-practice-status-${practiceFocus}`)?.focus();
        practiceFocus = null;
      }
    };

    const reveal = () => {
      if (!problem) return;
      const current = loadBundle(store, [course], []);
      const check = current.learn.items[key]?.check || emptyCheck();
      const stage = check.stage === "follow" ? "follow" : "primary";
      const side = sideOf(problem, stage);
      const shown = revealCheck(check);
      saveLearn(store, storeCheck(current.learn, key, shown.check));
      paint(feedbackFor(shown, { message: "" }, side, problem));
    };

    const submit = (answer) => {
      if (!problem) return;
      const current = loadBundle(store, [course], []);
      const check = current.learn.items[key]?.check || emptyCheck();
      const stage = check.stage === "follow" ? "follow" : "primary";
      const side = sideOf(problem, stage);
      const judged = judgeSide(side, answer);
      const attempt = applyAttempt(check, judged.verdict);
      let state = storeCheck(current.learn, key, attempt.check);
      if (attempt.mastery) state = noteMastery(state, key, Date.now());
      saveLearn(store, state);
      paint(feedbackFor(attempt, judged, side, problem));
    };

    const paintReview = (feedback) => {
      const current = loadBundle(store, [course], []);
      const review = current.learn.reviews[key];
      if (!review || !problem) {
        reviewHost.replaceChildren();
        return;
      }
      const queue = review.dueAt <= Date.now() ? (review.status === "retry" ? "retry" : "due") : "scheduled";
      reviewHost.replaceChildren(renderReviews([
        {
          id: key,
          queue,
          course: course.short,
          prompt: queue === "scheduled" ? "A review is scheduled in this browser." : problem.primary.prompt,
          href: lesson.file,
          ask: queue !== "scheduled",
          problem: problem.primary,
          feedback,
        },
      ], (id, answer) => {
        const judged = judgeSide(problem.primary, answer);
        if (judged.verdict === "invalid") {
          paintReview({ tone: "invalid", message: judged.message });
          return;
        }
        const correct = judged.verdict === "correct";
        const fresh = loadBundle(store, [course], []);
        const nextReview = applyReview(fresh.learn.reviews[key], correct, Date.now());
        saveLearn(store, storeReview(fresh.learn, key, nextReview));
        const message = correct
          ? `Correct. ${problem.primary.kind === "numeric" ? workedSentence(problem.primary) : judged.message}`
          : `${judged.verdict === "partial" ? "Partly correct. " : "Incorrect. "}${problem.primary.hint}`;
        paintReview({ tone: correct ? "correct" : judged.verdict === "partial" ? "partial" : "incorrect", message });
      }));
    };

    paint(null);
    mark?.addEventListener("click", () => {
      setTimeout(() => paint(null), 0);
    });
  } catch {
    const note = document.createElement("p");
    note.className = "learn-panel";
    note.textContent = "The learning record did not load. The lesson is still open.";
    document.querySelector("main")?.prepend(note);
  }
}

function paintIndex(course, bundle) {
  let host = document.getElementById("learn-course-panel");
  if (!host) {
    host = document.createElement("div");
    host.id = "learn-course-panel";
    const stand = document.querySelector("main .stand");
    (stand || document.querySelector("main h1") || document.body).insertAdjacentElement("afterend", host);
  }
  const summary = summariseCourse(course, bundle.learn, bundle.legacy.courses[course.id]);
  const local = resolveContinue(COURSES, bundle, { courseId: course.id });
  const first = course.lessons[0];
  const starting = summary.state === "not-started" || !local.lessonId;
  host.replaceChildren(renderCoursePanel({
    sentence: "",
    required: (course.requiredPrerequisites || []).filter((item) => item.course).map((item) => {
      const earlier = courseById(item.course);
      return { href: here(courseHref(earlier)), title: earlier.short };
    }),
    review: (course.recommendedReview || []).filter((item) => item.course).map((item) => {
      const earlier = courseById(item.course);
      return { href: here(courseHref(earlier)), title: earlier.short };
    }),
    recommends: course.recommends.map((id) => {
      const earlier = courseById(id);
      return { href: here(courseHref(earlier)), title: earlier.short };
    }),
    continueHref: starting ? `lessons/${first.file}` : here(local.href),
    continueLabel: starting ? "Start learning" : "Continue",
    continueAria: starting ? `Start ${course.short}. ${first.title}.` : local.ariaLabel,
    localHref: "",
    localLabel: "",
    localAria: "",
    lessons: summary.lessons.map((lesson) => ({
      id: lesson.id,
      title: lesson.title,
      href: `lessons/${lesson.file}`,
      status: lesson.status,
    })),
  }));
}
