/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import {
  LESSONS,
  X0_M,
  centralDifference,
  formatNumber,
  forwardDifference,
  freeResponse,
  motion,
  motionVelocity,
  parseNumber,
  riemann,
  snapshot,
  springWork,
} from "./maths.js";
import { bootLearning } from "../../../src/learn/course-boot.js";
import { mountBenchBeam } from "../../../src/mechanics/bench-panel.js";
import { blockMark, checksPassed, missWithoutAnswer } from "../../../src/learn/check-gate.js";

const STORAGE_KEY = "academy-course-03";

function expectedValue(source) {
  const values = snapshot();
  const extra = {
    tipMm: values.tip_m * 1000,
    third: 1 / 3,
    removable: 2,
    sqrt2: Math.SQRT2,
    period: Math.PI / 5,
    staticMm: 10,
  };
  if (Object.hasOwn(extra, source)) return extra[source];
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

function wireTools() {
  document.querySelectorAll("form[data-tool]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const result = form.querySelector(".check-result");
      try {
        if (form.dataset.tool === "quotient") runQuotient(form, result);
        else if (form.dataset.tool === "response") runResponse(form, result);
        else if (form.dataset.tool === "work") runWork(form, result);
      } catch (error) {
        setStatus(result, "miss", error.message);
      }
    });
  });
}

function runQuotient(form, result) {
  const t = fieldNumber(form, "t");
  const h = fieldNumber(form, "h");
  const average = forwardDifference(motion, t, h);
  const exact = motionVelocity(t);
  const central = centralDifference(motion, t, h);
  setStatus(
    result,
    "pass",
    `Forward quotient ${formatNumber(average, 6)} m/s. Central quotient ${formatNumber(central, 6)} m/s. Exact derivative ${formatNumber(exact, 6)} m/s. The page used the JavaScript twin. It did not run Python.`,
  );
}

function runResponse(form, result) {
  const t = fieldNumber(form, "t");
  if (t < 0) throw new Error("Time starts at 0 for this initial-value problem.");
  const state = freeResponse(t);
  setStatus(
    result,
    "pass",
    `Analytical free response at t = ${formatNumber(t, 3)} s: x = ${formatNumber(state.x, 6)} m, v = ${formatNumber(state.v, 6)} m/s, a = ${formatNumber(state.a, 6)} m/s2. This is the closed form, not a time step.`,
  );
}

function runWork(form, result) {
  const n = Math.round(fieldNumber(form, "n"));
  const sum = riemann((x) => 200 * x, 0, X0_M, n, "mid");
  const exact = springWork(X0_M);
  setStatus(
    result,
    "pass",
    `Midpoint sum with ${n} panels: ${formatNumber(sum, 6)} J. Exact integral: ${formatNumber(exact, 6)} J. Difference ${formatNumber(Math.abs(sum - exact), 6)} J.`,
  );
}

function lockNumbers() {
  const values = snapshot();
  document.querySelectorAll("[data-lock]").forEach((node) => {
    node.textContent = formatNumber(expectedValue(node.dataset.lock), Number(node.dataset.digits ?? "4"));
  });
  document.querySelectorAll("[data-lock-raw]").forEach((node) => {
    node.textContent = String(values[node.dataset.lockRaw]);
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
  lockNumbers();
  wireComplete(record);
  mountBenchBeam(document);
  void bootLearning();
}

if (typeof document !== "undefined") boot();
