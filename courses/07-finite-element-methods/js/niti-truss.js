/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser drawing of stored reference data. This file does not run OpenSees or C++. */

import { NITI_REFERENCE } from "./niti-reference.js";

function $(id) {
  return document.getElementById(id);
}

function scale(value, min, max, a, b) {
  if (max === min) return (a + b) / 2;
  return a + ((value - min) / (max - min)) * (b - a);
}

function polyline(points, stroke) {
  return `<polyline fill="none" stroke="${stroke}" stroke-width="2" points="${points}"></polyline>`;
}

function chart(steps, xKey, yKey, xLabel, yLabel) {
  const xs = steps.map((step) => step[xKey]);
  const ys = steps.map((step) => step[yKey]);
  const minX = Math.min(...xs);
  const maxX = Math.max(...xs);
  const minY = Math.min(...ys);
  const maxY = Math.max(...ys);
  const points = steps
    .map((step) => `${scale(step[xKey], minX, maxX, 48, 600).toFixed(1)},${scale(step[yKey], minY, maxY, 250, 28).toFixed(1)}`)
    .join(" ");
  return `<svg viewBox="0 0 640 280" role="img" aria-label="${yLabel} against ${xLabel}">
    <text x="48" y="18">${yLabel}</text>
    <text x="430" y="272">${xLabel}</text>
    ${polyline(points, "currentColor")}
  </svg>`;
}

function truss(step) {
  const nodes = NITI_REFERENCE.nodes;
  const map = (pair) => {
    const x = 40 + (pair[0] / 4000) * 520;
    const y = 250 - (pair[1] / 3000) * 200;
    return [x, y];
  };
  const lines = NITI_REFERENCE.members
    .map((member) => {
      const a = map(nodes[String(member.i)]);
      const b = map(nodes[String(member.j)]);
      const stroke = member.niti ? "var(--accent)" : "currentColor";
      const width = member.niti ? 4 : 2;
      return `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${stroke}" stroke-width="${width}"></line>`;
    })
    .join("");
  const dots = Object.entries(nodes)
    .map(([id, pair]) => {
      const point = map(pair);
      return `<circle cx="${point[0]}" cy="${point[1]}" r="5" fill="currentColor"></circle><text x="${point[0] + 8}" y="${point[1] - 8}">${id}</text>`;
    })
    .join("");
  return `<svg viewBox="0 0 640 280" role="img" aria-label="Braced truss at roof displacement ${step.roof_mm.toFixed(1)} mm">${lines}${dots}</svg>`;
}

function residual(step) {
  const history = step.residual_history_N;
  if (!history.length) return "<p>The unloaded start has no Newton correction.</p>";
  const rows = history.map((value, index) => `<li>Pass ${index}: residual ${value.toExponential(3)} N</li>`).join("");
  return `<ol>${rows}</ol>`;
}

function render(index) {
  const step = NITI_REFERENCE.steps[index];
  $("niti-truss-figure").innerHTML = truss(step);
  $("niti-force").innerHTML = chart(NITI_REFERENCE.steps, "roof_mm", "base_shear_N", "roof displacement, mm", "base shear, N");
  $("niti-stress").innerHTML = chart(NITI_REFERENCE.steps, "brace_strain", "brace_stress_MPa", "brace strain", "brace stress, MPa");
  $("niti-z").innerHTML = chart(NITI_REFERENCE.steps, "step", "brace_z", "accepted step", "signed martensite fraction");
  $("niti-residual").innerHTML = residual(step);
  $("niti-status").textContent =
    `Step ${step.step}. Roof ${step.roof_mm.toFixed(3)} mm. Base shear ${step.base_shear_N.toFixed(3)} N. ` +
    `Brace strain ${step.brace_strain.toExponential(4)}. Brace stress ${step.brace_stress_MPa.toFixed(3)} MPa. ` +
    `Signed martensite ${step.brace_z.toFixed(4)}. Tangent ${step.brace_tangent_MPa.toFixed(3)} MPa. ` +
    `Newton corrections ${step.iterations}.`;
}

export function mountNitiTruss() {
  const slider = $("niti-step");
  if (!slider) return;
  slider.min = "0";
  slider.max = String(NITI_REFERENCE.steps.length - 1);
  slider.value = "0";
  const show = () => render(Number(slider.value));
  slider.addEventListener("input", show);
  $("niti-prev").addEventListener("click", () => {
    slider.value = String(Math.max(0, Number(slider.value) - 1));
    show();
  });
  $("niti-next").addEventListener("click", () => {
    slider.value = String(Math.min(NITI_REFERENCE.steps.length - 1, Number(slider.value) + 1));
    show();
  });
  $("niti-reset").addEventListener("click", () => {
    slider.value = "0";
    show();
  });
  $("niti-note").textContent = NITI_REFERENCE.label;
  show();
}

mountNitiTruss();
