/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import {
  LESSONS,
  LOAD_CASES_KN,
  SPRING_F1_N,
  SPRING_F2_N,
  SPRING_K1_N_PER_M,
  SPRING_K2_N_PER_M,
  STEEL_TIE,
  TIE_TABLE_ELONGATION_MM,
  TIE_TABLE_FORCE_KN,
  barReport,
  convertUnit,
  forceForElongationN,
  formatNumber,
  governingAreaM2,
  gradeNumeric,
  linearInterpolate,
  parseNumber,
  springConditionNumber,
  stressesForLoadCases,
  twoSpringChain,
  vectorMagnitude,
  workedTie,
} from "./barbench.js";
import { bootLearning } from "../../../src/learn/course-boot.js";
import { blockMark, checksPassed, missWithoutAnswer } from "../../../src/learn/check-gate.js";
import { mountTeaching } from "./teach.js";

const STORAGE_KEY = "academy-course-02";

function expectedValue(source) {
  const tie = workedTie();
  const cases = stressesForLoadCases(tie.area_m2, LOAD_CASES_KN);
  const chain = twoSpringChain(SPRING_K1_N_PER_M, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N);
  const halfKn = forceForElongationN(0.0005, tie.length_m, tie.area_m2, tie.young_pa) / 1000;
  const governed = governingAreaM2(tie.force_n, tie.length_m, tie.young_pa, 250e6, 0.0005);
  const heavier = barReport({ ...STEEL_TIE, name: "T4", force_kN: 80 });
  const small = barReport({
    name: "T5",
    material: "steel",
    length_m: 1.2,
    width_mm: 10,
    depth_mm: 10,
    force_kN: 12,
    young_GPa: 200,
  });
  const values = {
    stressMPa: tie.stress_mpa,
    elongationMm: tie.elongation_mm,
    areaMm2: tie.area_mm2,
    strain: tie.strain,
    forceN: tie.force_n,
    case30: cases[5],
    forceHalfKn: halfKn,
    u1mm: chain.u1_mm,
    u2mm: chain.u2_mm,
    cond: springConditionNumber(),
    govMm2: governed.area_mm2,
    mag34: vectorMagnitude([3, 4]),
    newton25: convertUnit(25, "kN", "N"),
    interpolated: linearInterpolate([...TIE_TABLE_FORCE_KN], [...TIE_TABLE_ELONGATION_MM], 25),
    meanSteel: (tie.stress_mpa + heavier.stress_mpa + small.stress_mpa) / 3,
    massKg: 7850 * tie.area_m2 * tie.length_m,
  };
  if (Object.hasOwn(values, source)) return values[source];
  return parseNumber(source);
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
    const shown = formatNumber(graded.expected, Number(form.dataset.digits ?? "3"));
    if (graded.ok) {
      setStatus(result, "pass", `That matches. The calculation gives ${shown}.`);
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

function fieldNumber(form, name) {
  return parseNumber(form.querySelector(`[name='${name}']`).value);
}

function wireTools() {
  document.querySelectorAll("form[data-tool]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const result = form.querySelector(".check-result");
      try {
        if (form.dataset.tool === "convert") runConvert(form, result);
        else if (form.dataset.tool === "tie") runTie(form, result);
        else if (form.dataset.tool === "double") runDouble(form, result);
      } catch (error) {
        setStatus(result, "miss", error.message);
      }
    });
  });
}

function runConvert(form, result) {
  const value = fieldNumber(form, "value");
  const from = form.querySelector("[name='from']").value;
  const to = form.querySelector("[name='to']").value;
  const got = convertUnit(value, from, to);
  setStatus(result, "pass", `${formatNumber(value, 4)} ${from} = ${formatNumber(got, 4)} ${to}.`);
}

function runTie(form, result) {
  const report = barReport({
    name: "check",
    material: "steel",
    length_m: fieldNumber(form, "length"),
    width_mm: fieldNumber(form, "width"),
    depth_mm: fieldNumber(form, "depth"),
    force_kN: fieldNumber(form, "force"),
    young_GPa: fieldNumber(form, "young"),
  });
  setStatus(
    result,
    "pass",
    `Area ${formatNumber(report.area_mm2, 1)} mm2. Stress ${formatNumber(report.stress_mpa, 3)} MPa. Elongation ${formatNumber(report.elongation_mm, 4)} mm. This is the JavaScript twin of bar_report. It is not a code check.`,
  );
}

function runDouble(form, result) {
  const selected = form.querySelector("input[type='radio']:checked");
  if (!selected) throw new Error("Choose a prediction before the calculation is shown.");
  const tie = workedTie();
  const doubled = barReport({ ...STEEL_TIE, force_kN: STEEL_TIE.force_kN * 2 });
  const numbers = `At ${formatNumber(doubled.force_kN, 0)} kN the stress is ${formatNumber(doubled.stress_mpa, 2)} MPa, twice ${formatNumber(tie.stress_mpa, 2)} MPa. The elongation is ${formatNumber(doubled.elongation_mm, 3)} mm, twice ${formatNumber(tie.elongation_mm, 3)} mm.`;
  if (selected.value === "doubles") setStatus(result, "pass", `That prediction matches this model. ${numbers}`);
  else setStatus(result, "miss", `Not for this model. ${numbers} Stress and elongation are linear in the force while area, length, and modulus stay fixed.`);
}

function lockNumbers() {
  document.querySelectorAll("[data-lock]").forEach((node) => {
    const shown = formatNumber(expectedValue(node.dataset.lock), Number(node.dataset.digits ?? "3"));
    node.textContent = shown;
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
  mountTeaching();
  void bootLearning();
}

if (typeof document !== "undefined") boot();
