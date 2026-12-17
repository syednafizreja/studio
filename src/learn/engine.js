/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Learning record. Reads the existing course and Studio keys.
   Writes only academy-learn-v1. */

export const LEARN_KEY = "academy-learn-v1";

export const LEGACY_COURSE_KEYS = Object.freeze({
  "01": "academy-course-01",
  "02": "academy-course-02",
  "03": "academy-course-03",
  "04": "academy-course-04",
  "05": "academy-course-05",
  "06": "academy-course-06",
  "07": "academy-course-07",
  "08": "academy-course-08",
  "09": "academy-course-09",
  "10": "academy-course-10",
  "11": "academy-course-11",
  "12": "academy-course-12",
  "13": "academy-course-13",
  "14": "academy-course-14",
  "15": "academy-course-15",
  "16": "academy-course-16",
});

export const STUDIO_KEY = "studio-arrows-cleared";

export const REVIEW_INTERVALS_MS = Object.freeze([
  86_400_000,
  3 * 86_400_000,
  7 * 86_400_000,
  14 * 86_400_000,
]);

export const REVIEW_RETRY_MS = 12 * 3_600_000;

const LEARNER = new Set(["not-started", "in-progress", "completed", "mastery"]);

export function emptyState() {
  return { version: 1, items: {}, reviews: {}, recent: [], days: [], last: null };
}

export function emptyCheck() {
  return { stage: "primary", misses: 0, revealed: false };
}

export function localDay(now = Date.now()) {
  const date = new Date(now);
  const month = String(date.getMonth() + 1).padStart(2, "0");
  const day = String(date.getDate()).padStart(2, "0");
  return `${date.getFullYear()}-${month}-${day}`;
}

export function daysInWindow(days, today, span = 7) {
  const end = Date.parse(`${today}T00:00:00Z`);
  if (!Number.isFinite(end)) return 0;
  const start = end - (span - 1) * 86_400_000;
  const seen = new Set();
  for (const day of days || []) {
    const time = Date.parse(`${day}T00:00:00Z`);
    if (Number.isFinite(time) && time >= start && time <= end) seen.add(day);
  }
  return seen.size;
}

function keepIds(list, known) {
  if (!Array.isArray(list)) return [];
  return list.filter((id) => typeof id === "string" && (!known || known.has(id)));
}

export function readCourseRecord(raw, knownIds) {
  const known = knownIds ? new Set(knownIds) : null;
  if (!raw || typeof raw !== "object" || Array.isArray(raw)) return { visited: [], complete: [] };
  return {
    visited: keepIds(raw.visited, known),
    complete: keepIds(raw.complete, known),
  };
}

export function readStudioIds(raw, knownIds) {
  return keepIds(raw, knownIds ? new Set(knownIds) : null);
}

function readJson(storage, key, flag) {
  try {
    const text = storage.getItem(key);
    if (text == null || text === "") return null;
    return JSON.parse(text);
  } catch (error) {
    if (error instanceof SyntaxError) return null;
    flag.unavailable = true;
    return null;
  }
}

function normaliseCheck(raw) {
  if (!raw || typeof raw !== "object") return emptyCheck();
  const stage = raw.stage === "follow" || raw.stage === "done" ? raw.stage : "primary";
  const misses = Number.isInteger(raw.misses) && raw.misses >= 0 && raw.misses <= 3 ? raw.misses : 0;
  return { stage, misses, revealed: raw.revealed === true };
}

function normaliseReview(raw) {
  if (!raw || typeof raw !== "object" || !Number.isFinite(raw.dueAt)) return null;
  const max = REVIEW_INTERVALS_MS.length - 1;
  const intervalIndex = Number.isInteger(raw.intervalIndex)
    ? Math.min(max, Math.max(0, raw.intervalIndex))
    : 0;
  return {
    dueAt: raw.dueAt,
    intervalIndex,
    status: raw.status === "retry" ? "retry" : "scheduled",
  };
}

export function normaliseState(raw) {
  const state = emptyState();
  if (!raw || typeof raw !== "object" || Array.isArray(raw)) return state;
  if (raw.items && typeof raw.items === "object" && !Array.isArray(raw.items)) {
    for (const [key, item] of Object.entries(raw.items)) {
      if (!item || typeof item !== "object") continue;
      state.items[key] = {
        status: LEARNER.has(item.status) ? item.status : "not-started",
        check: normaliseCheck(item.check),
        masteryAt: Number.isFinite(item.masteryAt) ? item.masteryAt : null,
      };
    }
  }
  if (raw.reviews && typeof raw.reviews === "object" && !Array.isArray(raw.reviews)) {
    for (const [key, review] of Object.entries(raw.reviews)) {
      const clean = normaliseReview(review);
      if (clean) state.reviews[key] = clean;
    }
  }
  if (Array.isArray(raw.recent)) {
    state.recent = raw.recent
      .filter((entry) => entry && typeof entry.id === "string" && typeof entry.href === "string")
      .slice(0, 8)
      .map((entry) => ({
        id: entry.id,
        href: entry.href,
        title: typeof entry.title === "string" ? entry.title : entry.id,
        at: Number.isFinite(entry.at) ? entry.at : 0,
      }));
  }
  if (Array.isArray(raw.days)) {
    state.days = raw.days.filter((day) => typeof day === "string" && /^\d{4}-\d{2}-\d{2}$/.test(day)).slice(-30);
  }
  if (raw.last && typeof raw.last.href === "string" && typeof raw.last.id === "string") {
    state.last = {
      id: raw.last.id,
      href: raw.last.href,
      title: typeof raw.last.title === "string" ? raw.last.title : raw.last.id,
      at: Number.isFinite(raw.last.at) ? raw.last.at : 0,
    };
  }
  return state;
}

export function loadBundle(storage, courses, roomIds) {
  const flag = { unavailable: false };
  const learn = normaliseState(readJson(storage, LEARN_KEY, flag));
  const legacy = { courses: {}, studio: [] };
  for (const course of courses) {
    const key = LEGACY_COURSE_KEYS[course.id];
    const known = course.lessons.map((lesson) => lesson.id);
    legacy.courses[course.id] = readCourseRecord(key ? readJson(storage, key, flag) : null, known);
  }
  legacy.studio = readStudioIds(readJson(storage, STUDIO_KEY, flag), roomIds);
  return { learn, legacy, unavailable: flag.unavailable };
}

export function saveLearn(storage, state) {
  try {
    storage.setItem(LEARN_KEY, JSON.stringify(state));
    return true;
  } catch {
    return false;
  }
}

export function legacyLesson(record, lessonId) {
  if (!record) return "none";
  if (record.complete.includes(lessonId)) return "completed";
  if (record.visited.includes(lessonId)) return "visited";
  return "none";
}

export function displayStatus(storedStatus, legacy) {
  if (storedStatus === "mastery") return "mastery";
  if (storedStatus === "completed" || legacy === "completed") return "completed";
  if (storedStatus === "in-progress" || legacy === "visited") return "in-progress";
  return "not-started";
}

export function itemStatus(state, legacyRecord, courseId, lessonId) {
  const stored = state.items[`${courseId}:${lessonId}`]?.status;
  return displayStatus(stored, legacyLesson(legacyRecord, lessonId));
}

export function noteVisit(state, { courseId, lessonId, href, title, now, day }) {
  const key = `${courseId}:${lessonId}`;
  const previous = state.items[key] || { status: "not-started", check: emptyCheck(), masteryAt: null };
  const status = previous.status === "not-started" ? "in-progress" : previous.status;
  const items = { ...state.items, [key]: { ...previous, status } };
  const entry = { id: key, href, title, at: now };
  const recent = [entry, ...state.recent.filter((item) => item.id !== key)].slice(0, 8);
  const days = state.days.includes(day) ? state.days : [...state.days, day].slice(-30);
  return { ...state, items, recent, days, last: entry };
}

export function noteMastery(state, key, now) {
  const previous = state.items[key] || { status: "not-started", check: emptyCheck(), masteryAt: null };
  const items = {
    ...state.items,
    [key]: { ...previous, status: "mastery", masteryAt: previous.masteryAt || now },
  };
  return { ...state, items, reviews: scheduleOnMastery(state.reviews, key, now) };
}

export function storeCheck(state, key, check) {
  const previous = state.items[key] || { status: "in-progress", check: emptyCheck(), masteryAt: null };
  const status = previous.status === "not-started" ? "in-progress" : previous.status;
  return { ...state, items: { ...state.items, [key]: { ...previous, status, check } } };
}

export function applyAttempt(check, verdict) {
  const next = {
    stage: check?.stage === "follow" || check?.stage === "done" ? check.stage : "primary",
    misses: Number.isInteger(check?.misses) ? check.misses : 0,
    revealed: check?.revealed === true,
  };
  if (next.stage === "done") return { check: next, kind: "mastery", mastery: false };
  if (verdict === "invalid") return { check: next, kind: "invalid", mastery: false };
  if (verdict === "correct") {
    if (next.revealed) {
      const workedFor = next.stage;
      next.stage = workedFor === "primary" ? "follow" : "primary";
      next.misses = 0;
      next.revealed = false;
      return { check: next, kind: "revealed-advance", mastery: false, workedFor };
    }
    if (next.stage === "primary") {
      next.stage = "follow";
      next.misses = 0;
      next.revealed = false;
      return { check: next, kind: "correct-advance", mastery: false };
    }
    next.stage = "done";
    next.misses = 0;
    return { check: next, kind: "mastery", mastery: true };
  }
  next.misses += 1;
  const partial = verdict === "partial";
  if (next.misses === 1) return { check: next, kind: partial ? "partial-hint" : "hint", mastery: false };
  if (next.misses === 2) return { check: next, kind: partial ? "partial-step" : "step", mastery: false };
  next.misses = 3;
  return { check: next, kind: partial ? "partial-near" : "near", mastery: false };
}

export function revealCheck(check) {
  const next = {
    stage: check?.stage === "follow" || check?.stage === "done" ? check.stage : "primary",
    misses: Number.isInteger(check?.misses) ? Math.min(check.misses, 3) : 0,
    revealed: true,
  };
  if (next.stage === "done") return { check: next, kind: "mastery", mastery: false };
  return { check: next, kind: "shown", mastery: false };
}

export function scheduleOnMastery(reviews, key, now) {
  if (reviews[key]) return reviews;
  return {
    ...reviews,
    [key]: { dueAt: now + REVIEW_INTERVALS_MS[0], intervalIndex: 0, status: "scheduled" },
  };
}

export function applyReview(review, correct, now) {
  if (correct) {
    const intervalIndex = Math.min(review.intervalIndex + 1, REVIEW_INTERVALS_MS.length - 1);
    return { dueAt: now + REVIEW_INTERVALS_MS[intervalIndex], intervalIndex, status: "scheduled" };
  }
  const shorter = review.intervalIndex === 0 ? REVIEW_RETRY_MS : REVIEW_INTERVALS_MS[review.intervalIndex - 1];
  return {
    dueAt: now + shorter,
    intervalIndex: Math.max(0, review.intervalIndex - 1),
    status: "retry",
  };
}

export function storeReview(state, key, review) {
  return { ...state, reviews: { ...state.reviews, [key]: review } };
}

export function reviewQueue(reviews, now) {
  return Object.entries(reviews)
    .map(([id, review]) => ({
      id,
      ...review,
      queue: review.dueAt <= now ? (review.status === "retry" ? "retry" : "due") : "scheduled",
    }))
    .sort((a, b) => a.dueAt - b.dueAt);
}

export function studioRoomOpen(roomIds, cleared, roomId) {
  const index = roomIds.indexOf(roomId);
  if (index < 0) return false;
  if (index === 0) return true;
  return cleared.includes(roomIds[index - 1]);
}

export function nextStudioRoom(roomIds, cleared, currentId) {
  const index = roomIds.indexOf(currentId);
  if (index < 0 || index >= roomIds.length - 1) return null;
  const id = roomIds[index + 1];
  return { id, open: studioRoomOpen(roomIds, cleared, id) };
}

export function studioFrontier(roomIds, cleared) {
  for (const id of roomIds) {
    if (!cleared.includes(id)) return id;
  }
  return roomIds[roomIds.length - 1] || null;
}

export function progressTotals(courses, statusOf) {
  const totals = { lessonTotal: 0, marked: 0, mastery: 0, inProgress: 0 };
  for (const course of courses) {
    if (course.publication === "planned") continue;
    if (course.publication !== "available" && course.publication !== "partial") continue;
    for (const lesson of course.lessons) {
      if (lesson.publication === "planned") continue;
      totals.lessonTotal += 1;
      const status = statusOf(course.id, lesson.id);
      if (status === "mastery") totals.mastery += 1;
      else if (status === "completed") totals.marked += 1;
      else if (status === "in-progress") totals.inProgress += 1;
    }
  }
  return totals;
}

export function hasAnyProgress(bundle, listedCourseIds) {
  if (bundle.legacy.studio.length > 0) return true;
  if (bundle.learn.recent.length > 0 || bundle.learn.last) return true;
  if (Object.keys(bundle.learn.reviews).length > 0) return true;
  return listedCourseIds.some((id) => {
    const record = bundle.legacy.courses[id];
    return record && (record.visited.length > 0 || record.complete.length > 0);
  });
}

export function destinationHref(item) {
  if (!item) return null;
  if (item.publication !== "available" && item.publication !== "partial") return null;
  return item.href || null;
}
