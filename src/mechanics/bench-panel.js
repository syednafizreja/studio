/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   One panel for the shared beam. The stage selects which picture is shown. */

import {
  BENCH,
  benchAccumulatedN,
  benchDeflectionDownM,
  benchEquilibrium,
  benchMomentNm,
  benchShearN,
  benchStations,
} from "./bench-beam.js";

const NS = "http://www.w3.org/2000/svg";

function el(tag, props = {}, text) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (value == null || value === false) continue;
    if (key === "class") node.className = value;
    else node.setAttribute(key, String(value));
  }
  if (text != null) node.textContent = text;
  return node;
}

function svgEl(tag, props = {}) {
  const node = document.createElementNS(NS, tag);
  for (const [key, value] of Object.entries(props)) node.setAttribute(key, String(value));
  return node;
}

function fixed(value, digits) {
  return Number(value).toFixed(digits);
}

function percentText(fraction) {
  const value = fraction * 100;
  if (value >= 1) return value.toFixed(4);
  if (value >= 0.01) return value.toFixed(5);
  return value.toFixed(6);
}

function svgText(parent, x, y, content) {
  const node = svgEl("text", { x, y, fill: "currentColor", "font-size": 14 });
  node.textContent = content;
  parent.append(node);
}

function poly(parent, pairs, className) {
  parent.append(svgEl("polyline", { class: className, points: pairs.map(([x, y]) => `${x.toFixed(2)},${y.toFixed(2)}`).join(" ") }));
}

const TASK = {
  integral: "Predict the force accumulated from the left end before you move the station. The band is the intensity, 4 kN/m. The shaded part is force, in kN. The 12 kN/m load on 4 m, earlier in this lesson, is a different example.",
  system: "Predict one support reaction. The table is vertical equilibrium and moment equilibrium. Elimination solves it. It is not a beam stiffness matrix.",
  statics: "Predict the shear at midspan. Positive shear means the left reaction still exceeds the load accumulated from the left. Positive moment sags the beam. The 12 kN point load at 2 m is a different problem.",
  geometry: "Predict the length of one piece when the span is split into 4 equal segments. The solid curve is the analytical deflection. The dashed chords join the stations. Those chords are not a Gmsh mesh.",
  fem: "Predict whether a midspan node that matches the formula means the curve between the nodes is exact. The solid curve is the analytical quartic. The dashed curve is the cubic element interpolation. Eight elements do not certify every later mesh.",
};

export function mountBenchBeam(doc = document) {
  const host = doc.getElementById("bench-beam");
  if (!host || host.dataset.ready === "1") return;
  host.dataset.ready = "1";
  const stage = host.dataset.stage || "statics";
  const status = el("p", { id: "bench-status", role: "status", "aria-live": "polite" });
  const task = el("p", { id: "bench-task" }, TASK[stage] || TASK.statics);
  const slider = el("input", {
    id: "bench-x",
    type: "range",
    min: "0",
    max: String(BENCH.length_m),
    step: "0.1",
    value: String(BENCH.length_m / 2),
    "aria-label": "Position along the beam, in metres",
    "aria-describedby": "bench-task",
    "aria-valuemin": "0",
    "aria-valuemax": String(BENCH.length_m),
  });
  const reset = el("button", { type: "button", id: "bench-reset" }, "Reset position");
  const figure = el("div", { id: "bench-figure" });
  const counts = el("div", { class: "bench-counts", role: "group", "aria-label": "Number of beam elements" });
  let mesh = 1;
  if (stage === "fem") {
    [1, 2, 4, 8].forEach((count) => {
      const button = el("button", { type: "button", "data-elements": String(count) }, `${count} ${count === 1 ? "element" : "elements"}`);
      button.addEventListener("click", () => {
        mesh = count;
        paint(host._fem || null);
      });
      counts.append(button);
    });
  }
  const parts = [
    el("p", { id: "bench-identity" }, `Simply supported beam, ${BENCH.length_m} m, uniform ${BENCH.intensity_N_per_m / 1000} kN/m, section ${BENCH.width_m * 1000} mm by ${BENCH.depth_m * 1000} mm, E = 200 GPa. One JavaScript model. This panel does not run Python.`),
    task,
  ];
  if (stage === "fem") parts.push(counts);
  parts.push(el("label", { for: "bench-x" }, "Position x, in metres. Arrow keys move the station."), slider, reset, figure, status);
  host.append(...parts);

  const paint = (fem) => {
    const x = Number(slider.value);
    slider.setAttribute("aria-valuenow", String(x));
    slider.setAttribute("aria-valuetext", `${fixed(x, 1)} metres`);
    const shear = benchShearN(x) / 1000;
    const moment = benchMomentNm(x) / 1000;
    const down = benchDeflectionDownM(x) * 1000;
    const lines = [
      `x = ${fixed(x, 1)} m`,
      `shear = ${fixed(shear, 3)} kN`,
      `moment = ${fixed(moment, 3)} kN m`,
      `downward deflection = ${fixed(down, 3)} mm`,
    ];
    if (stage === "integral") {
      const accumulated = benchAccumulatedN(x) / 1000;
      const total = benchEquilibrium().rhs[0] / 1000;
      lines.push(`accumulated force from the left end = ${fixed(accumulated, 3)} kN`);
      lines.push(`total load, the integral over the whole span, = ${fixed(total, 3)} kN`);
      figure.replaceChildren(integralFigure(x, accumulated));
    }
    if (stage === "system") {
      const system = benchEquilibrium();
      const forceGap = system.matrix[0][0] * system.reaction_N[0] + system.matrix[0][1] * system.reaction_N[1] - system.rhs[0];
      const momentGap = system.matrix[1][0] * system.reaction_N[0] + system.matrix[1][1] * system.reaction_N[1] - system.rhs[1];
      lines.push(`RA + RB = ${fixed(system.rhs[0] / 1000, 3)} kN`);
      lines.push(`moment about the left end = ${fixed(system.rhs[1] / 1000, 3)} kN m`);
      lines.push(`each reaction = ${fixed(system.reaction_N[0] / 1000, 3)} kN`);
      lines.push(`substituting those reactions leaves a force residual ${Math.abs(forceGap) < 0.001 ? "below 0.001 N" : `${fixed(forceGap, 3)} N`} and a moment residual ${Math.abs(momentGap) < 0.001 ? "below 0.001 N m" : `${fixed(momentGap, 3)} N m`}`);
      lines.push("Course 04 finds the reactions by elimination. A zero residual is not a safety check.");
      figure.replaceChildren(systemTable(system));
    }
    if (stage === "statics") {
      lines.push("The diagrams use the same shear and moment as these values.");
      figure.replaceChildren(staticsFigure(x));
    }
    if (stage === "geometry") {
      const sample = benchStations(4);
      lines.push(`4 equal segments are ${fixed(sample.segment_m, 3)} m each, so there are ${sample.points.length} stations. ${sample.kind}.`);
      figure.replaceChildren(geometryFigure(sample));
    }
    if (stage === "fem" && fem) {
      counts.querySelectorAll("button").forEach((button) => {
        button.setAttribute("aria-pressed", Number(button.dataset.elements) === mesh ? "true" : "false");
      });
      const reports = [1, 2, 4, 8].map((count) => fem.udlFieldReport(count));
      const selected = reports.find((report) => report.elements === mesh);
      lines.push(`analytical midspan ${fixed(selected.exactMidM * 1000, 3)} mm`);
      const recovered = fem.udlMomentNm(mesh, BENCH.length_m / 2) / 1000;
      const analyticalMoment = benchMomentNm(BENCH.length_m / 2) / 1000;
      lines.push(`selected ${mesh} ${mesh === 1 ? "element" : "elements"}: nodal midspan ${fixed(selected.midDownM * 1000, 3)} mm, field error ${percentText(selected.relativeL2)}%, curvature error ${percentText(selected.relativeEnergy)}%`);
      lines.push(`element moment recovered at midspan ${fixed(recovered, 3)} kN m against analytical ${fixed(analyticalMoment, 3)} kN m. Exact displacement at a node does not make the curvature exact`);
      reports.forEach((report) => {
        lines.push(`${report.elements} ${report.elements === 1 ? "element" : "elements"}: nodal absolute error ${fixed(Math.abs(report.midDownM - report.exactMidM) * 1000, 4)} mm, field error ${percentText(report.relativeL2)}%`);
      });
      lines.push("A node can match the quartic while the cubic between the nodes does not. Field error is the whole curve. This is not a laboratory measurement, and eight elements do not certify every later mesh.");
      figure.replaceChildren(femFigure(fem, mesh, selected));
    }
    if (stage === "fem" && !fem) {
      lines.push("Loading the beam-element comparison.");
    }
    const sentence = lines.join(". ");
    status.textContent = sentence.endsWith(".") ? sentence : `${sentence}.`;
  };

  slider.addEventListener("input", () => paint(host._fem || null));
  reset.addEventListener("click", () => {
    slider.value = String(BENCH.length_m / 2);
    paint(host._fem || null);
  });
  if (stage === "fem") {
    status.textContent = "Loading the beam-element comparison.";
    import("../../courses/07-finite-element-methods/js/fem.js").then((fem) => {
      host._fem = fem;
      paint(fem);
    }).catch(() => {
      status.textContent = "The beam-element comparison did not load.";
    });
  } else {
    paint(null);
  }
}

function integralFigure(x, accumulated) {
  const svg = svgEl("svg", {
    viewBox: "0 0 640 180",
    role: "img",
    "aria-label": `Intensity over 6 m. Shaded force from the left end to ${fixed(x, 1)} m is ${fixed(accumulated, 3)} kN.`,
  });
  const x0 = 48;
  const x1 = 600;
  const station = x0 + (x1 - x0) * (x / BENCH.length_m);
  svg.append(svgEl("rect", { class: "bench-guide", x: x0, y: 36, width: x1 - x0, height: 56 }));
  svg.append(svgEl("rect", { class: "bench-shade", x: x0, y: 36, width: Math.max(station - x0, 0), height: 56 }));
  svg.append(svgEl("line", { class: "bench-marker", x1: station, y1: 28, x2: station, y2: 100 }));
  svgText(svg, 48, 124, "0 m");
  svgText(svg, 560, 124, "6 m");
  svgText(svg, 48, 148, `band is 4 kN/m. Shaded force ${fixed(accumulated, 3)} kN`);
  return svg;
}

function systemTable(system) {
  const table = el("table");
  const caption = el("caption", {}, "Equilibrium of the shared beam. Not a stiffness matrix.");
  table.append(caption);
  const head = el("tr");
  ["Equation", "Left-hand side", "Right-hand side"].forEach((label) => head.append(el("th", { scope: "col" }, label)));
  const thead = el("thead");
  thead.append(head);
  table.append(thead);
  const body = el("tbody");
  const rows = [
    ["Vertical force", "RA + RB", `${fixed(system.rhs[0] / 1000, 3)} kN`],
    ["Moment about the left end", "RB times 6 m", `${fixed(system.rhs[1] / 1000, 3)} kN m`],
    ["Each simple support", "RA and RB", `${fixed(system.reaction_N[0] / 1000, 3)} kN`],
  ];
  rows.forEach(([equation, side, value]) => {
    const row = el("tr");
    row.append(el("th", { scope: "row" }, equation), el("td", {}, side), el("td", {}, value));
    body.append(row);
  });
  table.append(body);
  return table;
}

function staticsFigure(x) {
  const svg = svgEl("svg", {
    viewBox: "0 0 640 300",
    role: "img",
    "aria-label": `Shear and sagging moment along the beam. At ${fixed(x, 1)} m, shear is ${fixed(benchShearN(x) / 1000, 3)} kN and moment is ${fixed(benchMomentNm(x) / 1000, 3)} kN m.`,
  });
  const samples = [];
  for (let step = 0; step <= 30; step += 1) samples.push(step * BENCH.length_m / 30);
  const xPix = (place) => 48 + 552 * (place / BENCH.length_m);
  const yShear = (value) => 28 + 100 * (14 - value) / 28;
  const yMoment = (value) => 176 + 100 * (20 - value) / 20;
  svg.append(svgEl("line", { class: "bench-guide", x1: 48, y1: yShear(0), x2: 600, y2: yShear(0) }));
  svg.append(svgEl("line", { class: "bench-guide", x1: 48, y1: yMoment(0), x2: 600, y2: yMoment(0) }));
  poly(svg, samples.map((place) => [xPix(place), yShear(benchShearN(place) / 1000)]), "bench-exact");
  poly(svg, samples.map((place) => [xPix(place), yMoment(benchMomentNm(place) / 1000)]), "bench-moment");
  svg.append(svgEl("line", { class: "bench-marker", x1: xPix(x), y1: 24, x2: xPix(x), y2: 132 }));
  svg.append(svgEl("line", { class: "bench-marker", x1: xPix(x), y1: 168, x2: xPix(x), y2: 280 }));
  svgText(svg, 48, 18, "shear, kN");
  svgText(svg, 48, 166, "sagging moment, kN m");
  return svg;
}

function geometryFigure(sample) {
  const svg = svgEl("svg", {
    viewBox: "0 0 640 220",
    role: "img",
    "aria-label": `Analytical deflection and four straight chords of ${fixed(sample.segment_m, 1)} m. Not a Gmsh mesh.`,
  });
  const xPix = (place) => 48 + 552 * (place / BENCH.length_m);
  const yPix = (mm) => 28 + 150 * (mm / 12);
  const smooth = [];
  for (let step = 0; step <= 48; step += 1) {
    const place = step * BENCH.length_m / 48;
    smooth.push([xPix(place), yPix(benchDeflectionDownM(place) * 1000)]);
  }
  svg.append(svgEl("line", { class: "bench-guide", x1: 48, y1: yPix(0), x2: 600, y2: yPix(0) }));
  poly(svg, smooth, "bench-exact");
  poly(svg, sample.points.map((point) => [xPix(point.x_m), yPix(point.down_m * 1000)]), "bench-chord");
  sample.points.forEach((point) => {
    svg.append(svgEl("circle", { class: "bench-node", cx: xPix(point.x_m), cy: yPix(point.down_m * 1000), r: 4 }));
  });
  svgText(svg, 48, 208, "x (m), downward (mm). Solid curve, dashed chords.");
  return svg;
}

function femFigure(fem, mesh, selected) {
  const svg = svgEl("svg", {
    viewBox: "0 0 640 230",
    role: "img",
    "aria-label": `${mesh} element comparison. Solid analytical deflection, dashed element interpolation. Field error ${percentText(selected.relativeL2)} percent. Nodal midspan ${fixed(selected.midDownM * 1000, 3)} mm.`,
  });
  const xPix = (place) => 48 + 552 * (place / BENCH.length_m);
  const yPix = (mm) => 24 + 160 * (mm / 12);
  const exact = [];
  const numeric = [];
  for (let step = 0; step <= 48; step += 1) {
    const place = step * BENCH.length_m / 48;
    exact.push([xPix(place), yPix(benchDeflectionDownM(place) * 1000)]);
    numeric.push([xPix(place), yPix(fem.udlDownM(mesh, place) * 1000)]);
  }
  svg.append(svgEl("line", { class: "bench-guide", x1: 48, y1: yPix(0), x2: 600, y2: yPix(0) }));
  poly(svg, exact, "bench-exact");
  poly(svg, numeric, "bench-fe");
  for (let index = 0; index <= mesh; index += 1) {
    const place = index * BENCH.length_m / mesh;
    svg.append(svgEl("circle", { class: "bench-node", cx: xPix(place), cy: yPix(fem.udlDownM(mesh, place) * 1000), r: 4 }));
  }
  svgText(svg, 48, 214, `x (m), down (mm). Dashed element, dots are nodes. Field error ${percentText(selected.relativeL2)}%`);
  return svg;
}
