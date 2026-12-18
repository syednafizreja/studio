/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   One panel for the shared beam. The stage selects which readout is shown. */

import {
  BENCH,
  benchDeflectionDownM,
  benchEquilibrium,
  benchMidspanDownM,
  benchMomentNm,
  benchShearN,
  benchStations,
} from "./bench-beam.js";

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

function fixed(value, digits) {
  return Number(value).toFixed(digits);
}

export function mountBenchBeam(doc = document) {
  const host = doc.getElementById("bench-beam");
  if (!host || host.dataset.ready === "1") return;
  host.dataset.ready = "1";
  const stage = host.dataset.stage || "statics";
  const status = el("p", { id: "bench-status", role: "status", "aria-live": "polite" });
  const slider = el("input", {
    id: "bench-x",
    type: "range",
    min: "0",
    max: String(BENCH.length_m),
    step: "0.1",
    value: String(BENCH.length_m / 2),
    "aria-label": "Position along the beam, in metres",
    "aria-valuemin": "0",
    "aria-valuemax": String(BENCH.length_m),
  });
  const reset = el("button", { type: "button", id: "bench-reset" }, "Reset position");
  const extra = el("div", { id: "bench-extra" });
  host.append(
    el("p", {}, `Simply supported beam, ${BENCH.length_m} m, uniform ${BENCH.intensity_N_per_m / 1000} kN/m, section ${BENCH.width_m * 1000} mm by ${BENCH.depth_m * 1000} mm, E = 200 GPa. One JavaScript model. This panel does not run Python.`),
    el("label", { for: "bench-x" }, "Position x, in metres"),
    slider,
    reset,
    extra,
    status,
  );
  const paint = (fem) => {
    const x = Number(slider.value);
    slider.setAttribute("aria-valuenow", String(x));
    const lines = [
      `x = ${fixed(x, 1)} m`,
      `shear = ${fixed(benchShearN(x) / 1000, 3)} kN`,
      `moment = ${fixed(benchMomentNm(x) / 1000, 3)} kN m`,
      `downward deflection = ${fixed(benchDeflectionDownM(x) * 1000, 3)} mm`,
    ];
    if (stage === "integral") {
      lines.push(`total load, the integral of the intensity, = ${fixed(benchEquilibrium().rhs[0] / 1000, 3)} kN`);
    }
    if (stage === "system") {
      const system = benchEquilibrium();
      lines.push(`reaction equations: RA + RB = ${fixed(system.rhs[0] / 1000, 3)} kN, and RB times L = ${fixed(system.rhs[1] / 1000, 3)} kN m`);
      lines.push(`each reaction = ${fixed(system.reaction_N[0] / 1000, 3)} kN. A zero residual of those two equations is not a safety check.`);
    }
    if (stage === "geometry") {
      const sample = benchStations(4);
      lines.push(`4 equal segments are ${fixed(sample.segment_m, 3)} m each. ${sample.kind}.`);
    }
    if (stage === "fem" && fem) {
      const exact = benchMidspanDownM();
      const rows = [1, 2, 4, 8].map((count) => {
        const got = fem.udlAt(count, BENCH.length_m / 2);
        return `${count} elements: ${fixed(got * 1000, 3)} mm, absolute error ${fixed(Math.abs(got - exact) * 1000, 4)} mm`;
      });
      lines.push(`analytical midspan ${fixed(exact * 1000, 3)} mm`);
      lines.push(...rows);
      lines.push("Closer agreement as the element count rises is a check of this beam element. It is not a laboratory measurement.");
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
    import("../../courses/07-finite-element-methods/js/fem.js").then((fem) => {
      host._fem = fem;
      paint(fem);
    });
  } else {
    paint(null);
  }
}
