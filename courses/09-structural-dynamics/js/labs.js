/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser laboratories. Every number comes from dynamics.js.
   These pages do not run Python or OpenSeesPy. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  DIAPHRAGM_FORCE_N,
  DIAPHRAGM_KA,
  DIAPHRAGM_KB,
  FORCE_N,
  MASS_KG,
  STIFFNESS_N_PER_M,
  U0_M,
  YIELD_FORCE_N,
  ZETA,
  bilinearHistory,
  correlation,
  cqc,
  exactStep,
  flexibleDiaphragm,
  formatNumber,
  freeResponse,
  halfSine,
  harmonicAmplitude,
  harmonicPhase,
  harmonicTotal,
  naturalPeriod,
  newmark,
  newmarkStepHistory,
  oscillatorPeaks,
  participation,
  rayleighCoefficients,
  rayleighRatio,
  residualDisplacement,
  rigidDiaphragm,
  shearFrequencies,
  shownShearMode,
  significantDuration,
  srss,
  syntheticSeries,
} from "./dynamics.js";

const lab = document.body.dataset.lab;
const plot = document.querySelector("#plot");
const readout = document.querySelector("#readout");
const NS = "http://www.w3.org/2000/svg";

function node(name, attrs, text) {
  const drawn = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attrs)) drawn.setAttribute(key, String(value));
  if (text !== undefined) drawn.textContent = text;
  return drawn;
}

function clearPlot() {
  while (plot.firstChild) plot.removeChild(plot.firstChild);
}

function say(lines) {
  readout.textContent = lines.filter((line) => line !== undefined).join("\n");
}

function numberValue(id, fallback) {
  const field = document.querySelector(id);
  if (!field) return fallback;
  const value = Number(field.value);
  return Number.isFinite(value) ? value : fallback;
}

function polyline(points, colour) {
  return node("polyline", {
    fill: "none",
    stroke: colour,
    "stroke-width": "2",
    points: points.map((pair) => pair.join(",")).join(" "),
  });
}

function axes() {
  plot.append(node("line", { x1: 48, y1: 280, x2: 620, y2: 280, stroke: "#9aa3ab" }));
  plot.append(node("line", { x1: 48, y1: 20, x2: 48, y2: 280, stroke: "#9aa3ab" }));
}

function seriesPoints(values, x0, x1, y0, y1) {
  const peak = Math.max(...values.map((value) => Math.abs(value)), 1e-12);
  return values.map((value, index) => {
    const x = x0 + (x1 - x0) * index / Math.max(values.length - 1, 1);
    const y = 150 - (value / peak) * 110;
    return [x, y];
  }).concat([]);
}

function drawSeries(values, colour = "#22d3ee") {
  clearPlot();
  axes();
  const drawn = values.map((value, index) => {
    const x = 48 + 560 * index / Math.max(values.length - 1, 1);
    return [x, value];
  });
  const peak = Math.max(...values.map((value) => Math.abs(value)), 1e-12);
  const points = drawn.map(([x, value]) => [x, 150 - (value / peak) * 110]);
  plot.append(polyline(points, colour));
  plot.append(node("text", { x: 56, y: 36, fill: "#ecebe8", "font-size": "13" }, "The vertical scale follows the largest absolute value on this curve."));
}

function samplesOf(callback, count, end) {
  const values = [];
  for (let index = 0; index <= count; index += 1) values.push(callback(end * index / count));
  return values;
}

let motion = null;
function teachingMotion() {
  if (!motion) motion = syntheticSeries();
  return motion;
}

function render() {
  if (lab === "free") {
    const mass = numberValue("#mass", MASS_KG);
    const stiffness = numberValue("#stiffness", STIFFNESS_N_PER_M);
    const initial = numberValue("#u0", U0_M);
    const period = naturalPeriod(stiffness, mass);
    const values = samplesOf((time) => freeResponse(time, 0, initial, 0, stiffness, mass), 80, period);
    drawSeries(values);
    say([
      `Undamped analytical solution. Mass ${formatNumber(mass, 1)} kg. Stiffness ${formatNumber(stiffness, 1)} N/m.`,
      `Period ${formatNumber(period, 6)} s. Circular frequency ${formatNumber(2 * Math.PI / period, 6)} rad/s.`,
      `At one quarter of the period the displacement is ${formatNumber(values[20], 6)} m.`,
      "The curve is the closed form, not a numerical integrator.",
    ]);
  } else if (lab === "damping") {
    const zeta = numberValue("#zeta", ZETA);
    const period = naturalPeriod();
    const values = samplesOf((time) => freeResponse(time, zeta, U0_M, 0), 120, 3 * period);
    drawSeries(values);
    const regime = zeta === 0 ? "undamped" : zeta < 1 ? "underdamped" : Math.abs(zeta - 1) < 1e-9 ? "critically damped" : "overdamped";
    say([
      `Damping ratio ${formatNumber(zeta, 3)}. The regime is ${regime}.`,
      `Initial displacement ${U0_M} m. Mass ${MASS_KG} kg. Stiffness ${STIFFNESS_N_PER_M} N/m.`,
      "Critical damping is the boundary between a crossing of zero and a return that does not oscillate.",
      "A named 5 percent is an assumption until a measurement or a code clause is cited for this structure.",
    ]);
  } else if (lab === "resonance") {
    const ratio = numberValue("#ratio", 1);
    const zeta = numberValue("#zeta", ZETA);
    const amplitude = harmonicAmplitude(FORCE_N, ratio, zeta);
    const phase = harmonicPhase(ratio, zeta);
    const period = naturalPeriod();
    const steady = samplesOf((time) => amplitude * Math.cos(ratio * 2 * Math.PI * time / period - phase), 100, 2 * period);
    const total = samplesOf((time) => harmonicTotal(time, FORCE_N, ratio, zeta), 100, 2 * period);
    clearPlot();
    axes();
    const scale = Math.max(...total.map((value) => Math.abs(value)), ...steady.map((value) => Math.abs(value)), 1e-12);
    const map = (values, colour) => {
      const points = values.map((value, index) => [48 + 560 * index / (values.length - 1), 150 - (value / scale) * 110]);
      plot.append(polyline(points, colour));
    };
    map(total, "#22d3ee");
    map(steady, "#d6a25e");
    say([
      `Cyan is the total solution from rest. Sand is the steady state only.`,
      `Frequency ratio ${formatNumber(ratio, 3)}. Damping ratio ${formatNumber(zeta, 3)}.`,
      `Steady amplitude ${formatNumber(amplitude, 6)} m. Static displacement ${formatNumber(FORCE_N / STIFFNESS_N_PER_M, 6)} m.`,
      `Phase lag ${formatNumber(phase, 4)} rad. At ratio 1 and damping 0.05 the amplitude is 0.01 m and the phase is pi/2.`,
      "Force amplitude 1000 N. Units of displacement are metres.",
    ]);
  } else if (lab === "base") {
    const amplitude = numberValue("#amplitude", 0.5);
    const steps = 80;
    const dt = 0.2 / steps;
    const history = newmark(MASS_KG, STIFFNESS_N_PER_M, (time) => -MASS_KG * halfSine(time, amplitude, 0.2), dt, steps, dampingCoefficientSafe());
    drawSeries(history.displacement);
    say([
      "Relative displacement under a half-sine ground acceleration. The half-sine is a teaching pulse, not a record.",
      `Pulse amplitude ${formatNumber(amplitude, 3)} m/s^2. Duration 0.2 s. Damping ratio ${ZETA}.`,
      `Relative displacement at the end of the pulse window: ${formatNumber(history.displacement.at(-1), 6)} m.`,
      "The equation uses force equal to minus mass times ground acceleration. That is not a static load of the same number of newtons.",
    ]);
  } else if (lab === "spectrum") {
    const period = numberValue("#period", naturalPeriod());
    const peaks = oscillatorPeaks(teachingMotion().acceleration_m_per_s2, teachingMotion().dt_s, period, ZETA);
    drawSeries(teachingMotion().acceleration_m_per_s2.filter((_, index) => index % 2 === 0));
    say([
      "The curve is the synthetic acceleration, drawn at every second sample. It is not a recorded motion.",
      `Oscillator period ${formatNumber(period, 4)} s. Damping ratio ${ZETA}.`,
      `Spectral displacement ${formatNumber(peaks.sd_m, 6)} m.`,
      `Pseudo-acceleration ${formatNumber(peaks.psa_m_per_s2, 6)} m/s^2.`,
      `Peak absolute acceleration ${formatNumber(peaks.sa_abs_m_per_s2, 6)} m/s^2.`,
      "Pseudo-acceleration is omega squared times spectral displacement. It is not defined as the peak absolute acceleration.",
    ]);
  } else if (lab === "signal") {
    const scale = numberValue("#scale", 1);
    const series = teachingMotion();
    const scaled = {
      ...series,
      acceleration_m_per_s2: series.acceleration_m_per_s2.map((value) => value * scale),
      pga_m_per_s2: series.pga_m_per_s2 * scale,
      mean_m_per_s2: series.mean_m_per_s2 * scale,
    };
    const duration = significantDuration(scaled);
    const plain = significantDuration(series);
    drawSeries(scaled.acceleration_m_per_s2.filter((_, index) => index % 2 === 0));
    say([
      "Synthetic modulated sine. Event: none. Station: none. Component: one teaching horizontal component.",
      `Scale ${formatNumber(scale, 2)}. Samples ${series.samples}. Time step ${series.dt_s} s. Duration ${formatNumber(series.duration_s, 2)} s.`,
      `Peak absolute acceleration ${formatNumber(scaled.pga_m_per_s2, 4)} m/s^2. Mean ${formatNumber(scaled.mean_m_per_s2, 6)} m/s^2.`,
      `Time from 5 percent to 95 percent of cumulative squared acceleration: ${formatNumber(duration.duration_s, 3)} s. Unscaled, that interval is ${formatNumber(plain.duration_s, 3)} s.`,
      "Multiplying every sample by the same scale changes the peak and leaves the significant duration unchanged. The checksum of the unscaled series is in data/PROVENANCE.md.",
    ]);
  } else if (lab === "twodof") {
    const force = numberValue("#force", 1000);
    const scale = force / 1000;
    drawSeries([0, 0.002 * scale, 0.003 * scale]);
    say([
      "Two-storey shear building. Each mass 1000 kg. Each storey stiffness 1e6 N/m.",
      `Equal static forces ${formatNumber(force, 1)} N.`,
      `Lower floor ${formatNumber(0.002 * scale, 6)} m. Roof ${formatNumber(0.003 * scale, 6)} m.`,
      "The hand solution of the two equilibrium equations gives 2 mm and 3 mm when each force is 1000 N.",
      "Stiffness matrix: [[2k, -k], [-k, k]].",
    ]);
  } else if (lab === "modes") {
    const shown = shownShearMode(numberValue("#storeys", 2), numberValue("#mode", 1));
    const { mode, shape } = shown;
    clearPlot();
    shape.forEach((value, index) => {
      const y = 260 - index * (220 / Math.max(shape.length - 1, 1));
      const x = 320 + value * 80;
      plot.append(node("circle", { cx: x, cy: y, r: 8, fill: "#22d3ee" }));
      if (index > 0) {
        const previous = shape[index - 1];
        const y0 = 260 - (index - 1) * (220 / Math.max(shape.length - 1, 1));
        plot.append(node("line", { x1: 320 + previous * 80, y1: y0, x2: x, y2: y, stroke: "#ecebe8", "stroke-width": "2" }));
      }
    });
    plot.append(node("line", { x1: 320, y1: 40, x2: 320, y2: 280, stroke: "#9aa3ab" }));
    say([
      shown.outside
        ? `A ${shown.storeys}-storey building has ${shown.storeys} modes in this model. Mode ${shown.requested} is outside that set, so the picture shows mode ${mode}.`
        : `Mode ${mode} of a ${shown.storeys}-storey uniform shear building. The sign of a mode is arbitrary.`,
      `Shape values, ground to roof order is the reverse of this list of floors: ${shape.map((value) => formatNumber(value, 4)).join(", ")}.`,
      shown.storeys === 2 ? "The two-storey ratios are (1+sqrt(5))/2 and (1-sqrt(5))/2." : "The three-storey shape uses sin(i (2j-1) pi / (2n+1)).",
      "This picture is not an OpenSees eigenvector.",
    ]);
  } else if (lab === "participation") {
    const mass = numberValue("#mass", MASS_KG);
    const modal = participation(mass);
    clearPlot();
    modal.effective_kg.forEach((mass, index) => {
      const height = (mass / modal.total_kg) * 180;
      plot.append(node("rect", { x: 120 + index * 180, y: 260 - height, width: 80, height, fill: "#22d3ee" }));
      plot.append(node("text", { x: 120 + index * 180, y: 280, fill: "#ecebe8", "font-size": "13" }, `mode ${index + 1}`));
    });
    say([
      `Each floor mass ${formatNumber(mass, 1)} kg.`,
      `Effective modal mass, mode 1: ${formatNumber(modal.effective_kg[0], 4)} kg.`,
      `Effective modal mass, mode 2: ${formatNumber(modal.effective_kg[1], 4)} kg.`,
      `Sum ${formatNumber(modal.total_kg, 4)} kg. At 1000 kg on each floor the two masses together are 2000 kg, and the sum of the effective masses matches that total.`,
      `Participation factors ${formatNumber(modal.gamma[0], 4)} and ${formatNumber(modal.gamma[1], 4)}.`,
      "A complete basis of this shear building accounts for the whole mass. Truncation does not.",
    ]);
  } else if (lab === "combination") {
    const ratio = numberValue("#ratio", 1.05);
    const zeta = numberValue("#zeta", ZETA);
    const peaks = [1, 1];
    const rho = correlation(1, ratio, zeta);
    const combined = cqc(peaks, [1, ratio], zeta);
    drawSeries([srss(peaks), combined, 2]);
    say([
      "Two modal peaks of 1, in the same response unit. SRSS does not depend on frequency.",
      `Frequency ratio ${formatNumber(ratio, 3)}. Equal damping ratio ${formatNumber(zeta, 3)}.`,
      `SRSS ${formatNumber(srss(peaks), 4)}. CQC ${formatNumber(combined, 4)}. Correlation ${formatNumber(rho, 4)}.`,
      "When the ratio is 1, the correlation is 1 and CQC returns the absolute sum.",
      "These rules combine modal peaks. They do not combine steps of a nonlinear time history.",
    ]);
  } else if (lab === "rayleigh") {
    const zeta = numberValue("#zeta", ZETA);
    const omegas = shearFrequencies();
    const coefficients = rayleighCoefficients(zeta, omegas[0], omegas[1]);
    const probe = numberValue("#omega", Math.sqrt(omegas[0] * omegas[1]));
    const values = [];
    for (let index = 0; index <= 80; index += 1) {
      const omega = omegas[0] * 0.5 + (omegas[1] * 1.5 - omegas[0] * 0.5) * index / 80;
      values.push(rayleighRatio(omega, coefficients.alpha, coefficients.beta));
    }
    drawSeries(values);
    say([
      `Anchors ${formatNumber(omegas[0], 4)} and ${formatNumber(omegas[1], 4)} rad/s, both set to damping ratio ${formatNumber(zeta, 3)}.`,
      `Mass coefficient alpha ${formatNumber(coefficients.alpha, 6)} per second. Stiffness coefficient beta ${formatNumber(coefficients.beta, 6)} s.`,
      `At ${formatNumber(probe, 4)} rad/s the damping ratio is ${formatNumber(rayleighRatio(probe, coefficients.alpha, coefficients.beta), 4)}.`,
      "Hitting 5 percent at two frequencies does not put 5 percent at every other frequency, and it does not survive an arbitrary stiffness update.",
    ]);
  } else if (lab === "newmark") {
    const steps = Math.max(2, Math.round(numberValue("#steps", 20)));
    const result = newmarkStepHistory(steps);
    const period = naturalPeriod();
    const dt = (period / 2) / steps;
    const history = newmark(MASS_KG, STIFFNESS_N_PER_M, () => FORCE_N, dt, steps);
    const exact = samplesOf((time) => exactStep(time), steps, period / 2);
    clearPlot();
    axes();
    const scale = 0.0022;
    const numerical = history.displacement.map((value, index) => [48 + 560 * index / steps, 150 - (value / scale) * 110]);
    const closed = exact.map((value, index) => [48 + 560 * index / steps, 150 - (value / scale) * 110]);
    plot.append(polyline(numerical, "#22d3ee"));
    plot.append(polyline(closed, "#d6a25e"));
    say([
      "Cyan is average-acceleration Newmark. Sand is (F/k) (1 - cos omega t).",
      `Steps over half a period: ${steps}. Time step ${formatNumber(dt, 6)} s.`,
      `Numerical ${formatNumber(result.displacement_m, 8)} m. Exact ${formatNumber(result.exact_m, 8)} m.`,
      `Absolute error ${formatNumber(Math.abs(result.displacement_m - result.exact_m), 8)} m.`,
      "Gamma is 1/2 and beta is 1/4. Unconditional stability is a linear statement. This force is constant and the spring is linear.",
    ]);
  } else if (lab === "hysteresis") {
    const peak = numberValue("#peak", 0.02);
    const steps = 40;
    const samples = [];
    for (let index = 0; index <= steps; index += 1) samples.push(peak * index / steps);
    for (let index = 1; index <= steps; index += 1) samples.push(peak * (1 - 2 * index / steps));
    for (let index = 1; index <= steps; index += 1) samples.push(-peak * index / steps);
    const forces = bilinearHistory(samples, STIFFNESS_N_PER_M, YIELD_FORCE_N, 0);
    clearPlot();
    axes();
    const points = samples.map((displacement, index) => [320 + displacement / Math.max(peak, 1e-6) * 200, 160 - forces[index] / YIELD_FORCE_N * 80]);
    plot.append(polyline(points, "#22d3ee"));
    say([
      "Elastic-perfectly plastic spring. Yield force 5000 N. Stiffness 1e6 N/m. Hardening ratio 0.",
      `Imposed peak ${formatNumber(peak, 4)} m. Yield displacement 0.005 m.`,
      `Analytical residual displacement after unload from 0.02 m to zero force: ${formatNumber(residualDisplacement(0.02), 4)} m.`,
      "A force of 8000 N has no equilibrium on this spring. The analysis is refused. No displacement is substituted.",
      "This spring is not a NiTi return map and not an OpenSees SelfCentering material.",
    ]);
  } else if (lab === "timestep") {
    const steps = Math.max(4, Math.round(numberValue("#steps", 20)));
    const counts = [4, 10, 20, 40, 80];
    const errors = counts.map((count) => {
      const result = newmarkStepHistory(count);
      return Math.abs(result.displacement_m - result.exact_m);
    });
    const chosen = newmarkStepHistory(steps);
    const chosenError = Math.abs(chosen.displacement_m - chosen.exact_m);
    drawSeries(errors.map((value) => Math.log10(value)));
    say([
      "Vertical values are log10 of the absolute displacement error at half a period, for 4, 10, 20, 40 and 80 steps.",
      errors.map((value, index) => `${counts[index]} steps: ${formatNumber(value, 8)} m`).join("\n"),
      `At ${steps} steps the absolute error is ${formatNumber(chosenError, 8)} m. Numerical ${formatNumber(chosen.displacement_m, 8)} m. Exact ${formatNumber(chosen.exact_m, 8)} m.`,
      "The error falls as the step is refined for this smooth force. That is not a proof for a nonsmooth yield event.",
    ]);
  } else if (lab === "opensees") {
    const mass = numberValue("#mass", MASS_KG);
    const stiffness = numberValue("#stiffness", STIFFNESS_N_PER_M);
    const period = naturalPeriod(stiffness, mass);
    const width = Math.min(520, period * 900);
    clearPlot();
    plot.append(node("text", { x: 56, y: 80, fill: "#ecebe8", "font-size": "16" }, "This page does not run OpenSeesPy."));
    plot.append(node("text", { x: 56, y: 120, fill: "#9aa3ab", "font-size": "14" }, "The script is python/solvers/opensees_models.py."));
    plot.append(node("text", { x: 56, y: 160, fill: "#22d3ee", "font-size": "14" }, `Analytical period ${formatNumber(period, 6)} s.`));
    plot.append(node("line", { x1: 56, y1: 220, x2: 56 + width, y2: 220, stroke: "#22d3ee", "stroke-width": "8" }));
    say([
      "This page does not run OpenSeesPy. The period is the analytical check the script is meant to match.",
      `Mass ${formatNumber(mass, 1)} kg. Stiffness ${formatNumber(stiffness, 1)} N/m.`,
      `Period ${formatNumber(period, 6)} s. At 1000 kg and 1000000 N/m the period is ${formatNumber(naturalPeriod(), 6)} s.`,
      "The cyan bar is that period, not a displacement from OpenSees.",
      "Run python/solvers/opensees_models.py where OpenSeesPy is installed. If the import fails, report the absence and do not invent a displacement.",
    ]);
  } else if (lab === "diaphragm") {
    const diaphragm = numberValue("#kd", 5e4);
    const solved = flexibleDiaphragm(DIAPHRAGM_KA, DIAPHRAGM_KB, diaphragm, DIAPHRAGM_FORCE_N);
    const locked = rigidDiaphragm();
    drawSeries([solved.u_a_m, locked, solved.u_b_m]);
    say([
      `Diaphragm stiffness ${formatNumber(diaphragm, 1)} N/m. Frame stiffnesses ${DIAPHRAGM_KA} and ${DIAPHRAGM_KB} N/m.`,
      `Flexible displacements ${formatNumber(solved.u_a_m, 6)} m and ${formatNumber(solved.u_b_m, 6)} m.`,
      `Rigid equal-displacement value ${formatNumber(locked, 6)} m.`,
      "At 5e4 N/m the hand values are 1.12 mm and 3.52 mm, against a rigid 1.60 mm.",
      "An easier rigid constraint is not automatically an adequate model. This two-spring example is not the 605-analysis diaphragm study.",
    ]);
  }
}

function dampingCoefficientSafe() {
  return ZETA * 2 * Math.sqrt(STIFFNESS_N_PER_M * MASS_KG);
}

document.querySelectorAll("input, select").forEach((field) => {
  field.addEventListener("input", render);
  field.addEventListener("change", render);
});
render();

if (typeof document !== "undefined") mountLaboratory(document);
