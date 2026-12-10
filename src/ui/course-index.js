/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Course index: the recommended path, a progress ring, and the Course 01 diagnostic. */

import { itemStatus, loadBundle } from "../learn/engine.js";
import { courseById } from "../learn/map.js";
import { COURSE01_SKIP_IDS, course01Items, gradeCourse01 } from "../learn/diagnostic.js";
import { RECOMMENDED_PATH } from "../learn/path.js";
import {
  addSkip,
  masteryFromSkip,
  queueMirror,
  readRecord,
  writeRecord,
} from "../learn/record.js";
import { pathList, progressRing } from "./widgets.js";

function storage() {
  try {
    return window.localStorage;
  } catch {
    return null;
  }
}

function courseIdFromPath() {
  const match = location.pathname.match(/courses\/(\d{2})-/);
  return match ? match[1] : "";
}

function mountDiagnostic(doc, store) {
  if (courseIdFromPath() !== "01") return;
  if (readRecord(store).skips.includes(COURSE01_SKIP_IDS[0])) return;
  const host = doc.createElement("section");
  host.className = "diagnostic";
  host.setAttribute("aria-labelledby", "diagnostic-title");
  const title = doc.createElement("h2");
  title.id = "diagnostic-title";
  title.textContent = "Already know the opening?";
  const lead = doc.createElement("p");
  lead.textContent = "Three checks use the Course 01 helpers. A pass records those lessons as skipped, not mastered. You can skip this.";
  const form = doc.createElement("form");
  const items = course01Items();
  for (const item of items) {
    const field = doc.createElement("fieldset");
    const legend = doc.createElement("legend");
    legend.textContent = item.prompt;
    field.append(legend);
    for (const option of item.options) {
      const label = doc.createElement("label");
      const input = doc.createElement("input");
      input.type = "radio";
      input.name = item.id;
      input.value = option.id;
      label.append(input, doc.createTextNode(option.label));
      field.append(label);
    }
    form.append(field);
  }
  const submit = doc.createElement("button");
  submit.type = "submit";
  submit.textContent = "Check";
  const dismiss = doc.createElement("button");
  dismiss.type = "button";
  dismiss.textContent = "Not now";
  const result = doc.createElement("p");
  result.setAttribute("role", "status");
  dismiss.addEventListener("click", () => host.remove());
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const answers = {};
    for (const item of items) {
      const chosen = form.querySelector(`input[name="${item.id}"]:checked`);
      answers[item.id] = chosen ? chosen.value : "";
    }
    const graded = gradeCourse01(answers);
    if (graded.every((item) => item.ok)) {
      writeRecord(store, addSkip(readRecord(store), COURSE01_SKIP_IDS));
      queueMirror(store);
      result.textContent = "Skipped the opening lessons in this record. They are not marked mastered.";
    } else {
      const missed = graded.filter((item) => !item.ok).map((item) => item.id).join(", ");
      result.textContent = `Not skipped. Still open: ${missed}. Residual stays on the page that owns the helper.`;
    }
  });
  form.append(submit, dismiss, result);
  host.append(title, lead, form);
  const main = doc.getElementById("main");
  if (main) main.prepend(host);
}

function boot(doc = document) {
  const store = storage();
  const root = new URL("../../", import.meta.url);
  const main = doc.getElementById("main");
  if (main && !doc.getElementById("start-here")) {
    const host = doc.createElement("div");
    host.id = "start-here";
    host.append(pathList(RECOMMENDED_PATH, root));
    main.prepend(host);
  }
  if (main && store) {
    const id = courseIdFromPath();
    const course = id ? courseById(id) : null;
    const bundle = loadBundle(store, course ? [course] : [], []);
    const summaryHost = doc.createElement("div");
    summaryHost.className = "course-progress";
    const marked = course
      ? course.lessons.filter((lesson) => {
        const status = itemStatus(bundle.learn, bundle.legacy.courses[course.id], course.id, lesson.id);
        return status === "completed" || status === "mastery";
      }).length
      : 0;
    const record = readRecord(store);
    const skipped = COURSE01_SKIP_IDS.filter((key) => record.skips.includes(key)).length;
    summaryHost.append(progressRing({
      done: course ? Math.min(course.lessons.length, marked) : 0,
      total: course ? course.lessons.length : 0,
      label: "Lessons with a stored mark in this browser",
    }));
    if (id === "01" && skipped) {
      const note = doc.createElement("p");
      note.textContent = `${skipped} opening lessons skipped. Skipped is not mastered. A skip is not a certificate.`;
      summaryHost.append(note);
    }
    if (masteryFromSkip()) summaryHost.dataset.mastery = "skip";
    main.prepend(summaryHost);
  }
  if (store) mountDiagnostic(doc, store);
}

if (typeof document !== "undefined") boot();
