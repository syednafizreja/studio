/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import {
  LESSONS,
  classroomChain,
  formatNumber,
  parseNumber,
  reactionAtFixedLeft,
  residual,
  norm2,
  snapshot,
} from "./linalg.js";
import { bootLearning } from "../../../src/learn/course-boot.js";
import { mountBenchBeam } from "../../../src/mechanics/bench-panel.js";
import { blockMark, checksPassed, missWithoutAnswer } from "../../../src/learn/check-gate.js";

const STORAGE_KEY = "academy-course-04";

function expectedValue(source) {
  const values = snapshot();
  if (Object.hasOwn(values, source)) return values[source];
  throw new Error("This check has no calculation behind it.");
}

function loadRecord() {
  try {
    const raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    return {
      visited: Array.isArray(raw.visited) ? raw.visited.filter((id) => typeof id === "string") : [],
      complete: Array.isArray(raw.complete) ? raw.complete.filter((id) => typeof id === "string") : [],
    };
  } catch {
    return { visited: [], complete: [] };
  }
}

function saveRecord(record) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(record));
}

function lessonId() {
  return document.body.dataset.lesson || "";
}

function setStatus(node, state, text) {
  if (!node) return;
  node.dataset.state = state;
  node.textContent = text;
}

function rememberVisit(record) {
  const id = lessonId();
  if (!LESSONS.some((lesson) => lesson[0] === id)) return record;
  if (!record.visited.includes(id)) {
    record.visited.push(id);
    saveRecord(record);
  }
  return record;
}

function markPath(record) {
  const current = lessonId();
  document.querySelectorAll(".path a[data-id]").forEach((link) => {
    if (link.dataset.id === current) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
    if (record.complete.includes(link.dataset.id)) link.dataset.state = "done";
    else delete link.dataset.state;
  });
}

function writeProgress(record) {
  const node = document.querySelector("#progress");
  if (!node) return;
  const done = LESSONS.filter((lesson) => record.complete.includes(lesson[0])).length;
  const id = document.body?.dataset?.lesson || "";
  const onLesson = LESSONS.some((lesson) => (lesson.id || lesson[0]) === id);
  if (onLesson) {
    const marked = record.complete.includes(id);
    node.textContent = `Lesson ${id} of ${LESSONS.length}. ${marked ? "Marked." : "Not marked."}`;
    return;
  }
  node.textContent = `${done} of ${LESSONS.length} lessons marked in this browser.`;
}

function gradeForm(form, result) {
  const field = form.querySelector("[name='answer']");
  let expected;
  try {
    expected = expectedValue(form.dataset.source);
  } catch (error) {
    setStatus(result, "miss", error.message);
    return;
  }
  const tolerance = Number(form.dataset.tol ?? "0");
  try {
    const got = parseNumber(field.value);
    const diff = Math.abs(got - expected);
    const shown = formatNumber(expected, Number(form.dataset.digits ?? "4"));
    if (diff <= tolerance) setStatus(result, "pass", `That matches the calculation. It gives ${shown}.`);
    else setStatus(result, "miss", missWithoutAnswer(form));
  } catch (error) {
    setStatus(result, "miss", error.message);
  }
}

function gradeChoice(form, result) {
  const selected = form.querySelector("input[type='radio']:checked");
  if (!selected) {
    setStatus(result, "miss", "Choose one answer before the check.");
    return;
  }
  const why = selected.dataset.why || "";
  if (selected.value === form.dataset.correct) setStatus(result, "pass", why);
  else setStatus(result, "miss", why);
}

function gradeExplain(form, result) {
  const field = form.querySelector("textarea");
  const minimum = Number(form.dataset.min ?? "80");
  const model = form.querySelector(".model");
  const written = field.value.trim().length;
  if (written < minimum) {
    setStatus(result, "miss", `Write the reason in your own words first. ${minimum} characters is the gate. You have ${written}.`);
    return;
  }
  if (model) model.hidden = false;
  setStatus(result, "pass", "There is no automatic mark for prose. Compare your reasoning with the model answer.");
}

function wireChecks() {
  document.querySelectorAll("form[data-check]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const result = form.querySelector(".check-result");
      if (form.dataset.check === "numeric") gradeForm(form, result);
      else if (form.dataset.check === "choice") gradeChoice(form, result);
      else if (form.dataset.check === "explain") gradeExplain(form, result);
    });
  });
}

function fieldNumber(form, name) {
  return parseNumber(form.querySelector(`[name='${name}']`).value);
}

function runChain(form, result) {
  const members = Math.round(fieldNumber(form, "members"));
  if (members < 1 || members > 6) throw new Error("Use 1 to 6 springs on this page.");
  const chain = classroomChain(members);
  const shown = chain.displacements.map((value) => formatNumber(value, 4)).join(", ");
  const missing = norm2(residual(chain.reduced, chain.displacements.slice(1), chain.reducedLoad));
  const support = reactionAtFixedLeft(chain.full, chain.displacements);
  setStatus(
    result,
    "pass",
    `Displacements in metres, including the fixed node: ${shown}. Residual norm ${formatNumber(missing, 6)} N. Support reaction ${formatNumber(support, 4)} N. The page used the JavaScript twin. It did not run Python.`,
  );
}

function wireTools() {
  document.querySelectorAll("form[data-tool]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const result = form.querySelector(".check-result");
      try {
        if (form.dataset.tool === "chain") runChain(form, result);
      } catch (error) {
        setStatus(result, "miss", error.message);
      }
    });
  });
}

function wireComplete(record) {
  const button = document.querySelector("#mark-complete");
  if (!button) return;
  const id = lessonId();
  const paint = () => {
    button.textContent = record.complete.includes(id) ? "Marked in this browser" : "Mark this lesson in this browser";
  };
  paint();
  button.addEventListener("click", () => {
    if (!checksPassed()) {
      blockMark(document.getElementById("progress") || document.querySelector("#progress"));
      return;
    }
    if (!record.complete.includes(id)) record.complete.push(id);
    saveRecord(record);
    markPath(record);
    writeProgress(record);
    paint();
  });
}

export function boot() {
  const record = rememberVisit(loadRecord());
  markPath(record);
  writeProgress(record);
  wireChecks();
  wireTools();
  wireComplete(record);
  mountBenchBeam(document);
  void bootLearning();
}

if (typeof document !== "undefined") boot();
