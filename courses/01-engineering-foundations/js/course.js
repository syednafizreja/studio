/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import {
  LESSONS,
  components2d,
  convertUnit,
  formatForce,
  gradeNumeric,
  magnitude,
  miniProject,
  parseForce,
  twoCableJoint,
  vec,
  weightN,
  workedJoint,
} from "./foundations.js";
import { bootLearning } from "../../../src/learn/course-boot.js";
import { blockMark, checksPassed, missWithoutAnswer } from "../../../src/learn/check-gate.js";
import { mountTeaching } from "./teach.js";

const STORAGE_KEY = "academy-course-01";

function expectedValue(source) {
  const worked = workedJoint();
  const mini = miniProject();
  const symmetric = twoCableJoint({ loadKN: 5, thetaADeg: 135, thetaBDeg: 45 });
  const doubled = twoCableJoint({ loadKN: 20, thetaADeg: 150, thetaBDeg: 45 });
  const values = {
    workedA: worked.tensionA,
    workedB: worked.tensionB,
    symmetric: symmetric.tensionA,
    fx30: components2d(10, 30).x,
    fy30: components2d(10, 30).y,
    fx150: components2d(10, 150).x,
    mag68: magnitude(vec(6, 8, 0)),
    mag122: magnitude(vec(1, 2, 2)),
    weight50: weightN(50),
    mm2400: convertUnit(2400, "mm", "m"),
    kn10: convertUnit(10, "kN", "N"),
    kn12: convertUnit(12.5, "kN", "N"),
    doubleA: doubled.tensionA,
    miniA: mini.tensionA,
    miniB: mini.tensionB,
    order: 14,
  };
  if (Object.hasOwn(values, source)) return values[source];
  return parseForce(source);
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
  if (!LESSONS.some((lesson) => (lesson.id || lesson[0]) === id)) return record;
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
  const done = LESSONS.filter((lesson) => record.complete.includes(lesson.id || lesson[0])).length;
  const id = document.body?.dataset?.lesson || "";
  const onLesson = LESSONS.some((lesson) => (lesson.id || lesson[0]) === id);
  if (onLesson) {
    const marked = record.complete.includes(id);
    node.textContent = `Lesson ${id} of ${LESSONS.length}. ${marked ? "Marked." : "Not marked."}`;
    return;
  }
  node.textContent = `${done} of ${LESSONS.length} lessons marked in this browser.`;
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
    const graded = gradeNumeric(field.value, expected, tolerance);
    const shown = formatForce(graded.expected, Number(form.dataset.digits ?? "3"));
    if (graded.ok) {
      setStatus(result, "pass", `That matches. The calculation gives ${shown}.`);
      if (form.dataset.source === "workedB") revealWorkedSolution();
    } else {
      setStatus(result, "miss", missWithoutAnswer(form));
    }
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
  if (selected.value === form.dataset.correct) {
    setStatus(result, "pass", why);
  } else {
    setStatus(result, "miss", why);
  }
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

function wireTools() {
  document.querySelectorAll("form[data-tool]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const result = form.querySelector(".check-result");
      try {
        if (form.dataset.tool === "convert") runConvert(form, result);
        else if (form.dataset.tool === "resolve") runResolve(form, result);
        else if (form.dataset.tool === "magnitude") runMagnitude(form, result);
        else if (form.dataset.tool === "predict") runPredict(form, result);
      } catch (error) {
        setStatus(result, "miss", error.message);
      }
    });
  });
}

function fieldNumber(form, name) {
  const field = form.querySelector(`[name='${name}']`);
  return parseForce(field.value);
}

function runConvert(form, result) {
  const value = fieldNumber(form, "value");
  const from = form.querySelector("[name='from']").value;
  const to = form.querySelector("[name='to']").value;
  const got = convertUnit(value, from, to);
  setStatus(result, "pass", `${formatForce(value, 4)} ${from} = ${formatForce(got, 4)} ${to}.`);
}

function runResolve(form, result) {
  const force = fieldNumber(form, "force");
  const angle = fieldNumber(form, "angle");
  const parts = components2d(force, angle);
  setStatus(
    result,
    "pass",
    `Fx = ${formatForce(parts.x)} kN. Fy = ${formatForce(parts.y)} kN. The magnitude returned from the components is ${formatForce(magnitude(parts))} kN.`,
  );
}

function runMagnitude(form, result) {
  const value = vec(fieldNumber(form, "x"), fieldNumber(form, "y"), fieldNumber(form, "z"));
  setStatus(result, "pass", `Magnitude ${formatForce(magnitude(value))} kN.`);
}

function runPredict(form, result) {
  const selected = form.querySelector("input[type='radio']:checked");
  if (!selected) throw new Error("Choose a prediction before the calculation is shown.");
  if (form.dataset.kind === "angle") {
    const next = twoCableJoint({ loadKN: 10, thetaADeg: 150, thetaBDeg: 60 });
    const base = workedJoint();
    const movement = next.tensionA < base.tensionA && next.tensionB < base.tensionB ? "both-down" : "other";
    const numbers = `Cable A is ${formatForce(next.tensionA)} kN and cable B is ${formatForce(next.tensionB)} kN. Both are smaller than ${formatForce(base.tensionA)} kN and ${formatForce(base.tensionB)} kN. Residual ${formatForce(next.residual.x)} kN and ${formatForce(next.residual.y)} kN.`;
    if (selected.value === movement) {
      setStatus(result, "pass", `That prediction matches the solve. ${numbers}`);
    } else {
      setStatus(result, "miss", `The solve does not match that prediction. ${numbers} A steeper cable changes both equations, so both tensions have to be found again.`);
    }
    return;
  }
  const doubled = twoCableJoint({ loadKN: 20, thetaADeg: 150, thetaBDeg: 45 });
  const base = workedJoint();
  const numbers = `At 20 kN the tensions are ${formatForce(doubled.tensionA)} kN and ${formatForce(doubled.tensionB)} kN, twice ${formatForce(base.tensionA)} kN and ${formatForce(base.tensionB)} kN.`;
  if (selected.value === "doubles") setStatus(result, "pass", `That prediction matches. ${numbers}`);
  else setStatus(result, "miss", `Not for this model. ${numbers} The equations are linear in the load.`);
}

export function revealWorkedSolution() {
  const block = document.getElementById("worked-solution");
  if (block) block.hidden = false;
}

export function resetWorkedSolution() {
  const block = document.getElementById("worked-solution");
  if (block) block.hidden = true;
  document.querySelectorAll("form[data-check]").forEach((form) => {
    const result = form.querySelector(".check-result");
    if (result) {
      result.textContent = "";
      delete result.dataset.state;
    }
    form.querySelectorAll("input").forEach((input) => {
      if (input.type === "radio" || input.type === "checkbox") input.checked = false;
      else input.value = "";
    });
  });
}

function wireSolutionReveal() {
  document.getElementById("reveal-solution")?.addEventListener("click", revealWorkedSolution);
  document.getElementById("reset-solution")?.addEventListener("click", resetWorkedSolution);
}

function lockNumbers() {
  document.querySelectorAll("[data-lock]").forEach((node) => {
    const shown = formatForce(expectedValue(node.dataset.lock), Number(node.dataset.digits ?? "3"));
    if (node.textContent.trim() !== shown) node.textContent = shown;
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
  wireSolutionReveal();
  lockNumbers();
  wireComplete(record);
  mountTeaching();
  void bootLearning();
}

if (typeof document !== "undefined") boot();
