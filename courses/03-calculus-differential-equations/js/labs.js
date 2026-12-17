/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 03. These functions are JavaScript.
   They do not run Python. Exact curves and numerical curves are drawn apart. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  MASS_KG,
  STIFFNESS_N_PER_M,
  X0_M,
  centralDifference,
  dampingRatio,
  dampedFrequency,
  energy,
  eulerStep,
  formatNumber,
  forwardDifference,
  freeResponse,
  heunStep,
  integrate,
  motion,
  motionVelocity,
  naturalFrequency,
  oscillatorDeriv,
  partialBreadth,
  partialDepth,
  riemann,
  rk4Step,
  scalarEuler,
  scalarExact,
  secondMoment,
  simpson,
  springWork,
  steadyAmplitude,
  trapezoid,
  undampedPeriodError,
} from "./maths.js";

const NS = "http://www.w3.org/2000/svg";
const W = 640;
const H = 280;
const PAD = 36;
const INK = "#ecebe8";
const CYAN = "#22d3ee";
const SAND = "#c6b59a";
const GREY = "#9aa3ab";
const RULE = "#222225";

function el(name, attrs) {
  const node = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, String(value));
  return node;
}

function read(id) {
  const node = document.querySelector(id);
  const value = Number(node.value);
  if (!Number.isFinite(value)) throw new Error("A control is not a finite number.");
  return value;
}

function say(text) {
  const node = document.querySelector("#readout");
  if (node) node.textContent = text;
}

function clear(svg) {
  while (svg.firstChild) svg.removeChild(svg.firstChild);
}

function sx(x, x0, x1) {
  return PAD + ((x - x0) / (x1 - x0)) * (W - 2 * PAD);
}

function sy(y, y0, y1) {
  return H - PAD - ((y - y0) / (y1 - y0)) * (H - 2 * PAD);
}

function axes(svg, x0, x1, y0, y1, xLabel, yLabel) {
  svg.append(el("line", { x1: sx(x0, x0, x1), y1: PAD, x2: sx(x0, x0, x1), y2: H - PAD, stroke: RULE }));
  const yZero = Math.min(y1, Math.max(y0, 0));
  svg.append(el("line", { x1: PAD, y1: sy(yZero, y0, y1), x2: W - PAD, y2: sy(yZero, y0, y1), stroke: RULE }));
  svg.append(el("text", { x: W - PAD, y: H - 8, fill: GREY, "font-size": 12, "text-anchor": "end" }));
  svg.lastChild.textContent = xLabel;
  svg.append(el("text", { x: 8, y: 16, fill: GREY, "font-size": 12 }));
  svg.lastChild.textContent = yLabel;
}

function curve(svg, samples, x0, x1, y0, y1, stroke) {
  const d = samples
    .map((point, index) => {
      const cmd = index === 0 ? "M" : "L";
      return `${cmd}${sx(point[0], x0, x1).toFixed(2)},${sy(point[1], y0, y1).toFixed(2)}`;
    })
    .join(" ");
  svg.append(el("path", { d, fill: "none", stroke, "stroke-width": 2 }));
}

function sample(f, a, b, n) {
  const rows = [];
  for (let i = 0; i <= n; i += 1) {
    const x = a + ((b - a) * i) / n;
    rows.push([x, f(x)]);
  }
  return rows;
}

function span(rows) {
  let lo = Infinity;
  let hi = -Infinity;
  for (const row of rows) {
    lo = Math.min(lo, row[1]);
    hi = Math.max(hi, row[1]);
  }
  if (hi - lo < 1e-12) {
    lo -= 1;
    hi += 1;
  }
  const pad = 0.08 * (hi - lo);
  return [lo - pad, hi + pad];
}

function bootFunctions() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const which = document.querySelector("#which").value;
    const k = read("#k");
    let f;
    let a;
    let b;
    let label;
    let formula;
    if (which === "spring") {
      f = (x) => k * x;
      a = 0;
      b = 0.05;
      label = "force, N";
      formula = `Exact: F(x) = ${formatNumber(k, 1)} x. At x = 0.02 m, F = ${formatNumber(f(0.02), 3)} N. This is the analytical line, not a fit.`;
    } else if (which === "motion") {
      f = motion;
      a = 0;
      b = 4;
      label = "displacement, m";
      formula = `Exact: s(t) = t^2 + 3 t. s(2) = ${formatNumber(motion(2), 3)} m. v(2) = ${formatNumber(motionVelocity(2), 3)} m/s.`;
    } else {
      const modulus = 200e9;
      const length = 2.4;
      f = (strain) => modulus * strain;
      a = 0;
      b = 0.002;
      label = "stress, Pa";
      formula = `Exact: sigma = E epsilon, E = 200 GPa, for a bar of length ${length} m. At epsilon = 0.001, sigma = ${formatNumber(f(0.001) / 1e6, 1)} MPa. The linear law is the model, not a measured curve.`;
    }
    const rows = sample(f, a, b, 80);
    const [y0, y1] = span(rows);
    clear(svg);
    axes(svg, a, b, y0, y1, which === "motion" ? "t, s" : "x", label);
    curve(svg, rows, a, b, y0, y1, INK);
    say(formula);
  };
  document.querySelector("#which").addEventListener("change", draw);
  document.querySelector("#k").addEventListener("input", draw);
  draw();
}

function bootTangent() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const t0 = read("#t0");
    const h = read("#h");
    const rows = sample(motion, 0, 4, 120);
    const [y0, y1] = span(rows);
    clear(svg);
    axes(svg, 0, 4, y0, y1, "t, s", "s, m");
    curve(svg, rows, 0, 4, y0, y1, INK);
    const s0 = motion(t0);
    const s1 = motion(t0 + h);
    const average = (s1 - s0) / h;
    const exact = motionVelocity(t0);
    curve(svg, [[t0, s0], [t0 + h, s1]], 0, 4, y0, y1, SAND);
    curve(svg, [[t0 - 0.6, s0 - exact * 0.6], [t0 + 0.6, s0 + exact * 0.6]], 0, 4, y0, y1, CYAN);
    say(
      `Exact derivative at t = ${formatNumber(t0, 3)} s is ${formatNumber(exact, 6)} m/s. Forward quotient with h = ${formatNumber(h, 4)} s is ${formatNumber(average, 6)} m/s. The sand line is the secant. The cyan line is the tangent from the derivative, not from the picture.`,
    );
  };
  document.querySelector("#t0").addEventListener("input", draw);
  document.querySelector("#h").addEventListener("input", draw);
  draw();
}

function bootNumdiff() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const h = read("#h");
    const rows = [];
    const steps = [0.5, 0.2, 0.1, 0.05, 0.02, 0.01, 0.001, 0.0001];
    for (const step of steps) {
      const forward = Math.abs(forwardDifference(motion, 1, step) - motionVelocity(1));
      const central = Math.abs(centralDifference(motion, 1, step) - motionVelocity(1));
      rows.push([step, forward, central]);
    }
    clear(svg);
    const x0 = 0.00008;
    const x1 = 0.6;
    const y0 = 1e-16;
    const y1 = 1;
    axes(svg, Math.log10(x0), Math.log10(x1), Math.log10(y0), Math.log10(y1), "log10 h", "log10 |error|");
    const forwardRows = rows.map((row) => [Math.log10(row[0]), Math.log10(Math.max(row[1], 1e-16))]);
    const centralRows = rows.map((row) => [Math.log10(row[0]), Math.log10(Math.max(row[2], 1e-16))]);
    curve(svg, forwardRows, Math.log10(x0), Math.log10(x1), Math.log10(y0), Math.log10(y1), SAND);
    curve(svg, centralRows, Math.log10(x0), Math.log10(x1), Math.log10(y0), Math.log10(y1), CYAN);
    const fwd = forwardDifference(motion, 1, h);
    const cen = centralDifference(motion, 1, h);
    const exact = motionVelocity(1);
    say(
      `At t = 1 s the exact derivative is ${formatNumber(exact, 6)} m/s. Forward error at h = ${formatNumber(h, 4)} is ${formatNumber(Math.abs(fwd - exact), 6)} m/s. Central error is ${formatNumber(Math.abs(cen - exact), 8)} m/s. For s(t) = t^2 + 3t the central rule is exact apart from roundoff. Sand is the forward error. Cyan is the central error. Both axes are logarithms of the calculated errors.`,
    );
  };
  document.querySelector("#h").addEventListener("input", draw);
  draw();
}

function bootRiemann() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const n = Math.max(1, Math.round(read("#n")));
    const rule = document.querySelector("#rule").value;
    const which = document.querySelector("#which").value;
    const f = which === "work" ? (x) => 200 * x : (x) => x * x;
    const a = 0;
    const b = which === "work" ? X0_M : 1;
    const exact = which === "work" ? springWork(X0_M) : 1 / 3;
    const rows = sample(f, a, b, 80);
    const [y0, y1] = span([[0, 0], ...rows]);
    clear(svg);
    axes(svg, a, b, y0, y1, which === "work" ? "x, m" : "t", which === "work" ? "F, N" : "t^2");
    const width = (b - a) / n;
    for (let i = 0; i < n; i += 1) {
      const left = a + i * width;
      const sampleAt = rule === "left" ? left : rule === "right" ? left + width : left + 0.5 * width;
      const height = f(sampleAt);
      const x = sx(left, a, b);
      const y = sy(height, y0, y1);
      const base = sy(0, y0, y1);
      svg.append(el("rect", {
        x,
        y: Math.min(y, base),
        width: Math.max(sx(left + width, a, b) - x, 0.5),
        height: Math.abs(base - y),
        fill: "none",
        stroke: SAND,
      }));
    }
    curve(svg, rows, a, b, y0, y1, INK);
    const sum = riemann(f, a, b, n, rule);
    const trap = trapezoid(f, a, b, n);
    const simp = n % 2 === 0 ? simpson(f, a, b, n) : NaN;
    const simpText = Number.isFinite(simp) ? formatNumber(simp, 8) : "needs an even panel count";
    say(
      `${rule} Riemann sum, ${n} panels: ${formatNumber(sum, 8)}. Exact integral: ${formatNumber(exact, 8)}. Trapezoidal sum: ${formatNumber(trap, 8)}. Simpson: ${simpText}. The ink curve is the integrand. The sand rectangles are the numerical sum.`,
    );
  };
  for (const id of ["#n", "#rule", "#which"]) document.querySelector(id).addEventListener("input", draw);
  document.querySelector("#rule").addEventListener("change", draw);
  document.querySelector("#which").addEventListener("change", draw);
  draw();
}

function bootGradient() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const b = read("#b");
    const h = read("#h");
    const angle = (read("#angle") * Math.PI) / 180;
    const iValue = secondMoment(b, h);
    const gb = partialBreadth(h);
    const gh = partialDepth(b, h);
    const directional = gb * Math.cos(angle) + gh * Math.sin(angle);
    clear(svg);
    axes(svg, 0, 0.5, 0, 0.8, "breadth b, m", "depth h, m");
    const grid = [];
    for (let ib = 0; ib < 5; ib += 1) {
      for (let ih = 0; ih < 5; ih += 1) {
        const bb = 0.08 + ib * 0.08;
        const hh = 0.15 + ih * 0.12;
        const g1 = partialBreadth(hh);
        const g2 = partialDepth(bb, hh);
        const scale = 0.015 / Math.hypot(g1, g2);
        grid.push([bb, hh, g1 * scale, g2 * scale]);
      }
    }
    for (const [bb, hh, db, dh] of grid) {
      curve(svg, [[bb, hh], [bb + db, hh + dh]], 0, 0.5, 0, 0.8, GREY);
    }
    const scale = 0.04 / Math.hypot(gb, gh);
    curve(svg, [[b, h], [b + gb * scale, h + gh * scale]], 0, 0.5, 0, 0.8, CYAN);
    svg.append(el("circle", { cx: sx(b, 0, 0.5), cy: sy(h, 0, 0.8), r: 4, fill: CYAN }));
    say(
      `I = b h^3 / 12 = ${formatNumber(iValue, 6)} m^4 at b = ${formatNumber(b, 3)} m, h = ${formatNumber(h, 3)} m. Partial with respect to b, holding h fixed, is ${formatNumber(gb, 6)} m^3. Partial with respect to h, holding b fixed, is ${formatNumber(gh, 6)} m^3. Directional derivative at ${formatNumber(read("#angle"), 1)} degrees is ${formatNumber(directional, 6)} m^3. Grey arrows are gradients on a grid. The cyan arrow is the gradient at the selected section. Arrow length is scaled for the picture. The readout is the unscaled derivative.`,
    );
  };
  for (const id of ["#b", "#h", "#angle"]) document.querySelector(id).addEventListener("input", draw);
  draw();
}

function bootFirst() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const h = read("#h");
    const x0 = read("#x0");
    const t1 = 1;
    const exactRows = sample((t) => scalarExact(t, x0, 2), 0, t1, 80);
    const n = Math.max(1, Math.round(t1 / h));
    const dt = t1 / n;
    const eulerRows = [[0, x0]];
    let x = x0;
    for (let i = 0; i < n; i += 1) {
      x = scalarEuler(x, 2, dt, 1);
      eulerRows.push([(i + 1) * dt, x]);
    }
    const field = [];
    for (let i = 0; i <= 8; i += 1) {
      for (let j = 0; j <= 6; j += 1) {
        const t = (t1 * i) / 8;
        const y = (0.04 * j) / 6;
        const slope = -2 * y;
        const scale = 0.04;
        const norm = Math.hypot(1, slope);
        field.push([t, y, scale / norm, (scale * slope) / norm]);
      }
    }
    const [y0, y1] = span([...exactRows, ...eulerRows, [0, 0]]);
    clear(svg);
    axes(svg, 0, t1, y0, y1, "t, s", "x");
    for (const [t, y, dtick, dy] of field) {
      curve(svg, [[t, y], [t + dtick, y + dy]], 0, t1, y0, y1, RULE);
    }
    curve(svg, exactRows, 0, t1, y0, y1, INK);
    curve(svg, eulerRows, 0, t1, y0, y1, CYAN);
    const tend = n * dt;
    say(
      `Equation x' = -2 x. Exact x(${formatNumber(tend, 3)}) = ${formatNumber(scalarExact(tend, x0, 2), 6)}. Euler with ${n} steps of ${formatNumber(dt, 4)} s gives ${formatNumber(eulerRows[eulerRows.length - 1][1], 6)}. Ink is the analytical solution. Cyan is Euler. Grey ticks are the slope field from the differential equation.`,
    );
  };
  document.querySelector("#h").addEventListener("input", draw);
  document.querySelector("#x0").addEventListener("input", draw);
  draw();
}

function responseRows(mass, damping, stiffness, quantity, t1) {
  const rows = [];
  const steps = 240;
  for (let i = 0; i <= steps; i += 1) {
    const t = (t1 * i) / steps;
    const state = freeResponse(t, mass, damping, stiffness, X0_M, 0);
    const value = quantity === "v" ? state.v : quantity === "a" ? state.a : state.x;
    rows.push([t, value]);
  }
  return rows;
}

function bootOscillator() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const mass = read("#mass");
    const stiffness = read("#stiff");
    const damping = read("#damp");
    const quantity = document.querySelector("#quantity").value;
    const wn = naturalFrequency(stiffness, mass);
    const zeta = dampingRatio(damping, stiffness, mass);
    const t1 = Math.min(4, (6 * Math.PI) / wn);
    const rows = responseRows(mass, damping, stiffness, quantity, t1);
    const [y0, y1] = span(rows);
    clear(svg);
    const unit = quantity === "v" ? "m/s" : quantity === "a" ? "m/s2" : "m";
    axes(svg, 0, t1, y0, y1, "t, s", unit);
    curve(svg, rows, 0, t1, y0, y1, INK);
    let wd = "not real";
    if (zeta < 1) wd = formatNumber(dampedFrequency(damping, stiffness, mass), 4);
    const at = freeResponse(0, mass, damping, stiffness, X0_M, 0);
    say(
      `Pedagogical oscillator, not a building. m = ${formatNumber(mass, 3)} kg, k = ${formatNumber(stiffness, 1)} N/m, c = ${formatNumber(damping, 3)} N s/m. omega_n = ${formatNumber(wn, 4)} rad/s. zeta = ${formatNumber(zeta, 4)}. omega_d = ${wd} rad/s. The ink curve is the analytical ${quantity === "x" ? "displacement" : quantity === "v" ? "velocity" : "acceleration"}. At t = 0, x = ${formatNumber(at.x, 4)} m and v = ${formatNumber(at.v, 6)} m/s. Initial energy ${formatNumber(energy(X0_M, 0, mass, stiffness), 4)} J.`,
    );
  };
  for (const id of ["#mass", "#stiff", "#damp", "#quantity"]) {
    document.querySelector(id).addEventListener("input", draw);
    document.querySelector(id).addEventListener("change", draw);
  }
  draw();
}

function bootResonance() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const zeta = read("#zeta");
    const mass = MASS_KG;
    const stiffness = STIFFNESS_N_PER_M;
    const wn = naturalFrequency(stiffness, mass);
    const damping = zeta * 2 * Math.sqrt(stiffness * mass);
    const rows = [];
    for (let i = 0; i <= 180; i += 1) {
      const ratio = (3 * i) / 180;
      const omega = ratio * wn;
      if (zeta <= 0 && Math.abs(ratio - 1) < 0.02) continue;
      rows.push([ratio, steadyAmplitude(2, omega, mass, damping, stiffness) / (2 / stiffness)]);
    }
    const finite = rows.filter((row) => Number.isFinite(row[1]) && row[1] < 80);
    const [y0, y1] = span(finite);
    clear(svg);
    axes(svg, 0, 3, 0, y1, "omega / omega_n", "X / (F0/k)");
    curve(svg, finite, 0, 3, 0, y1, INK);
    const peak = steadyAmplitude(2, wn, mass, Math.max(damping, 1e-9), stiffness) / 0.01;
    say(
      `Steady magnification for F0 = 2 N on the classroom mass and stiffness. zeta = ${formatNumber(zeta, 3)}. At frequency ratio 1 the analytical magnification is ${zeta <= 0 ? "unbounded in the undamped linear model" : formatNumber(peak, 3)}. The ink curve is that closed form. It is not a time-stepping simulation. A ratio of 1 is resonance for this single-degree model. A building is not this model.`,
    );
  };
  document.querySelector("#zeta").addEventListener("input", draw);
  draw();
}

function bootIntegrators() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const n = Math.max(8, Math.round(read("#n")));
    const mass = MASS_KG;
    const stiffness = STIFFNESS_N_PER_M;
    const period = (2 * Math.PI) / naturalFrequency(stiffness, mass);
    const dt = period / n;
    const deriv = (t, y) => oscillatorDeriv(t, y, mass, 0, stiffness, () => 0);
    const exact = sample((t) => freeResponse(t, mass, 0, stiffness, X0_M, 0).x, 0, period, 200);
    const euler = integrate(eulerStep, [X0_M, 0], 0, dt, n, deriv).map((row) => [row[0], row[1]]);
    const heun = integrate(heunStep, [X0_M, 0], 0, dt, n, deriv).map((row) => [row[0], row[1]]);
    const rk = integrate(rk4Step, [X0_M, 0], 0, dt, n, deriv).map((row) => [row[0], row[1]]);
    const [y0, y1] = span([...exact, ...euler]);
    clear(svg);
    axes(svg, 0, period, y0, y1, "t, s", "x, m");
    curve(svg, exact, 0, period, y0, y1, INK);
    curve(svg, euler, 0, period, y0, y1, SAND);
    curve(svg, heun, 0, period, y0, y1, GREY);
    curve(svg, rk, 0, period, y0, y1, CYAN);
    say(
      `Undamped pedagogical oscillator, one period, ${n} steps, h = ${formatNumber(dt, 5)} s. Absolute error at the period: Euler ${formatNumber(undampedPeriodError(eulerStep, n), 6)} m, Heun ${formatNumber(undampedPeriodError(heunStep, n), 8)} m, RK4 ${formatNumber(undampedPeriodError(rk4Step, n), 8)} m. Ink is analytical. Sand is Euler. Grey is improved Euler. Cyan is RK4. A smooth sand curve can still carry the larger error.`,
    );
  };
  document.querySelector("#n").addEventListener("input", draw);
  draw();
}

function bootTimestep() {
  const svg = document.querySelector("#plot");
  const draw = () => {
    const chosen = Math.min(320, Math.max(20, Number(document.querySelector("#steps").value)));
    const counts = [20, 40, 80, 160, 320];
    const euler = counts.map((n) => [n, undampedPeriodError(eulerStep, n)]);
    const rk = counts.map((n) => [n, undampedPeriodError(rk4Step, n)]);
    const eulerNow = undampedPeriodError(eulerStep, chosen);
    const rkNow = undampedPeriodError(rk4Step, chosen);
    clear(svg);
    const x0 = Math.log10(16);
    const x1 = Math.log10(400);
    const y0 = Math.log10(1e-14);
    const y1 = Math.log10(0.1);
    axes(svg, x0, x1, y0, y1, "log10 steps", "log10 |error|, m");
    curve(svg, euler.map((row) => [Math.log10(row[0]), Math.log10(row[1])]), x0, x1, y0, y1, SAND);
    curve(svg, rk.map((row) => [Math.log10(row[0]), Math.log10(Math.max(row[1], 1e-16))]), x0, x1, y0, y1, CYAN);
    const markX = sx(Math.log10(chosen), x0, x1);
    svg.append(el("line", { x1: markX, y1: PAD, x2: markX, y2: H - PAD, stroke: INK, "stroke-width": 1 }));
    const ratioE = euler[0][1] / euler[1][1];
    const ratioR = rk[0][1] / rk[1][1];
    const lines = counts.map((n, i) => `${n} steps  Euler ${formatNumber(euler[i][1], 4)} m   RK4 ${formatNumber(rk[i][1], 4)} m`);
    say(
      `${lines.join("\n")}\nAt ${chosen} steps the Euler error is ${formatNumber(eulerNow, 6)} m and the RK4 error is ${formatNumber(rkNow, 6)} m.\nDoubling the steps from 20 to 40 multiplies the Euler error by about 1/${formatNumber(ratioE, 2)} and the RK4 error by about 1/${formatNumber(ratioR, 2)}. Order 1 predicts a factor near 2. Order 4 predicts a factor near 16. Sand is Euler. Cyan is RK4. The ink line marks the step count you set. The errors are against the analytical displacement, not against each other.`,
    );
  };
  document.querySelector("#steps").addEventListener("input", draw);
  draw();
}

const labs = {
  functions: bootFunctions,
  tangent: bootTangent,
  numdiff: bootNumdiff,
  riemann: bootRiemann,
  gradient: bootGradient,
  first: bootFirst,
  oscillator: bootOscillator,
  resonance: bootResonance,
  integrators: bootIntegrators,
  timestep: bootTimestep,
};

const start = labs[document.body.dataset.lab];
if (start) start();

if (typeof document !== "undefined") mountLaboratory(document);
