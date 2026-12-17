/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 02. These functions are JavaScript.
   They do not run Python. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";
import { mountTeaching } from "./teach.js";

import {
  LOAD_CASES_KN,
  SPRING_F1_N,
  SPRING_F2_N,
  SPRING_K1_N_PER_M,
  SPRING_K2_N_PER_M,
  STEEL_TIE,
  barReport,
  elongationM,
  formatNumber,
  parseNumber,
  stressesForLoadCases,
  twoSpringChain,
  workedTie,
} from "./barbench.js";

const ink = "#ecebe8";
const muted = "#9aa3ab";
const accent = "#22d3ee";
const sand = "#c6b59a";
const line = "#222225";

function node(id) {
  return document.getElementById(id);
}

function say(id, message) {
  const target = node(id);
  if (target) target.textContent = message;
}

function tieAtWidth(widthMm) {
  return barReport({ ...STEEL_TIE, width_mm: widthMm });
}

function readWidth() {
  return Math.min(80, Math.max(10, Number(node("width")?.value ?? 20)));
}

function bootLoops() {
  let step = 0;
  const paint = () => {
    const tie = tieAtWidth(readWidth());
    const stresses = stressesForLoadCases(tie.area_m2, LOAD_CASES_KN);
    if (step === 0) {
      say("readout", `The loop has not started. count = 0. T1 is ${formatNumber(readWidth(), 0)} mm wide. At 20 mm and 25 kN the stress is 31.25 MPa.`);
      return;
    }
    const last = step - 1;
    const lines = LOAD_CASES_KN.slice(0, step).map((force, index) => {
      return `force_kN = ${formatNumber(force, 0)}    stress_MPa = ${formatNumber(stresses[index], 2)}`;
    });
    say(
      "readout",
      `${lines.join("\n")}\ncount = ${step}\nWidth ${formatNumber(readWidth(), 0)} mm. The latest stress uses force divided by the T1 area. At 20 mm and 25 kN the stress is 31.25 MPa.`,
    );
    say("latest", `Latest case: ${formatNumber(LOAD_CASES_KN[last], 0)} kN, ${formatNumber(stresses[last], 2)} MPa.`);
  };
  node("step").addEventListener("click", () => {
    if (step < LOAD_CASES_KN.length) step += 1;
    paint();
  });
  node("reset").addEventListener("click", () => {
    step = 0;
    say("latest", "No case yet.");
    paint();
  });
  node("width")?.addEventListener("input", paint);
  paint();
}

function bootFunctions() {
  const form = node("tie-form");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const result = node("readout");
    try {
      const report = barReport({
        name: "lab",
        material: "steel",
        length_m: parseNumber(form.length.value),
        width_mm: parseNumber(form.width.value),
        depth_mm: parseNumber(form.depth.value),
        force_kN: parseNumber(form.force.value),
        young_GPa: parseNumber(form.young.value),
      });
      result.dataset.state = "pass";
      result.textContent = [
        "bar_report(length_m, width_mm, depth_mm, force_kN, young_GPa)",
        `area_mm2 = ${formatNumber(report.area_mm2, 1)}`,
        `stress_MPa = ${formatNumber(report.stress_mpa, 3)}`,
        `elongation_mm = ${formatNumber(report.elongation_mm, 4)}`,
        "Returned values are the JavaScript twin of python/barbench.py.",
      ].join("\n");
    } catch (error) {
      result.dataset.state = "miss";
      result.textContent = error.message;
    }
  });
}

function bootArrays() {
  const names = ["T1", "T2", "T3"];
  const body = node("grid");
  const draw = () => {
    const width = Math.min(80, Math.max(10, Number(node("width")?.value ?? 20)));
    const sections = [
      [width, 40],
      [25, 25],
      [100, 150],
    ];
    const tie = barReport({ ...STEEL_TIE, width_mm: sections[0][0], depth_mm: sections[0][1] });
    body.replaceChildren();
    sections.forEach((row, i) => {
      const tr = document.createElement("tr");
      const label = document.createElement("th");
      label.textContent = names[i];
      tr.append(label);
      row.forEach((value, j) => {
        const cell = document.createElement("td");
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = String(value);
        button.addEventListener("click", () => {
          const stress = i === 0
            ? `\nAt ${formatNumber(STEEL_TIE.force_kN, 0)} kN the stress in T1 is ${formatNumber(tie.stress_mpa, 2)} MPa. At 20 mm wide that stress is 31.25 MPa.`
            : "";
          say(
            "readout",
            `sections[${i}][${j}] = ${value}\nThat is the ${j === 0 ? "width" : "depth"} of ${names[i]}, in millimetres.\nsections[${i}] is the whole row [${row.join(", ")}].\nA slice of the first column is [${sections.map((item) => item[0]).join(", ")}].${stress}`,
          );
        });
        cell.append(button);
        tr.append(cell);
      });
      body.append(tr);
    });
    say("readout", `Choose a cell. T1 width is ${width} mm. The index is a position, not a force. At 20 mm by 40 mm and ${formatNumber(STEEL_TIE.force_kN, 0)} kN the stress is 31.25 MPa.`);
  };
  node("width")?.addEventListener("input", draw);
  draw();
}

function bootMatrices() {
  const chain = twoSpringChain(SPRING_K1_N_PER_M, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N);
  const matrix = [
    [chain.k11, chain.k12],
    [chain.k12, chain.k22],
  ];
  const form = node("matrix-form");
  const paint = () => {
    const u1 = parseNumber(form.u1.value) / 1000;
    const u2 = parseNumber(form.u2.value) / 1000;
    const f1 = matrix[0][0] * u1 + matrix[0][1] * u2;
    const f2 = matrix[1][0] * u1 + matrix[1][1] * u2;
    say(
      "readout",
      `K is [[${formatNumber(matrix[0][0], 0)}, ${formatNumber(matrix[0][1], 0)}], [${formatNumber(matrix[1][0], 0)}, ${formatNumber(matrix[1][1], 0)}]] N/m\n` +
        `u = [${formatNumber(u1, 4)}, ${formatNumber(u2, 4)}] m\n` +
        `K times u = [${formatNumber(f1, 3)}, ${formatNumber(f2, 3)}] N\n` +
        `The applied forces are [${SPRING_F1_N}, ${SPRING_F2_N}] N.\n` +
        "Swapping the order to u times K is not the same calculation. This page multiplies the matrix by the column.",
    );
  };
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    try {
      paint();
    } catch (error) {
      say("readout", error.message);
    }
  });
  node("preset").addEventListener("click", () => {
    form.u1.value = String(chain.u1_mm);
    form.u2.value = String(chain.u2_mm);
    paint();
  });
}

function bootRoots() {
  const tie = workedTie();
  const state = { low: 0, high: 1, guard: 0, residual: () => 0, forceMax: 1 };
  const svg = node("curve");
  const redraw = () => {
    const targetMm = Math.min(1, Math.max(0.1, Number(node("target")?.value ?? 0.5)));
    const target = targetMm / 1000;
    const residual = (forceN) => elongationM(forceN, tie.length_m, tie.area_m2, tie.young_pa) - target;
    const closed = (target * tie.area_m2 * tie.young_pa) / tie.length_m;
    const forceMax = closed * 2;
    const samples = [];
    for (let i = 0; i <= 40; i += 1) {
      const force = (i / 40) * forceMax;
      samples.push({ force, value: residual(force) });
    }
    const width = 640;
    const height = 280;
    const pad = 36;
    const minY = Math.min(...samples.map((item) => item.value));
    const maxY = Math.max(...samples.map((item) => item.value));
    const xOf = (force) => pad + (force / forceMax) * (width - pad * 2);
    const yOf = (value) => {
      const span = maxY - minY || 1;
      return height - pad - ((value - minY) / span) * (height - pad * 2);
    };
    const poly = samples.map((item) => `${xOf(item.force).toFixed(1)},${yOf(item.value).toFixed(1)}`).join(" ");
    const zeroY = yOf(0);
    svg.innerHTML = `
      <line x1="${pad}" y1="${zeroY}" x2="${width - pad}" y2="${zeroY}" stroke="${muted}" />
      <polyline fill="none" stroke="${accent}" stroke-width="2" points="${poly}" />
      <line id="low-mark" x1="${xOf(0)}" y1="${pad}" x2="${xOf(0)}" y2="${height - pad}" stroke="${sand}" />
      <line id="high-mark" x1="${xOf(forceMax)}" y1="${pad}" x2="${xOf(forceMax)}" y2="${height - pad}" stroke="${sand}" />
      <text x="${pad}" y="20" fill="${ink}" font-size="13">elongation minus ${formatNumber(targetMm, 2)} mm</text>
    `;
    state.low = 0;
    state.high = forceMax;
    state.guard = 0;
    state.residual = residual;
    state.forceMax = forceMax;
    state.xOf = xOf;
    say("readout", `Target ${formatNumber(targetMm, 2)} mm. The closed form is ${formatNumber(closed / 1000, 3)} kN. At 0.50 mm that force is 33.333 kN. Step the interval. Python's brentq is a different algorithm on your computer.`);
  };
  node("step").addEventListener("click", () => {
    if (state.guard > 40) return;
    state.guard += 1;
    const mid = 0.5 * (state.low + state.high);
    const value = state.residual(mid);
    if (state.residual(state.low) * value <= 0) state.high = mid;
    else state.low = mid;
    const lowLine = svg.querySelector("#low-mark");
    const highLine = svg.querySelector("#high-mark");
    lowLine.setAttribute("x1", state.xOf(state.low));
    lowLine.setAttribute("x2", state.xOf(state.low));
    highLine.setAttribute("x1", state.xOf(state.high));
    highLine.setAttribute("x2", state.xOf(state.high));
    say(
      "readout",
      `Step ${state.guard}. The interval is ${formatNumber(state.low / 1000, 3)} kN to ${formatNumber(state.high / 1000, 3)} kN.\nMidpoint residual ${formatNumber(value * 1000, 6)} mm.\nThis is bisection written in JavaScript. It is not SciPy, and it is not brentq.`,
    );
  });
  node("target")?.addEventListener("input", redraw);
  redraw();
}

function bootSweep() {
  const tie = workedTie();
  const slider = node("force");
  const paint = () => {
    const forceKn = Number(slider.value);
    const report = barReport({ ...STEEL_TIE, force_kN: forceKn });
    const ratio = Math.min(report.stress_mpa / 250, 1);
    const svg = node("chart");
    const x = 40 + ratio * 520;
    svg.innerHTML = `
      <line x1="40" y1="120" x2="560" y2="120" stroke="${line}" />
      <line x1="40" y1="40" x2="40" y2="120" stroke="${muted}" />
      <line x1="${40 + 520}" y1="36" x2="${40 + 520}" y2="128" stroke="${sand}" />
      <circle cx="${x}" cy="120" r="6" fill="${accent}" />
      <text x="40" y="24" fill="${ink}" font-size="14">Stress from 0 to the 250 MPa classroom limit</text>
      <text x="40" y="156" fill="${muted}" font-size="13">0 MPa</text>
      <text x="470" y="156" fill="${sand}" font-size="13">250 MPa</text>
    `;
    const state = report.stress_mpa > 250 ? "above the classroom limit" : "at or below the classroom limit";
    say(
      "readout",
      `${formatNumber(forceKn, 0)} kN gives ${formatNumber(report.stress_mpa, 2)} MPa, ${state}.\nThe axis in this picture starts at zero. The limit is a classroom number, not a code clause.`,
    );
  };
  slider.addEventListener("input", paint);
  paint();
}

function bootTolerance() {
  const sum = 0.1 + 0.2;
  const slider = node("tol");
  const paint = () => {
    const tol = Number(slider.value);
    const close = Math.abs(sum - 0.3) <= tol;
    say(
      "readout",
      `0.1 + 0.2 = ${sum}\n0.1 + 0.2 == 0.3 is ${sum === 0.3}\nAbsolute difference ${Math.abs(sum - 0.3)}\nWithin ${tol} is ${close}.\nA tolerance has to be chosen. Equality with == does not know your engineering unit.`,
    );
  };
  slider.addEventListener("input", paint);
  paint();
}

function bootPlots() {
  let zoomed = false;
  const paint = () => {
    const tie = tieAtWidth(readWidth());
    const stresses = stressesForLoadCases(tie.area_m2, LOAD_CASES_KN);
    const maxStress = Math.max(...stresses);
    const yMin = zoomed && maxStress > 30 ? 30 : 0;
    const yMax = Math.max(40, maxStress * 1.05);
    const width = 640;
    const height = 280;
    const pad = 40;
    const xOf = (index) => pad + (index / (LOAD_CASES_KN.length - 1)) * (width - pad * 2);
    const yOf = (stress) => height - pad - ((stress - yMin) / (yMax - yMin)) * (height - pad * 2);
    const poly = stresses.map((stress, index) => `${xOf(index).toFixed(1)},${yOf(stress).toFixed(1)}`).join(" ");
    node("chart").innerHTML = `
      <line x1="${pad}" y1="${height - pad}" x2="${width - pad}" y2="${height - pad}" stroke="${muted}" />
      <line x1="${pad}" y1="${pad}" x2="${pad}" y2="${height - pad}" stroke="${muted}" />
      <polyline fill="none" stroke="${accent}" stroke-width="2" points="${poly}" />
      ${stresses
        .map(
          (stress, index) =>
            `<circle cx="${xOf(index).toFixed(1)}" cy="${yOf(stress).toFixed(1)}" r="4" fill="${ink}" />`,
        )
        .join("")}
      <text x="${pad}" y="24" fill="${ink}" font-size="14">${yMin === 30 ? "Vertical axis starts at 30 MPa" : "Vertical axis starts at 0 MPa"}</text>
    `;
    const low = formatNumber(stresses[0], 2);
    const high = formatNumber(maxStress, 2);
    const hidden = zoomed && maxStress <= 30;
    say(
      "readout",
      hidden
        ? `Width ${formatNumber(readWidth(), 0)} mm. The six stresses run from ${low} MPa to ${high} MPa, all below 30 MPa, so the picture keeps an axis from zero.`
        : yMin === 30
          ? `Width ${formatNumber(readWidth(), 0)} mm. The axis starts at 30 MPa. The stresses run from ${low} MPa to ${high} MPa. At 20 mm they run from 6.25 MPa to 37.5 MPa. A zoomed axis can be useful after you have shown the zero, and it is misleading as the only picture.`
          : `Width ${formatNumber(readWidth(), 0)} mm. The axis starts at zero. The stresses run from ${low} MPa to ${high} MPa. At 20 mm the largest is 37.5 MPa, below the 250 MPa classroom limit.`,
    );
  };
  node("toggle").addEventListener("click", () => {
    zoomed = !zoomed;
    node("toggle").textContent = zoomed ? "Show the axis from zero" : "Zoom the axis to 30 MPa";
    paint();
  });
  node("width")?.addEventListener("input", paint);
  paint();
}

const boots = {
  loops: bootLoops,
  functions: bootFunctions,
  arrays: bootArrays,
  matrices: bootMatrices,
  roots: bootRoots,
  sweep: bootSweep,
  tolerance: bootTolerance,
  plots: bootPlots,
};

const name = document.body.dataset.lab;
if (boots[name]) boots[name]();

if (typeof document !== "undefined") {
  mountLaboratory(document);
  mountTeaching(document);
}
