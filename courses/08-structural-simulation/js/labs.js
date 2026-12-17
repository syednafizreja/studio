/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser laboratories. Every number comes from sim.js.
   These pages do not run CalculiX or OpenSeesPy. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  BAR_A_M2,
  BAR_L_M,
  BAR_N_N,
  BEAM_AT_M,
  BEAM_LOAD_N,
  BEAM_SPAN_M,
  DEPTH_M,
  E_PA,
  FRAME_H_M,
  FRAME_L_M,
  FRAME_LOAD_N,
  HARDENING_RATIO,
  MASS_KG,
  SPRING_N_PER_M,
  STEP_FORCE_N,
  WIDTH_M,
  YIELD_PA,
  barExtension,
  barStress,
  bilinearHistory,
  cantileverTip,
  eulerPinned,
  exactStep,
  formatNumber,
  naturalPeriod,
  newmark,
  newtonCubic,
  parseDeck,
  secondMoment,
  solveBeam,
  solveTruss,
  weakSecondMoment,
} from "./sim.js";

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
  readout.textContent = lines.join("\n");
}

function numberValue(id, fallback) {
  const field = document.querySelector(id);
  if (!field) return fallback;
  const value = Number(field.value);
  return Number.isFinite(value) ? value : fallback;
}

function checked(id) {
  const field = document.querySelector(id);
  return field ? field.checked : false;
}

function hanger(force) {
  return barExtension(force, BAR_L_M, E_PA, BAR_A_M2);
}

function beamMesh(load) {
  const inertia = secondMoment();
  const area = WIDTH_M * DEPTH_M;
  return solveBeam(
    [[0, 0], [BEAM_AT_M, 0], [BEAM_SPAN_M, 0]],
    [[0, 1], [1, 2]],
    E_PA,
    area,
    inertia,
    [0, 0, 0, 0, -load, 0, 0, 0, 0],
    { 0: 0, 1: 0, 7: 0 },
  );
}

function portal(load) {
  const inertia = secondMoment();
  const area = WIDTH_M * DEPTH_M;
  return solveBeam(
    [[0, 0], [0, FRAME_H_M], [FRAME_L_M, FRAME_H_M], [FRAME_L_M, 0]],
    [[0, 1], [1, 2], [3, 2]],
    E_PA,
    area,
    inertia,
    [0, 0, 0, load, 0, 0, 0, 0, 0, 0, 0, 0],
    { 0: 0, 1: 0, 2: 0, 9: 0, 10: 0, 11: 0 },
  );
}

function kingpost(area) {
  return solveTruss(
    [[0, 0], [6, 0], [3, 4]],
    [[0, 2], [1, 2], [0, 1]],
    area,
    E_PA,
    [0, 0, 0, 0, 0, -BEAM_LOAD_N],
    { 0: 0, 1: 0, 3: 0 },
  );
}

const draw = {
  workflow() {
    const force = numberValue("#force", BAR_N_N);
    const extension = barExtension(force);
    const stress = barStress(force);
    clearPlot();
    plot.appendChild(node("line", { x1: 80, y1: 160, x2: 80 + extension * 400000, y2: 160, stroke: "#22d3ee", "stroke-width": 8 }));
    plot.appendChild(node("text", { x: 80, y: 140, fill: "#ecebe8", "font-size": 16 }, "fixed"));
    plot.appendChild(node("text", { x: 420, y: 140, fill: "#ecebe8", "font-size": 16 }, "tip"));
    const lines = [
      "Educational bar. Not a CalculiX run.",
      `force_N ${formatNumber(force, 4)}`,
      `extension_m ${formatNumber(extension, 6)}`,
    ];
    if (checked("#material")) lines.push(`stress_Pa ${formatNumber(stress, 4)}`);
    else lines.push("Stress is withheld until a material is part of the model.");
    say(lines);
  },
  elements() {
    const force = numberValue("#force", BEAM_LOAD_N);
    const axial = hanger(force);
    const bend = cantileverTip(BAR_L_M, force, E_PA, secondMoment());
    clearPlot();
    plot.appendChild(node("line", { x1: 40, y1: 80, x2: 40 + axial * 800000, y2: 80, stroke: "#22d3ee", "stroke-width": 6 }));
    plot.appendChild(node("text", { x: 40, y: 60, fill: "#ecebe8", "font-size": 16 }, "hanger"));
    plot.appendChild(node("line", { x1: 40, y1: 220, x2: 300, y2: 220 + Math.min(bend * 8000, 80), stroke: "#c6b59a", "stroke-width": 6 }));
    plot.appendChild(node("text", { x: 40, y: 200, fill: "#ecebe8", "font-size": 16 }, "cantilever"));
    say([
      "Same force and length. Two theories.",
      `hanger_m ${formatNumber(axial, 6)}`,
      `cantilever_down_m ${formatNumber(bend, 6)}`,
      "CPS3 is plane stress. S4 is a shell. B31 is not this Euler cantilever.",
    ]);
  },
  async deck() {
    const allowed = ["bar_truss.inp", "bar_nlgeom.inp", "patch_cps3.inp", "shell_s4.inp", "column_buckle.inp", "kingpost.inp"];
    const chosen = document.querySelector("#deck")?.value;
    const file = allowed.includes(chosen) ? chosen : "bar_truss.inp";
    clearPlot();
    plot.appendChild(node("text", { x: 40, y: 80, fill: "#ecebe8", "font-size": 16 }, file));
    let text = "";
    try {
      const response = await fetch(`../calculix/${file}`);
      if (!response.ok) throw new Error(String(response.status));
      text = await response.text();
    } catch (error) {
      say([
        "The deck was not fetched.",
        "Open the course through a local server, then reload.",
        String(error),
      ]);
      return;
    }
    const parsed = parseDeck(text);
    const type = parsed.elements[0] ? parsed.elements[0].type : "none";
    parsed.keywords.slice(0, 8).forEach((keyword, index) => {
      plot.appendChild(node("text", { x: 40, y: 120 + index * 22, fill: "#22d3ee", "font-size": 14 }, keyword));
    });
    say([
      `${file} was read. It was not solved.`,
      `element ${type}`,
      `nodes ${Object.keys(parsed.nodes).length}`,
      `keywords ${parsed.keywords.length}`,
    ]);
  },
  truss() {
    const area = numberValue("#area", BAR_A_M2);
    const solved = kingpost(area);
    clearPlot();
    const points = [[80, 240], [520, 240], [300, 60]];
    [[0, 2], [1, 2], [0, 1]].forEach(([start, stop], index) => {
      plot.appendChild(node("line", {
        x1: points[start][0], y1: points[start][1], x2: points[stop][0], y2: points[stop][1],
        stroke: solved.forces[index] >= 0 ? "#ecebe8" : "#c6b59a", "stroke-width": 4,
      }));
    });
    say([
      "Plane truss stiffness. Not an OpenSees run and not a CalculiX run.",
      `rafter_N ${formatNumber(solved.forces[0], 4)}`,
      `chord_N ${formatNumber(solved.forces[2], 4)}`,
      `apex_uy_m ${formatNumber(solved.displacement[5], 6)}`,
      `left_vertical_reaction_N ${formatNumber(solved.reaction[1], 4)}`,
    ]);
  },
  beam() {
    const load = numberValue("#load", BEAM_LOAD_N);
    const solved = beamMesh(load);
    clearPlot();
    plot.appendChild(node("line", { x1: 60, y1: 80, x2: 580, y2: 80, stroke: "#ecebe8", "stroke-width": 3 }));
    plot.appendChild(node("line", { x1: 60, y1: 80, x2: 233, y2: 80 + Math.min(-solved.displacement[4] * 4000, 160), stroke: "#22d3ee", "stroke-width": 3 }));
    say([
      "Two Euler elements. Not a CalculiX B31 model.",
      `down_m ${formatNumber(-solved.displacement[4], 6)}`,
      `left_reaction_N ${formatNumber(solved.reaction[1], 4)}`,
      `right_reaction_N ${formatNumber(solved.reaction[7], 4)}`,
    ]);
  },
  shell() {
    draw.elements();
    const lines = readout.textContent.split("\n");
    lines.push("shell_s4.inp is a different model. Its solver displacement is not drawn here.");
    say(lines);
  },
  buckle() {
    const factor = numberValue("#factor", 1);
    const load = eulerPinned(E_PA, weakSecondMoment(), BAR_L_M, factor);
    clearPlot();
    plot.appendChild(node("line", { x1: 320, y1: 40, x2: 320, y2: 280, stroke: "#ecebe8", "stroke-width": 4 }));
    plot.appendChild(node("path", { d: "M320 40 Q 420 160 320 280", fill: "none", stroke: "#22d3ee", "stroke-width": 3 }));
    say([
      "Analytical Euler load. This page does not run *BUCKLE.",
      `K ${formatNumber(factor, 2)}`,
      `Pcr_N ${formatNumber(load, 4)}`,
      "A CalculiX B31 factor is a separate result and is not pasted into this picture.",
    ]);
  },
  nonlinear() {
    const cubic = numberValue("#cubic", 1000);
    const solved = newtonCubic(1000, cubic, 100);
    clearPlot();
    solved.residuals.forEach((residual, index) => {
      const height = Math.max(4, Math.min(200, 40 + Math.log10(Math.abs(residual) + 1e-16) * -8));
      plot.appendChild(node("rect", {
        x: 40 + index * 36, y: 280 - height, width: 24, height, fill: "#22d3ee",
      }));
    });
    say([
      "Scalar Newton loop. Not a CalculiX increment.",
      `steps ${solved.residuals.length}`,
      `unknown ${formatNumber(solved.unknown, 6)}`,
      `last_residual_N ${formatNumber(solved.residuals[solved.residuals.length - 1], 6)}`,
    ]);
  },
  fields() {
    const scale = numberValue("#scale", 50);
    const stress = barStress();
    const extension = barExtension();
    clearPlot();
    plot.appendChild(node("rect", { x: 40, y: 60, width: 560, height: 28, fill: "#7f1d1d" }));
    plot.appendChild(node("text", { x: 40, y: 120, fill: "#ecebe8", "font-size": 16 }, "colour is not the measurement"));
    plot.appendChild(node("line", { x1: 40, y1: 200, x2: 40 + 200 + scale, y2: 200, stroke: "#22d3ee", "stroke-width": 6 }));
    say([
      "Analytical bar. The colour strip does not change the stress.",
      `stress_Pa ${formatNumber(stress, 4)}`,
      `extension_m ${formatNumber(extension, 6)}`,
      `display_scale ${formatNumber(scale, 0)}`,
      "samples/bar_analytical.vtk is this analytical bar, not an .frd file.",
    ]);
  },
  builder() {
    const load = numberValue("#load", FRAME_LOAD_N);
    const solved = portal(load);
    clearPlot();
    const shape = [[80, 260], [80, 80], [480, 80], [480, 260]];
    [[0, 1], [1, 2], [3, 2]].forEach(([start, stop]) => {
      plot.appendChild(node("line", {
        x1: shape[start][0], y1: shape[start][1], x2: shape[stop][0], y2: shape[stop][1],
        stroke: "#22d3ee", "stroke-width": 4,
      }));
    });
    say([
      "Teaching Euler portal. OpenSees was not called.",
      `drift_m ${formatNumber(solved.displacement[3], 6)}`,
      `base_shear_N ${formatNumber(solved.reaction[0] + solved.reaction[9], 4)}`,
      "elasticBeamColumn with Linear is the OpenSees element asked to match this, when that library runs.",
    ]);
  },
  hysteresis() {
    const ratio = numberValue("#ratio", HARDENING_RATIO);
    const history = bilinearHistory([0, 0.002, 0], E_PA, YIELD_PA, ratio);
    clearPlot();
    const points = history.stress.map((stress, index) => [80 + index * 180, 220 - stress / 2e6]);
    for (let index = 1; index < points.length; index += 1) {
      plot.appendChild(node("line", {
        x1: points[index - 1][0], y1: points[index - 1][1], x2: points[index][0], y2: points[index][1],
        stroke: "#22d3ee", "stroke-width": 3,
      }));
    }
    say([
      "Kinematic bilinear rule with ratio b. Not NiTi. Not the portal elements.",
      `b ${formatNumber(ratio, 3)}`,
      `stress_at_0.002_Pa ${formatNumber(history.stress[1], 4)}`,
      `stress_back_at_0_Pa ${formatNumber(history.stress[2], 4)}`,
    ]);
  },
  modal() {
    const mass = numberValue("#mass", MASS_KG);
    const steps = numberValue("#steps", 20);
    const period = naturalPeriod(SPRING_N_PER_M, mass);
    const half = period / 2;
    const dt = half / steps;
    const history = newmark(mass, SPRING_N_PER_M, () => STEP_FORCE_N, dt, steps);
    const exact = exactStep(STEP_FORCE_N, SPRING_N_PER_M, mass, half);
    clearPlot();
    history.forEach((value, index) => {
      plot.appendChild(node("circle", {
        cx: 40 + index * (560 / steps), cy: 240 - value * 60000, r: 3, fill: "#22d3ee",
      }));
    });
    say([
      "One oscillator. Not a ground-motion record and not the portal.",
      `period_s ${formatNumber(period, 6)}`,
      `exact_half_m ${formatNumber(exact, 6)}`,
      `newmark_half_m ${formatNumber(history[history.length - 1], 6)}`,
      `steps ${steps}`,
    ]);
  },
};

function paint() {
  const action = draw[lab];
  if (!action) {
    say([`No laboratory named ${lab}.`]);
    return;
  }
  action();
}

paint();
document.querySelector(".controls")?.addEventListener("input", paint);

if (typeof document !== "undefined") mountLaboratory(document);
