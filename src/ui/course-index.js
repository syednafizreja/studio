/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Course index: the Course 01 opening check. Progress stays in the course header. */

import { COURSE01_SKIP_IDS, course01Items, gradeCourse01 } from "../learn/diagnostic.js";
import {
  addSkip,
  queueMirror,
  readRecord,
  writeRecord,
} from "../learn/record.js";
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
  const lead = doc.createElement("p");
  lead.textContent = "Three checks use the same calculations as the opening lessons. A pass records those lessons as skipped, not mastered. You can skip this.";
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
  const details = doc.createElement("details");
  details.className = "diagnostic";
  const dismiss = doc.createElement("button");
  dismiss.type = "button";
  dismiss.textContent = "Not now";
  const result = doc.createElement("p");
  result.setAttribute("role", "status");
  dismiss.addEventListener("click", () => details.remove());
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
  const summary = doc.createElement("summary");
  summary.textContent = "Already know the opening?";
  details.append(summary, lead, form);
  const main = doc.getElementById("main");
  const panel = doc.getElementById("learn-course-panel");
  const stand = doc.querySelector("main .stand");
  if (panel) panel.insertAdjacentElement("afterend", details);
  else if (stand) stand.insertAdjacentElement("afterend", details);
  else if (main) main.append(details);
}

function boot(doc = document) {
  const store = storage();
  if (store) mountDiagnostic(doc, store);
}

if (typeof document !== "undefined") boot();
