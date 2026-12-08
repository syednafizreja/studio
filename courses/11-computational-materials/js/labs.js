/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser laboratories. Every number comes from materials.js.
   These pages do not run Python, OpenSees, or CalculiX. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  dissipation,
  elasticModuli,
  flagCommit,
  flagOrigin,
  flagParams,
  formatNumber,
  helmholtz,
  loopArea,
  nitiHistory,
  nitiParams,
  nitiUpdate,
  plasticUpdate,
  principal2d,
} from "./materials.js";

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

function axes() {
  plot.append(node("line", { x1: 48, y1: 280, x2: 620, y2: 280, stroke: "#9aa3ab" }));
  plot.append(node("line", { x1: 48, y1: 28, x2: 48, y2: 280, stroke: "#9aa3ab" }));
}

function mapX(value, low, high) {
  return 48 + ((620 - 48) * (value - low)) / (high - low);
}

function mapY(value, low, high) {
  return 280 - ((280 - 28) * (value - low)) / (high - low);
}

function polyline(points, colour) {
  return node("polyline", {
    fill: "none",
    stroke: colour,
    "stroke-width": "2",
    points: points.map((pair) => pair.join(",")).join(" "),
  });
}

function label(x, y, text) {
  plot.append(node("text", { x, y, fill: "#c5ced6", "font-size": "12" }, text));
}

function stressStrain(series, colour, xLow, xHigh, yLow, yHigh) {
  const points = series.map((pair) => [mapX(pair[0], xLow, xHigh), mapY(pair[1], yLow, yHigh)]);
  plot.append(polyline(points, colour));
}

function drawStress() {
  clearPlot();
  axes();
  const force = numberValue("#force", 10000);
  const area = numberValue("#area", 200);
  const areaM2 = area * 1e-6;
  const stress = force / areaM2 / 1e6;
  const height = Math.max(20, Math.min(180, stress));
  plot.append(node("rect", { x: 280, y: 260 - height, width: 80, height, fill: "none", stroke: "#22d3ee" }));
  label(48, 24, "MPa");
  label(560, 300, "bar");
  say([
    `Force ${formatNumber(force, 4)} N`,
    `Area ${formatNumber(area, 4)} mm^2 = ${formatNumber(areaM2, 6)} m^2`,
    `Normal stress ${formatNumber(stress, 4)} MPa = ${formatNumber(stress, 4)} N/mm^2`,
    "Uniform tension on one cut. This is not a stress tensor.",
  ]);
}

function drawTensor() {
  clearPlot();
  const sx = numberValue("#sx", 80);
  const sy = numberValue("#sy", 20);
  const tau = numberValue("#tau", 30);
  const principal = principal2d(sx, sy, tau);
  const mean = 0.5 * (sx + sy);
  const radius = Math.hypot(0.5 * (sx - sy), tau);
  plot.append(node("rect", { x: 220, y: 80, width: 160, height: 160, fill: "none", stroke: "#9aa3ab" }));
  plot.append(node("line", { x1: 300, y1: 80, x2: 300, y2: 40, stroke: "#22d3ee", "stroke-width": "2" }));
  plot.append(node("line", { x1: 380, y1: 160, x2: 440, y2: 160, stroke: "#f0b429", "stroke-width": "2" }));
  label(250, 36, "sx");
  label(448, 164, "sy");
  label(48, 40, "components, MPa");
  say([
    `sigma_x ${formatNumber(sx, 4)} MPa, sigma_y ${formatNumber(sy, 4)} MPa, tau_xy ${formatNumber(tau, 4)} MPa`,
    `Mean stress ${formatNumber(mean, 4)} MPa`,
    `Mohr radius ${formatNumber(radius, 4)} MPa`,
    `Major principal ${formatNumber(principal.major, 4)} MPa`,
    `Minor principal ${formatNumber(principal.minor, 4)} MPa`,
    "The picture shows the components. The principals are the readout.",
  ]);
}

function drawElastic() {
  clearPlot();
  axes();
  const young = numberValue("#young", 200000);
  const poisson = numberValue("#poisson", 0.3);
  const strain = numberValue("#strain", 0.00025);
  const moduli = elasticModuli(young, poisson);
  const stress = young * strain;
  const samples = [];
  for (let i = 0; i <= 40; i += 1) {
    const eps = (strain * i) / 40;
    samples.push([eps, young * eps]);
  }
  stressStrain(samples, "#22d3ee", 0, Math.max(strain, 1e-6), 0, Math.max(stress, 1));
  label(48, 24, "MPa");
  label(520, 300, "strain");
  say([
    `E ${formatNumber(young, 4)} MPa, nu ${formatNumber(poisson, 4)}`,
    `Axial strain ${formatNumber(strain, 6)}`,
    `Axial stress ${formatNumber(stress, 4)} MPa`,
    `G ${formatNumber(moduli.shear, 4)} MPa`,
    `K ${formatNumber(moduli.bulk, 4)} MPa`,
    `lambda ${formatNumber(moduli.lambda, 4)} MPa`,
    "Isotropic linear elasticity. G = E / (2 (1 + nu)).",
  ]);
}

function drawEnergy() {
  clearPlot();
  axes();
  const strain = numberValue("#strain", 0.00025);
  const young = 200000;
  const stress = young * strain;
  const energy = 0.5 * stress * strain;
  plot.append(node("polygon", {
    points: `48,280 ${mapX(strain, 0, 0.001)},${mapY(stress, 0, 250)} 48,${mapY(stress, 0, 250)}`,
    fill: "#164e63",
    stroke: "#22d3ee",
  }));
  label(48, 24, "MPa");
  say([
    `Strain ${formatNumber(strain, 6)}`,
    `Stress ${formatNumber(stress, 4)} MPa at E = 200000 MPa`,
    `Stored energy ${formatNumber(energy, 6)} MJ/m^3`,
    "1 MPa of energy density is 1 MJ/m^3.",
    "Unloading this line returns the stored energy. There is no dissipation.",
  ]);
}

function drawPlastic() {
  clearPlot();
  axes();
  const strain = numberValue("#strain", 0.002);
  const young = 200000;
  const yieldStress = 250;
  const hardening = 10000;
  const plastic = plasticUpdate(strain, 0, 0, young, yieldStress, hardening);
  const elastic = young * strain;
  const samples = [];
  for (let i = 0; i <= 40; i += 1) {
    const eps = (0.004 * i) / 40;
    samples.push([eps, plasticUpdate(eps, 0, 0, young, yieldStress, hardening).stress]);
  }
  stressStrain(samples, "#22d3ee", 0, 0.004, 0, 300);
  plot.append(node("circle", {
    cx: mapX(strain, 0, 0.004),
    cy: mapY(plastic.stress, 0, 300),
    r: 4,
    fill: "#f0b429",
  }));
  label(48, 24, "MPa");
  say([
    `Imposed strain ${formatNumber(strain, 6)}`,
    `Elastic trial ${formatNumber(elastic, 4)} MPa`,
    `Returned stress ${formatNumber(plastic.stress, 4)} MPa`,
    `Plastic strain ${formatNumber(plastic.plasticStrain, 6)}`,
    `Accumulated plastic strain ${formatNumber(plastic.accumulated, 6)}`,
    `Tangent ${formatNumber(plastic.tangent, 4)} MPa`,
    "Virgin isotropic bilinear law. Not Steel02.",
  ]);
}

function drawReturn() {
  clearPlot();
  axes();
  const strain = numberValue("#strain", 0.002);
  const prior = numberValue("#prior", 0);
  const young = 200000;
  const trial = young * (strain - prior);
  const updated = plasticUpdate(strain, prior, Math.abs(prior), young, 250, 10000);
  const samples = [];
  for (let i = 0; i <= 40; i += 1) {
    const eps = -0.001 + (0.005 * i) / 40;
    samples.push([eps, plasticUpdate(eps, prior, Math.abs(prior), young, 250, 10000).stress]);
  }
  stressStrain(samples, "#22d3ee", -0.001, 0.004, -200, 300);
  label(48, 24, "MPa");
  say([
    `New strain ${formatNumber(strain, 6)}, prior plastic strain ${formatNumber(prior, 6)}`,
    `Trial stress ${formatNumber(trial, 4)} MPa with plastic strain frozen`,
    `Corrected stress ${formatNumber(updated.stress, 4)} MPa`,
    `Updated plastic strain ${formatNumber(updated.plasticStrain, 6)}`,
    `Tangent ${formatNumber(updated.tangent, 4)} MPa`,
    "This is the material step. It is not the structural Newton iteration.",
  ]);
}

function drawTangent() {
  clearPlot();
  axes();
  const strain = numberValue("#strain", 0.025);
  const zed = numberValue("#zed", 0.2);
  const step = numberValue("#step", 1e-7);
  const params = nitiParams();
  const current = nitiUpdate(strain, zed, params);
  const ahead = nitiUpdate(strain + step, zed, params).stress;
  const behind = nitiUpdate(strain - step, zed, params).stress;
  const numerical = (ahead - behind) / (2 * step);
  const relative = Math.abs((current.tangent - numerical) / numerical);
  const samples = [];
  for (let i = 0; i <= 40; i += 1) {
    const eps = strain - 0.004 + (0.008 * i) / 40;
    samples.push([eps, nitiUpdate(eps, zed, params).stress]);
  }
  stressStrain(samples, "#22d3ee", strain - 0.004, strain + 0.004, current.stress - 80, current.stress + 80);
  label(48, 24, "MPa");
  say([
    `Strain ${formatNumber(strain, 6)}, frozen z ${formatNumber(zed, 4)}`,
    `Algorithmic tangent ${formatNumber(current.tangent, 4)} MPa`,
    `Central difference ${formatNumber(numerical, 4)} MPa at step ${formatNumber(step, 4)}`,
    `Relative gap ${formatNumber(relative, 4)}`,
    "One small gap is not a proof. Change the step and the state.",
    "The update is the educational return map, not OpenSees.",
  ]);
}

function sinePath(amplitude, count) {
  const strain = [];
  for (let i = 0; i < count; i += 1) strain.push(amplitude * Math.sin((2 * Math.PI * i) / (count - 1)));
  return strain;
}

function drawHysteresis() {
  clearPlot();
  axes();
  const amplitude = numberValue("#amplitude", 0.03);
  const strain = sinePath(amplitude, 121);
  const history = nitiHistory(strain);
  const series = strain.map((value, index) => [value, history.stress[index]]);
  stressStrain(series, "#22d3ee", -amplitude, amplitude, -600, 600);
  const area = loopArea(strain, history.stress);
  label(48, 24, "MPa");
  say([
    `Amplitude ${formatNumber(amplitude, 4)}`,
    `Points ${strain.length}`,
    `Final z ${formatNumber(history.fraction[history.fraction.length - 1], 6)}`,
    `Loop area ${formatNumber(area, 6)} MJ/m^3`,
    "The area is net mechanical work. It equals dissipation only if the free energy returns.",
    "Generated path. Not a laboratory record.",
  ]);
}

function drawTransformation() {
  clearPlot();
  axes();
  const strain = numberValue("#strain", 0.02);
  const count = 81;
  const path = [];
  const series = [];
  for (let i = 0; i < count; i += 1) path.push((strain * i) / (count - 1));
  const history = nitiHistory(path);
  for (let i = 0; i < count; i += 1) series.push([path[i], history.fraction[i]]);
  stressStrain(series, "#f0b429", 0, Math.max(strain, 0.01), -0.05, 1.05);
  const end = nitiUpdate(strain, 0);
  label(48, 24, "z");
  label(500, 300, "strain");
  say([
    `Strain ${formatNumber(strain, 6)} from z = 0`,
    `Stress ${formatNumber(end.stress, 4)} MPa`,
    `Signed fraction z ${formatNumber(end.z, 6)}`,
    `Tangent ${formatNumber(end.tangent, 4)} MPa`,
    "Forward transformation starts only when the trial stress is strictly above 380 MPa.",
    "z is not a temperature.",
  ]);
}

function drawSuperelastic() {
  clearPlot();
  axes();
  const strain = numberValue("#strain", 0.02);
  const params = nitiParams();
  const flag = flagParams();
  const map = nitiUpdate(strain, 0, params);
  const direct = flagCommit(strain, flagOrigin(flag), flag);
  let state = flagOrigin(flag);
  const samples = [];
  const steps = 40;
  for (let i = 0; i <= steps; i += 1) {
    const eps = (strain * i) / steps;
    state = flagCommit(eps, state, flag);
    const material = nitiUpdate(eps, 0, params);
    samples.push([eps, material.stress, state.stress]);
  }
  stressStrain(samples.map((row) => [row[0], row[1]]), "#22d3ee", 0, Math.max(strain, 0.01), 0, 900);
  stressStrain(samples.map((row) => [row[0], row[2]]), "#f0b429", 0, Math.max(strain, 0.01), 0, 900);
  const gap = direct.stress - map.stress;
  label(48, 24, "MPa");
  say([
    `Strain ${formatNumber(strain, 6)}`,
    `Return map stress ${formatNumber(map.stress, 4)} MPa, z ${formatNumber(map.z, 6)}, tangent ${formatNumber(map.tangent, 4)} MPa`,
    `Flag stress ${formatNumber(direct.stress, 4)} MPa, tangent ${formatNumber(direct.tangent, 4)} MPa`,
    `Stress gap ${formatNumber(gap, 6)} MPa`,
    `Bearing strain ${formatNumber(flag.epsBear, 4)}. Completion strain from z = 0 is 0.07125.`,
    "Agreement below bearing is copied parameters, not a shared code path.",
  ]);
}

function drawEnergyPotential() {
  clearPlot();
  axes();
  const strain = numberValue("#strain", 0.02);
  const zed = numberValue("#zed", 0.17);
  const params = nitiParams();
  const total = helmholtz(strain, zed, params);
  const elastic = 0.5 * params.E * (strain - params.epsL * zed) ** 2;
  const chemical = total - elastic;
  const stress = params.E * (strain - params.epsL * zed);
  const bars = [elastic, chemical];
  bars.forEach((value, index) => {
    const height = Math.max(0, mapY(0, 0, 12) - mapY(value, 0, 12));
    plot.append(node("rect", {
      x: 160 + index * 140,
      y: mapY(value, 0, 12),
      width: 80,
      height,
      fill: index === 0 ? "#164e63" : "#3f3f46",
      stroke: "#22d3ee",
    }));
  });
  label(160, 300, "elastic");
  label(300, 300, "transformation");
  say([
    `Strain ${formatNumber(strain, 6)}, z ${formatNumber(zed, 4)}`,
    `Elastic part ${formatNumber(elastic, 6)} MJ/m^3`,
    `Transformation part ${formatNumber(chemical, 6)} MJ/m^3`,
    `Helmholtz free energy ${formatNumber(total, 6)} MJ/m^3`,
    `Stress at fixed z ${formatNumber(stress, 4)} MPa`,
    "Temperature is absent. This is not a thermo-mechanical potential.",
  ]);
}

function drawDissipation() {
  clearPlot();
  axes();
  const steps = Math.round(numberValue("#steps", 1));
  const target = 0.02;
  const params = nitiParams();
  let strain = 0;
  let zed = 0;
  let stress = 0;
  let minimum = 0;
  const series = [];
  for (let i = 1; i <= steps; i += 1) {
    const next = (target * i) / steps;
    const updated = nitiUpdate(next, zed, params);
    const value = dissipation(strain, next, zed, updated.z, stress, updated.stress, params);
    minimum = Math.min(minimum, value);
    series.push([next, value]);
    strain = next;
    zed = updated.z;
    stress = updated.stress;
  }
  const low = Math.min(...series.map((pair) => pair[1]), -0.1);
  const high = Math.max(...series.map((pair) => pair[1]), 0.1);
  stressStrain(series, "#22d3ee", 0, target, low, high);
  label(48, 24, "MJ/m^3");
  say([
    `Steps from 0 to 0.02: ${steps}`,
    `Final stress ${formatNumber(stress, 4)} MPa, final z ${formatNumber(zed, 6)}`,
    `Minimum step dissipation ${formatNumber(minimum, 6)} MJ/m^3`,
    "Trapezoidal work minus the free-energy change.",
    "A negative coarse step is a quadrature failure. A fine nonnegative check is still not experimental validation.",
  ]);
}

function drawIdentification() {
  clearPlot();
  axes();
  const noise = numberValue("#noise", 0);
  const strain = [0.0002, 0.0004, 0.0006, 0.0008];
  const pattern = [0.4, -0.8, 0.6, -0.9];
  const young = 200000;
  const observed = strain.map((value, index) => young * value + noise * pattern[index]);
  let top = 0;
  let bottom = 0;
  observed.forEach((stress, index) => {
    top += stress * strain[index];
    bottom += strain[index] ** 2;
  });
  const recovered = top / bottom;
  const samples = strain.map((value, index) => [value, observed[index]]);
  stressStrain(samples, "#f0b429", 0, 0.001, 0, 200);
  stressStrain(strain.map((value) => [value, recovered * value]), "#22d3ee", 0, 0.001, 0, 200);
  label(48, 24, "MPa");
  say([
    "Four synthetic points. The truth is 200000 MPa.",
    `Noise scale ${formatNumber(noise, 4)} MPa`,
    `Recovered modulus ${formatNumber(recovered, 4)} MPa`,
    `Error ${formatNumber(recovered - young, 4)} MPa`,
    "Least squares on a line. Not the research smooth fit, and not an experiment.",
  ]);
}

function drawStructural() {
  clearPlot();
  axes();
  const displacement = numberValue("#displacement", 0.02);
  const length = 1;
  const area = 100;
  const strain = displacement / length;
  const elastic = 40000 * strain * area;
  const plastic = plasticUpdate(strain, 0, 0, 40000, 250, 2000);
  const bilinear = plastic.stress * area;
  const material = nitiUpdate(strain, 0);
  const superelastic = material.stress * area;
  const names = ["elastic", "superelastic", "bilinear"];
  const forces = [elastic, superelastic, bilinear];
  forces.forEach((force, index) => {
    const height = Math.max(0, (220 * force) / 90000);
    plot.append(node("rect", {
      x: 120 + index * 140,
      y: 260 - height,
      width: 70,
      height,
      fill: "none",
      stroke: "#22d3ee",
    }));
    label(120 + index * 140, 300, names[index]);
  });
  say([
    `Imposed displacement ${formatNumber(displacement, 4)} m on a 1 m spring`,
    `Strain ${formatNumber(strain, 6)}`,
    `Elastic force ${formatNumber(elastic, 4)} N`,
    `Superelastic force ${formatNumber(superelastic, 4)} N, z ${formatNumber(material.z, 6)}`,
    `Bilinear force ${formatNumber(bilinear, 4)} N`,
    "Area 100 mm^2. Same displacement. Not the diagrid study.",
  ]);
}

const drawers = {
  stress: drawStress,
  tensor: drawTensor,
  elastic: drawElastic,
  energy: drawEnergy,
  plastic: drawPlastic,
  "return-map": drawReturn,
  tangent: drawTangent,
  hysteresis: drawHysteresis,
  transformation: drawTransformation,
  superelastic: drawSuperelastic,
  "free-energy": drawEnergyPotential,
  dissipation: drawDissipation,
  identification: drawIdentification,
  structural: drawStructural,
};

function draw() {
  const painter = drawers[lab];
  if (!painter) {
    say([`No laboratory named ${lab}.`]);
    return;
  }
  painter();
}

document.querySelectorAll("input").forEach((field) => {
  field.addEventListener("input", draw);
});
draw();

if (typeof document !== "undefined") mountLaboratory(document);
