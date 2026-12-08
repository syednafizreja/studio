/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser laboratories. Every number comes from shell.js.
   These pages do not run Python or CalculiX. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  E_PA,
  NU,
  RADIUS_M,
  RISE_M,
  VESSEL_RADIUS_M,
  beamTip,
  beamTipTrapezoid,
  bendingStiffness,
  classroomCable,
  classroomTripod,
  convergeDrop,
  cylinderCurvature,
  cylinderFundamental,
  cylinderMembrane,
  cylinderNormal,
  cylinderPoint,
  edgeZoneM,
  formatNumber,
  gridCounts,
  loadAt,
  membraneStiffness,
  newtonStep,
  peakLoad,
  plateNcr,
  residual,
  sphereCurvature,
  zoellyPressure,
} from "./shell.js";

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
  plot.append(node("line", { x1: 48, y1: 28, x2: 48, y2: 280, stroke: "#9aa3ab" }));
}

function mapX(value, low, high) {
  return 48 + (620 - 48) * (value - low) / (high - low);
}

function mapY(value, low, high) {
  return 280 - (280 - 28) * (value - low) / (high - low);
}

function curvature() {
  const radius = numberValue("#radius", RADIUS_M);
  const curve = cylinderCurvature(radius);
  const sphere = sphereCurvature(radius);
  clearPlot();
  axes();
  const pts = [];
  for (let i = 0; i <= 40; i += 1) {
    const phi = -1 + (2 * i) / 40;
    const y = 320 + 180 * Math.sin(phi);
    const z = 160 - 120 * Math.cos(phi) * (4 / radius);
    pts.push([y, z]);
  }
  plot.append(polyline(pts, "#22d3ee"));
  plot.append(node("text", { x: 60, y: 48, fill: "#22d3ee" }, "cylinder section, not to a fixed scale"));
  say([
    `radius ${formatNumber(radius, 3)} m`,
    `cylinder kappa_1 ${formatNumber(curve.kappa_1_1_per_m, 4)} 1/m`,
    `cylinder kappa_2 ${formatNumber(curve.kappa_2_1_per_m, 4)} 1/m`,
    `Gaussian K ${formatNumber(curve.gaussian_1_per_m2, 4)} 1/m^2`,
    `mean H ${formatNumber(curve.mean_1_per_m, 4)} 1/m`,
    `sphere K ${formatNumber(sphere.gaussian_1_per_m2, 4)} 1/m^2`,
    `sphere H ${formatNumber(sphere.mean_1_per_m, 4)} 1/m`,
    "The normal points to the convex side, so the hoop curvature is negative.",
    "This is a parametric section. It is not a form-found network.",
  ]);
}

function membraneBending() {
  const thickness = numberValue("#thickness", 0.01);
  const d = bendingStiffness(E_PA, thickness, NU);
  const c = membraneStiffness(E_PA, thickness, NU);
  const zone = edgeZoneM(RADIUS_M, thickness);
  clearPlot();
  axes();
  const samples = [0.004, 0.008, 0.012, 0.016, 0.02];
  samples.forEach((t, index) => {
    const height = Math.log10(bendingStiffness(E_PA, t, NU));
    const x = 80 + index * 100;
    const y = mapY(height, 2, 6);
    plot.append(node("rect", { x, y, width: 36, height: 280 - y, fill: "#22d3ee" }));
    plot.append(node("text", { x, y: 296, fill: "#9aa3ab" }, `${t * 1000}`));
  });
  say([
    `thickness ${formatNumber(thickness, 4)} m`,
    `bending stiffness D ${formatNumber(d, 4)} N m`,
    `membrane stiffness C ${formatNumber(c, 4)} N/m`,
    `D/C ${formatNumber(d / c, 4)} m^2`,
    `edge length scale sqrt(R t) ${formatNumber(zone, 4)} m, with R = 4 m`,
    "The bars are log10(D) at five thicknesses. D grows with t cubed.",
    "These are plate stiffnesses. They are not CalculiX stresses.",
  ]);
}

function normals() {
  const phi = numberValue("#phi", 0);
  const normal = cylinderNormal(phi);
  const point = cylinderPoint(0, phi, RADIUS_M);
  clearPlot();
  axes();
  const pts = [];
  for (let i = 0; i <= 40; i += 1) {
    const angle = -1.2 + (2.4 * i) / 40;
    pts.push([320 + 160 * Math.sin(angle), 200 - 120 * Math.cos(angle)]);
  }
  plot.append(polyline(pts, "#9aa3ab"));
  const ox = 320 + 160 * Math.sin(phi);
  const oy = 200 - 120 * Math.cos(phi);
  plot.append(node("line", {
    x1: ox, y1: oy, x2: ox + 70 * normal[1], y2: oy - 70 * normal[2], stroke: "#22d3ee", "stroke-width": "2",
  }));
  plot.append(node("circle", { cx: ox, cy: oy, r: 4, fill: "#22d3ee" }));
  say([
    `phi ${formatNumber(phi, 4)} rad`,
    `point y ${formatNumber(point[1], 4)} m, z ${formatNumber(point[2], 4)} m`,
    `unit normal (${formatNumber(normal[0], 4)}, ${formatNumber(normal[1], 4)}, ${formatNumber(normal[2], 4)})`,
    "At phi = 0 the normal is (0, 0, 1).",
    "A shell element needs a consistent normal. This drawing is not an element normal from CalculiX.",
  ]);
}

function funicular() {
  const load = numberValue("#load", -1);
  const cable = classroomCable(2, 1, load);
  clearPlot();
  axes();
  const pts = cable.coordinates.map((row) => [mapX(row[0], -0.2, 2.2), mapY(row[2], -2.2, 0.4)]);
  plot.append(polyline(pts, "#22d3ee"));
  pts.forEach((pair) => plot.append(node("circle", { cx: pair[0], cy: pair[1], r: 4, fill: "#22d3ee" })));
  say([
    `end q 2 N/m, middle q 1 N/m, each free-node load ${formatNumber(load, 3)} N`,
    `left free node x ${formatNumber(cable.left_x_m, 4)} m, z ${formatNumber(cable.left_z_m, 4)} m`,
    `right free node x ${formatNumber(cable.right_x_m, 4)} m, z ${formatNumber(cable.right_z_m, 4)} m`,
    `free-node residual ${formatNumber(cable.residual_n, 4)} N`,
    "Positive q is tension in this course. A downward load makes the cable sag.",
    "ShellForm uses the opposite sign for q. This picture is not that solver.",
  ]);
}

function forceDensity() {
  const density = numberValue("#density", 1);
  const tripod = classroomTripod(density, -3);
  clearPlot();
  axes();
  const plan = tripod.coordinates.map((row) => [mapX(row[0], -0.2, 2.2), mapY(row[1], -0.2, 2.2)]);
  [[0, 3], [1, 3], [2, 3]].forEach(([a, b]) => {
    plot.append(node("line", {
      x1: plan[a][0], y1: plan[a][1], x2: plan[b][0], y2: plan[b][1], stroke: "#22d3ee", "stroke-width": "2",
    }));
  });
  plan.forEach((pair) => plot.append(node("circle", { cx: pair[0], cy: pair[1], r: 4, fill: "#22d3ee" })));
  say([
    `q ${formatNumber(density, 3)} N/m on each tie, load (0, 0, -3) N`,
    `free node (${formatNumber(tripod.x_m, 4)}, ${formatNumber(tripod.y_m, 4)}, ${formatNumber(tripod.z_m, 4)}) m`,
    `residual ${formatNumber(tripod.residual_n, 4)} N`,
    "A residual below 1e-12 N is roundoff on the solved equilibrium.",
    "The plan view hides z. Read z from the text. At q = 1 N/m the free node is (1, 2/3, 1) m.",
  ]);
}

function equilibrium() {
  const shift = numberValue("#shift", 0);
  const solved = classroomTripod(1, -3);
  const moved = solved.coordinates.map((row) => row.slice());
  moved[3][2] += shift;
  const edges = [[0, 3], [1, 3], [2, 3]];
  const densities = [1, 1, 1];
  const loads = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, -3]];
  const left = residual(moved, edges, densities, [0, 1, 2], loads);
  clearPlot();
  axes();
  const pts = [
    [80, mapY(2, 0, 2.4)],
    [300, mapY(moved[3][2], 0, 2.4)],
    [540, mapY(2, 0, 2.4)],
  ];
  plot.append(polyline(pts, "#22d3ee"));
  pts.forEach((pair) => plot.append(node("circle", { cx: pair[0], cy: pair[1], r: 4, fill: "#22d3ee" })));
  say([
    `added z shift ${formatNumber(shift, 4)} m on the solved free node`,
    `residual after the shift ${formatNumber(left, 4)} N`,
    "A zero residual means the stated q and the stated coordinates are in equilibrium.",
    "Moving the node without changing q breaks that equilibrium. Smoothing a surface can do the same.",
  ]);
}

function parametric() {
  const radius = numberValue("#radius", RADIUS_M);
  const phi = numberValue("#phi", 0.4);
  const point = cylinderPoint(1, phi, radius);
  const form = cylinderFundamental(radius);
  clearPlot();
  axes();
  const pts = [];
  for (let i = 0; i <= 30; i += 1) {
    const angle = (i / 30) * 1.2;
    pts.push([mapX(angle, 0, 1.2), mapY(radius * Math.cos(angle), 0, radius * 1.2)]);
  }
  plot.append(polyline(pts, "#22d3ee"));
  plot.append(node("circle", {
    cx: mapX(phi, 0, 1.2),
    cy: mapY(point[2], 0, radius * 1.2),
    r: 5,
    fill: "#c6b59a",
  }));
  say([
    `r(x, phi) = (x, R sin phi, R cos phi), R ${formatNumber(radius, 3)} m, phi ${formatNumber(phi, 3)} rad, x = 1 m`,
    `point (${formatNumber(point[0], 4)}, ${formatNumber(point[1], 4)}, ${formatNumber(point[2], 4)}) m`,
    `first fundamental form E ${form.E}, F ${form.F}, G ${formatNumber(form.G, 4)} m^2`,
    "A formula for a surface is not a form-found shape. No nodal residual was driven to zero.",
  ]);
}

function meshShell() {
  const nu = numberValue("#nu", 4);
  const nv = numberValue("#nv", 4);
  const counts = gridCounts(nu, nv);
  const length = 8;
  const span = 1;
  const dx = length / nu;
  const ds = RADIUS_M * span / nv;
  const aspect = Math.max(dx, ds) / Math.min(dx, ds);
  clearPlot();
  axes();
  for (let j = 0; j <= nv; j += 1) {
    const y = mapY(j, 0, nv);
    plot.append(node("line", { x1: 80, y1: y, x2: 560, y2: y, stroke: "#9aa3ab" }));
  }
  for (let i = 0; i <= nu; i += 1) {
    const x = mapX(i, 0, nu);
    plot.append(node("line", { x1: x, y1: mapY(0, 0, nv), x2: x, y2: mapY(nv, 0, nv), stroke: "#22d3ee" }));
  }
  say([
    `parameter cells ${nu} by ${nv}`,
    `nodes ${counts.nodes}, quad cells ${counts.elements}`,
    `dx ${formatNumber(dx, 4)} m, arc spacing ${formatNumber(ds, 4)} m`,
    `cell aspect ${formatNumber(aspect, 4)}`,
    "This is a parameter grid. It is not an S8R connectivity and not a CalculiX mesh.",
  ]);
}

function thickness() {
  const t = numberValue("#thickness", 0.01);
  const ratio = (t * t) / 12;
  clearPlot();
  axes();
  [0.005, 0.01, 0.02, 0.04].forEach((sample, index) => {
    const value = bendingStiffness(E_PA, sample, NU);
    const x = 90 + index * 120;
    const y = mapY(Math.log10(value), 3, 7);
    plot.append(node("rect", { x, y, width: 40, height: 280 - y, fill: index === 1 ? "#22d3ee" : "#9aa3ab" }));
  });
  say([
    `t ${formatNumber(t, 4)} m, E ${formatNumber(E_PA, 4)} Pa, nu ${NU}`,
    `D ${formatNumber(bendingStiffness(E_PA, t, NU), 4)} N m`,
    `C ${formatNumber(membraneStiffness(E_PA, t, NU), 4)} N/m`,
    `D/C ${formatNumber(ratio, 4)} m^2, which is t^2/12`,
    "Doubling thickness multiplies D by eight if E and nu stay fixed.",
  ]);
}

function staticLab() {
  const thickness = numberValue("#thickness", 0.02);
  const load = numberValue("#load", -10);
  const tip = beamTip(load, 2, 0.2, thickness, 2e11);
  clearPlot();
  axes();
  const pts = [];
  for (let i = 0; i <= 20; i += 1) {
    const x = (2 * i) / 20;
    const scale = (3 * x * x) / 4 - (x * x * x) / 8;
    pts.push([mapX(x, 0, 2), mapY(tip * scale / 1, tip * 1.2, 0.0002)]);
  }
  plot.append(polyline(pts, "#22d3ee"));
  say([
    `L = 2 m, b = 0.2 m, t ${formatNumber(thickness, 4)} m, E = 2e11 Pa, nu = 0`,
    `tip load ${formatNumber(load, 3)} N`,
    `Euler-Bernoulli tip ${formatNumber(tip, 6)} m`,
    "The curve is the beam shape scaled to that tip. It is not a CalculiX contour.",
    "The shipped S8R check uses t = 0.02 m and a tip load of -10 N, and the beam formula is -0.001 m.",
  ]);
}

function buckling() {
  const thickness = numberValue("#thickness", 0.01);
  const ncr = plateNcr(E_PA, thickness, NU, 1);
  const pressure = zoellyPressure(E_PA, thickness, VESSEL_RADIUS_M, NU);
  clearPlot();
  axes();
  const pts = [];
  for (let i = 1; i <= 20; i += 1) {
    const t = 0.004 + (0.02 * i) / 20;
    pts.push([mapX(t, 0.004, 0.024), mapY(Math.log10(plateNcr(E_PA, t, NU, 1)), 4, 7)]);
  }
  plot.append(polyline(pts, "#22d3ee"));
  say([
    `square plate side 1 m, N_cr ${formatNumber(ncr, 4)} N/m`,
    `Zoelly pressure for R = 2 m, ${formatNumber(pressure, 4)} Pa`,
    "The plate formula is 4 pi^2 D / a^2 for the Navier mode.",
    "The eigenvalue statement used in the lesson is (K + lambda Kg) phi = 0.",
    "lambda scales the reference load. It is not a measured shell capacity.",
    "This page does not run CalculiX.",
  ]);
}

function imperfection() {
  const rise = numberValue("#rise", RISE_M);
  const [peak, drop] = peakLoad(rise);
  const [perfect] = peakLoad(RISE_M);
  clearPlot();
  axes();
  const pts = [];
  for (let step = 1; step < 80; step += 1) {
    const v = rise * step / 80;
    pts.push([mapX(v, 0, rise), mapY(loadAt(v, rise), 0, perfect * 1.2)]);
  }
  plot.append(polyline(pts, "#22d3ee"));
  say([
    `stress-free rise ${formatNumber(rise, 4)} m, half-span 1 m, EA 1e6 N`,
    `sampled peak ${formatNumber(peak, 4)} N at drop ${formatNumber(drop, 4)} m`,
    `classroom rise 0.2 m peaks at ${formatNumber(perfect, 4)} N`,
    "The lower rise is stress-free at its own length. It is not an eigenmode seed in CalculiX.",
    "A lower peak on this arch is not a prediction for a continuous shell.",
  ]);
}

function nonlinear() {
  const target = numberValue("#target", 1000);
  let drop = 0.01;
  const rows = [`start drop 0.010000 m, load ${formatNumber(loadAt(0.01), 4)} N`];
  for (let i = 0; i < 6; i += 1) {
    drop = newtonStep(drop, target);
    rows.push(`step ${i + 1} drop ${formatNumber(drop, 6)} m, load ${formatNumber(loadAt(drop), 4)} N`);
  }
  const [peak] = peakLoad();
  clearPlot();
  axes();
  const pts = [];
  for (let step = 1; step < 60; step += 1) {
    const v = RISE_M * step / 60;
    pts.push([mapX(v, 0, 0.12), mapY(loadAt(v), 0, peak)]);
  }
  plot.append(polyline(pts, "#9aa3ab"));
  plot.append(node("circle", {
    cx: mapX(convergeDrop(target), 0, 0.12),
    cy: mapY(target, 0, peak),
    r: 5,
    fill: "#22d3ee",
  }));
  say([
    ...rows,
    `target ${formatNumber(target, 2)} N, sampled peak ${formatNumber(peak, 2)} N`,
    target >= peak ? "The target is not below the sampled peak. Newton is not a path follower." : "The target is below the sampled peak.",
    "This is the two-bar arch. It is not a CalculiX NLGEOM shell.",
  ]);
}

function convergence() {
  const panels = numberValue("#panels", 8);
  const tip = beamTipTrapezoid(panels);
  const exact = beamTip();
  const error = Math.abs(tip - exact) / Math.abs(exact);
  clearPlot();
  axes();
  const counts = [2, 4, 8, 16, 32];
  counts.forEach((count, index) => {
    const rel = Math.abs(beamTipTrapezoid(count) - exact) / Math.abs(exact);
    const y = mapY(Math.log10(Math.max(rel, 1e-16)), -16, 0);
    plot.append(node("rect", { x: 80 + index * 100, y, width: 36, height: Math.max(280 - y, 0), fill: "#22d3ee" }));
  });
  say([
    `trapezoid panels ${panels}`,
    `integrated tip ${formatNumber(tip, 8)} m`,
    `beam formula ${formatNumber(exact, 8)} m`,
    `relative error ${formatNumber(error, 4)}`,
    "The bars are log10 of the relative error at 2, 4, 8, 16 and 32 panels.",
    "This integrates the beam curvature. It is not a shell mesh and not CalculiX.",
    "The Scordelis record is in verification/EVIDENCE.md.",
  ]);
}

const drawers = {
  curvature,
  "membrane-bending": membraneBending,
  normals,
  funicular,
  "force-density": forceDensity,
  equilibrium,
  parametric,
  "mesh-shell": meshShell,
  thickness,
  static: staticLab,
  buckling,
  imperfection,
  nonlinear,
  convergence,
};

function draw() {
  if (!drawers[lab] || !plot || !readout) return;
  drawers[lab]();
}

draw();
document.querySelectorAll("input").forEach((field) => field.addEventListener("input", draw));

if (typeof document !== "undefined") mountLaboratory(document);
