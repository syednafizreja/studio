/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser laboratories. Every number comes from opt.js.
   These pages do not run Python, scikit-learn, OpenSees, CalculiX, or pymoo. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  LIMITS,
  carbonKg,
  feasible,
  formatNumber,
  gridPoints,
  monteCarloSeries,
  peakStressMPa,
  response,
  teachingGp,
  ucb,
} from "./opt.js";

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

function mapRange(value, low, high, start, end) {
  if (high === low) return (start + end) / 2;
  return start + ((end - start) * (value - low)) / (high - low);
}

function listen() {
  document.querySelectorAll("input").forEach((field) => field.addEventListener("input", draw));
  draw();
}

function drawDesign() {
  clearPlot();
  axes();
  const breadth = numberValue("#breadth", 0.12);
  const depth = numberValue("#depth", 0.3);
  const item = response(breadth, depth);
  const x = mapRange(breadth, LIMITS.bMin, LIMITS.bMax, 48, 620);
  const y = mapRange(depth, LIMITS.dMin, LIMITS.dMax, 280, 28);
  plot.append(node("circle", { cx: x, cy: y, r: 7, fill: "#22d3ee" }));
  plot.append(node("text", { x: 60, y: 48, fill: "#c5ced6", "font-size": "13" }, "Breadth across, depth up"));
  say([
    `Breadth ${formatNumber(breadth, 3)} m`,
    `Depth ${formatNumber(depth, 3)} m`,
    `Carbon ${formatNumber(item.carbon, 2)} kgCO2e, A1-A3 beam steel only`,
    `Stress ${formatNumber(item.stress, 3)} MPa`,
    `Deflection ${formatNumber(item.deflectionMm, 3)} mm`,
    item.stressFeasible && item.deflectionFeasible ? "Inside both classroom limits." : "Outside a classroom limit.",
  ]);
}

function drawFeasible() {
  clearPlot();
  const breadth = numberValue("#breadth", 0.12);
  const depth = numberValue("#depth", 0.3);
  for (let i = 0; i < 16; i += 1) {
    for (let j = 0; j < 12; j += 1) {
      const b = LIMITS.bMin + ((i + 0.5) / 16) * (LIMITS.bMax - LIMITS.bMin);
      const d = LIMITS.dMin + ((j + 0.5) / 12) * (LIMITS.dMax - LIMITS.dMin);
      const ok = feasible(b, d);
      const x = mapRange(b, LIMITS.bMin, LIMITS.bMax, 48, 610);
      const y = mapRange(d, LIMITS.dMin, LIMITS.dMax, 270, 36);
      plot.append(node("rect", {
        x: x - 16,
        y: y - 10,
        width: 32,
        height: 20,
        fill: ok ? "#16343a" : "#2a241c",
      }));
    }
  }
  const item = response(breadth, depth);
  const x = mapRange(breadth, LIMITS.bMin, LIMITS.bMax, 48, 610);
  const y = mapRange(depth, LIMITS.dMin, LIMITS.dMax, 270, 36);
  plot.append(node("circle", { cx: x, cy: y, r: 6, fill: "#22d3ee" }));
  say([
    `g_stress = ${formatNumber(item.stress - LIMITS.stress, 3)} MPa`,
    `g_defl = ${formatNumber(item.deflectionMm - LIMITS.deflectionMm, 3)} mm`,
    feasible(breadth, depth) ? "Both g values are <= 0, so the point is feasible." : "A positive g means that limit is missed.",
    "The cyan point is the design. Teal cells pass both classroom limits. Sand cells do not.",
    "The limits are 120 MPa and L/250. They are not code allowables.",
  ]);
}

function drawGradient() {
  clearPlot();
  axes();
  const start = numberValue("#start", 0.1);
  const rate = numberValue("#rate", 0.2);
  const xs = [];
  for (let i = 0; i <= 40; i += 1) xs.push(-0.2 + (i / 40) * 1.2);
  const points = xs.map((x) => [mapRange(x, -0.2, 1.0, 48, 620), mapRange((x - 0.4) ** 2, 0, 0.8, 280, 28)]);
  plot.append(node("polyline", {
    fill: "none",
    stroke: "#9aa3ab",
    "stroke-width": "2",
    points: points.map((pair) => pair.join(",")).join(" "),
  }));
  const slope = 2 * (start - 0.4);
  const next = start - rate * slope;
  plot.append(node("circle", { cx: mapRange(start, -0.2, 1, 48, 620), cy: mapRange((start - 0.4) ** 2, 0, 0.8, 280, 28), r: 5, fill: "#c6b59a" }));
  plot.append(node("circle", { cx: mapRange(next, -0.2, 1, 48, 620), cy: mapRange((next - 0.4) ** 2, 0, 0.8, 280, 28), r: 5, fill: "#22d3ee" }));
  say([
    "f(x) = (x - 0.4)^2",
    `Start ${formatNumber(start, 4)}, slope ${formatNumber(slope, 4)}`,
    `One step of size ${formatNumber(rate, 4)} lands at ${formatNumber(next, 4)}`,
    "Sand is the start. Cyan is the next point. The minimum is at 0.4.",
    "This picture is one step on a quadratic. It is not NSGA-II.",
  ]);
}

function drawSampling() {
  clearPlot();
  axes();
  const count = Math.round(numberValue("#count", 8));
  const corners = [[0.1, 0.2], [0.1, 0.45], [0.18, 0.2], [0.18, 0.45]];
  corners.forEach(([b, d]) => {
    plot.append(node("rect", {
      x: mapRange(b, 0.08, 0.24, 48, 620) - 4,
      y: mapRange(d, 0.16, 0.55, 280, 28) - 4,
      width: 8,
      height: 8,
      fill: "#9aa3ab",
    }));
  });
  let state = 11;
  let nearest = Infinity;
  const placed = [];
  for (let i = 0; i < count; i += 1) {
    state = (Math.imul(1664525, state) + 1013904223) >>> 0;
    const b = LIMITS.bMin + ((i + (state / 4294967296)) / count) * (LIMITS.bMax - LIMITS.bMin);
    state = (Math.imul(1664525, state) + 1013904223) >>> 0;
    const d = LIMITS.dMin + (((i * 3) % count) + (state / 4294967296)) / count * (LIMITS.dMax - LIMITS.dMin);
    placed.push([b, d]);
    plot.append(node("circle", {
      cx: mapRange(b, LIMITS.bMin, LIMITS.bMax, 48, 620),
      cy: mapRange(d, LIMITS.dMin, LIMITS.dMax, 280, 28),
      r: 4,
      fill: "#22d3ee",
    }));
  }
  for (let i = 0; i < placed.length; i += 1) {
    for (let j = i + 1; j < placed.length; j += 1) {
      const gap = Math.hypot(placed[i][0] - placed[j][0], placed[i][1] - placed[j][1]);
      if (gap < nearest) nearest = gap;
    }
  }
  say([
    "Grey squares are the 4-point factorial.",
    `Cyan points are a classroom stratified sample of ${count}. One point sits in each breadth stratum.`,
    `Nearest pair distance ${formatNumber(nearest, 4)} in mixed metres. It is a spacing check, not a space-filling proof.`,
    "The Python Latin hypercube uses SciPy. This page does not run SciPy.",
  ]);
}

function drawSensitivity() {
  clearPlot();
  axes();
  const breadth = numberValue("#breadth", 0.12);
  const depth = numberValue("#depth", 0.3);
  const step = 1e-4;
  const dB = (peakStressMPa(breadth + step, depth) - peakStressMPa(breadth - step, depth)) / (2 * step);
  const dD = (peakStressMPa(breadth, depth + step) - peakStressMPa(breadth, depth - step)) / (2 * step);
  const scale = Math.max(Math.abs(dB), Math.abs(dD), 1);
  plot.append(node("rect", { x: 120, y: mapRange(Math.abs(dB), 0, scale, 280, 40), width: 80, height: 280 - mapRange(Math.abs(dB), 0, scale, 280, 40), fill: "#22d3ee" }));
  plot.append(node("rect", { x: 280, y: mapRange(Math.abs(dD), 0, scale, 280, 40), width: 80, height: 280 - mapRange(Math.abs(dD), 0, scale, 280, 40), fill: "#c6b59a" }));
  plot.append(node("text", { x: 120, y: 300, fill: "#c5ced6", "font-size": "12" }, "breadth"));
  plot.append(node("text", { x: 280, y: 300, fill: "#c5ced6", "font-size": "12" }, "depth"));
  say([
    `Central difference at step ${step} m`,
    `d(stress)/d(breadth) ${formatNumber(dB, 3)} MPa per m`,
    `d(stress)/d(depth) ${formatNumber(dD, 3)} MPa per m`,
    "Bars show absolute values. A negative slope means stress falls as that size grows.",
    "This is local. It is not a variance-based global sensitivity index.",
  ]);
}

function drawMonteCarlo() {
  clearPlot();
  axes();
  const samples = Math.round(numberValue("#samples", 64));
  const series = monteCarloSeries(7, samples);
  const bins = Array(10).fill(0);
  const low = Math.min(...series);
  const high = Math.max(...series);
  series.forEach((value) => {
    const index = Math.min(9, Math.floor(((value - low) / Math.max(high - low, 1e-9)) * 10));
    bins[index] += 1;
  });
  const peak = Math.max(...bins);
  bins.forEach((count, index) => {
    const x = 60 + index * 54;
    const height = (count / peak) * 220;
    plot.append(node("rect", { x, y: 280 - height, width: 40, height, fill: "#22d3ee" }));
  });
  const mean = series.reduce((sum, value) => sum + value, 0) / series.length;
  const exceed = series.filter((value) => value > LIMITS.stress).length / series.length;
  say([
    `Samples ${samples}, seed 7, same LCG as the Python check`,
    `Mean stress ${formatNumber(mean, 3)} MPa`,
    `Fraction above ${LIMITS.stress} MPa: ${formatNumber(exceed, 4)}`,
    "The live load is uniform from 20 to 60 kN/m. That box is an assumption, not site data.",
    "A fraction from this sample is not a code reliability.",
  ]);
}

function drawGaussian() {
  clearPlot();
  axes();
  const query = numberValue("#query", 0.36);
  const depths = [];
  for (let i = 0; i <= 40; i += 1) depths.push(0.08 + (i / 40) * 0.48);
  const band = depths.map((depth) => teachingGp(depth));
  const upper = band.map((item, index) => [mapRange(depths[index], 0.08, 0.56, 48, 620), mapRange(item.mean + 1.96 * item.std, 0, 400, 280, 28)]);
  const lower = band.map((item, index) => [mapRange(depths[index], 0.08, 0.56, 48, 620), mapRange(item.mean - 1.96 * item.std, 0, 400, 280, 28)]);
  const mean = band.map((item, index) => [mapRange(depths[index], 0.08, 0.56, 48, 620), mapRange(item.mean, 0, 400, 280, 28)]);
  const truth = depths.map((depth) => [mapRange(depth, 0.08, 0.56, 48, 620), mapRange(peakStressMPa(0.12, depth), 0, 400, 280, 28)]);
  const line = (pairs, colour) => node("polyline", { fill: "none", stroke: colour, "stroke-width": "2", points: pairs.map((pair) => pair.join(",")).join(" ") });
  plot.append(line(upper, "#c6b59a"));
  plot.append(line(lower, "#c6b59a"));
  plot.append(line(truth, "#9aa3ab"));
  plot.append(line(mean, "#22d3ee"));
  const at = teachingGp(query);
  plot.append(node("circle", { cx: mapRange(query, 0.08, 0.56, 48, 620), cy: mapRange(at.mean, 0, 400, 280, 28), r: 5, fill: "#22d3ee" }));
  say([
    `Query depth ${formatNumber(query, 3)} m at breadth 0.12 m`,
    `GP mean ${formatNumber(at.mean, 3)} MPa`,
    `GP std ${formatNumber(at.std, 3)} MPa`,
    `Beam truth ${formatNumber(at.truth, 3)} MPa`,
    `Absolute error ${formatNumber(at.absError, 3)} MPa`,
    "Grey is the beam. Cyan is the squared-exponential teaching mean. Sand is mean +/- 1.96 std.",
    "That band is not a calibrated 95 percent interval. Training depths are 0.16 to 0.48 m.",
  ]);
}

function drawGrouped() {
  clearPlot();
  const hold = Math.max(0, Math.min(3, Math.round(numberValue("#holdout", 3))));
  const scores = snapshotScores(hold);
  const bars = [["Random holdout", scores.random, "#22d3ee"], ["Grouped holdout", Math.max(scores.grouped, -2), "#c6b59a"]];
  bars.forEach(([label, value, colour], index) => {
    const height = Math.max(4, Math.min(200, 40 + value * 80));
    plot.append(node("rect", { x: 80 + index * 200, y: 260 - height, width: 120, height, fill: colour }));
    plot.append(node("text", { x: 80 + index * 200, y: 290, fill: "#c5ced6", "font-size": "13" }, label));
  });
  say([
    `Held-out group ${hold}. Groups are 0, 1, 2, and 3.`,
    `Random-split R2 ${formatNumber(scores.random, 4)} on ${scores.randomTest} test rows and ${scores.randomTrain} training rows`,
    `Grouped-split R2 ${formatNumber(scores.grouped, 4)} on ${scores.groupedTest} test rows and ${scores.groupedTrain} training rows`,
    "The grouped bar is clipped at -2 on the picture so the random bar stays visible.",
    "The readout keeps the real grouped R2. Holding out group 3 is the classroom check.",
    "A sibling left in the training set makes the random split look excellent. This table is synthetic. It is not the beam GP and not the diagrid GP.",
  ]);
}

function snapshotScores(hold = 3) {
  const groups = [];
  const values = [];
  [100, 220, 310, 430].forEach((centre, group) => {
    for (let within = 0; within < 4; within += 1) {
      groups.push(group);
      values.push(centre + within);
    }
  });
  const r2 = (truth, predicted) => {
    const mean = truth.reduce((sum, value) => sum + value, 0) / truth.length;
    let residual = 0;
    let total = 0;
    truth.forEach((value, index) => {
      residual += (value - predicted[index]) ** 2;
      total += (value - mean) ** 2;
    });
    return 1 - residual / total;
  };
  const predict = (train, test) => {
    const buckets = new Map();
    train.forEach((index) => {
      if (!buckets.has(groups[index])) buckets.set(groups[index], []);
      buckets.get(groups[index]).push(values[index]);
    });
    const fallback = train.reduce((sum, index) => sum + values[index], 0) / train.length;
    return test.map((index) => {
      const bucket = buckets.get(groups[index]);
      return bucket ? bucket.reduce((sum, value) => sum + value, 0) / bucket.length : fallback;
    });
  };
  const randomTest = [3, 7, 11, 15];
  const randomTrain = [...Array(16).keys()].filter((index) => !randomTest.includes(index));
  const groupedTest = groups.map((group, index) => (group === hold ? index : -1)).filter((index) => index >= 0);
  const groupedTrain = groups.map((group, index) => (group === hold ? -1 : index)).filter((index) => index >= 0);
  return {
    random: r2(randomTest.map((index) => values[index]), predict(randomTrain, randomTest)),
    grouped: r2(groupedTest.map((index) => values[index]), predict(groupedTrain, groupedTest)),
    randomTest: randomTest.length,
    randomTrain: randomTrain.length,
    groupedTest: groupedTest.length,
    groupedTrain: groupedTrain.length,
  };
}

function drawCoverage() {
  clearPlot();
  axes();
  const kappa = numberValue("#kappa", 1.96);
  let covered = 0;
  let falseSafe = 0;
  const rows = [
    [90, 92, 6], [100, 101, 4], [88, 90, 5], [110, 108, 7], [95, 97, 3],
    [102, 100, 8], [80, 84, 5], [115, 112, 6], [99, 99.5, 2], [105, 103, 4],
    [70, 86, 3], [130, 100, 4], [140, 110, 5], [125, 112, 4], [118, 116, 6],
    [92, 94, 5], [108, 107, 3.5], [86, 89, 4.5], [150, 121, 2], [97, 96, 5.5],
  ];
  rows.forEach(([truth, mean, std], index) => {
    const inside = Math.abs(truth - mean) <= kappa * std;
    if (inside) covered += 1;
    const calledSafe = mean + kappa * std <= LIMITS.stress;
    if (calledSafe && truth > LIMITS.stress) falseSafe += 1;
    const x = 60 + (index % 10) * 54;
    const y = index < 10 ? 80 : 180;
    plot.append(node("circle", { cx: x, cy: y, r: 8, fill: inside ? "#22d3ee" : "#c6b59a" }));
  });
  say([
    `kappa ${formatNumber(kappa, 2)}`,
    `Empirical coverage ${covered} of ${rows.length} = ${formatNumber(covered / rows.length, 4)}`,
    `False-safe count at ${LIMITS.stress} MPa: ${falseSafe}`,
    "Cyan is inside mu +/- kappa sigma. Sand is outside.",
    "Coverage on these 20 rows is not a calibrated probability, and zero false-safe rows would not prove zero risk.",
  ]);
}

function drawAcquisition() {
  clearPlot();
  axes();
  const kappa = numberValue("#kappa", 1.96);
  const mean = numberValue("#mean", 110);
  const std = numberValue("#std", 8);
  const bound = ucb(mean, std, kappa);
  plot.append(node("line", { x1: 80, y1: mapRange(LIMITS.stress, 0, 200, 280, 28), x2: 580, y2: mapRange(LIMITS.stress, 0, 200, 280, 28), stroke: "#c6b59a" }));
  plot.append(node("circle", { cx: 220, cy: mapRange(mean, 0, 200, 280, 28), r: 6, fill: "#9aa3ab" }));
  plot.append(node("circle", { cx: 420, cy: mapRange(bound, 0, 200, 280, 28), r: 6, fill: "#22d3ee" }));
  say([
    `Mean ${formatNumber(mean, 3)} MPa`,
    `Std ${formatNumber(std, 3)} MPa`,
    `UCB = mean + kappa std = ${formatNumber(bound, 3)} MPa`,
    `Classroom limit ${LIMITS.stress} MPa`,
    bound <= LIMITS.stress ? "The UCB screen calls the response safe." : "The UCB screen calls the response unsafe.",
    mean <= LIMITS.stress ? "The mean alone calls it safe." : "The mean alone calls it unsafe.",
    "For a harmful stress, the conservative screen uses the upper side. The same arithmetic is not a calibrated 95 percent bound when kappa is 1.96.",
  ]);
}

function drawPareto() {
  clearPlot();
  axes();
  const points = gridPoints();
  const carbons = points.map((point) => point.carbon);
  const stresses = points.map((point) => point.stress);
  const lowC = Math.min(...carbons);
  const highC = Math.max(...carbons);
  const lowS = Math.min(...stresses);
  const highS = Math.max(...stresses);
  points.forEach((point) => {
    plot.append(node("circle", {
      cx: mapRange(point.carbon, lowC, highC, 60, 600),
      cy: mapRange(point.stress, lowS, highS, 270, 40),
      r: point.dominated ? 5 : 7,
      fill: point.dominated ? "#9aa3ab" : "#22d3ee",
    }));
  });
  const kept = points.filter((point) => !point.dominated);
  const which = Math.max(0, Math.min(points.length - 1, Math.round(numberValue("#which", 0))));
  const chosen = points[which];
  plot.append(node("circle", {
    cx: mapRange(chosen.carbon, lowC, highC, 60, 600),
    cy: mapRange(chosen.stress, lowS, highS, 270, 40),
    r: 11,
    fill: "none",
    stroke: "#22d3ee",
    "stroke-width": "2",
  }));
  say([
    `${points.length} grid designs, ${kept.length} non-dominated`,
    `Selected index ${which}: breadth ${formatNumber(chosen.breadth, 2)} m, depth ${formatNumber(chosen.depth, 2)} m`,
    `Carbon ${formatNumber(chosen.carbon, 2)} kgCO2e, stress ${formatNumber(chosen.stress, 3)} MPa`,
    chosen.dominated ? "This design is dominated." : "This design is non-dominated on the grid.",
    "Cyan minimises carbon and stress together. Grey is dominated. The ring marks the selected index.",
    "A dominated point is worse in both objectives, or equal in one and worse in the other.",
    "This grid is not a global front, and it is not a pymoo run.",
  ]);
}

function drawNsga() {
  clearPlot();
  axes();
  const which = Math.round(numberValue("#seed", 0));
  const points = gridPoints().filter((point) => !point.dominated);
  points.forEach((point, index) => {
    plot.append(node("circle", {
      cx: 80 + index * 70,
      cy: 160,
      r: 6,
      fill: "#9aa3ab",
    }));
  });
  say([
    `Seed control ${which}. The analytical grid has ${points.length} non-dominated designs, drawn in grey.`,
    "Loading project/results.json for the pymoo fronts.",
  ]);
  fetch("../project/results.json")
    .then((responseFile) => {
      if (!responseFile.ok) throw new Error("missing");
      return responseFile.json();
    })
    .then((payload) => {
      const front = payload.fronts[Math.min(which, payload.fronts.length - 1)];
      const plain = front.unconstrained;
      const held = front.constrained;
      if (!plain || !held) throw new Error("missing");
      const shown = plain.reevaluated_nondominated.concat(held.feasible_nondominated);
      clearPlot();
      axes();
      if (!shown.length) {
        say([
          `pymoo seed ${front.seed}, population ${front.population}, generations ${front.generations}`,
          "This seed has no re-evaluated candidates in the stored file. That absence is not a front.",
        ]);
        return;
      }
      const carbons = shown.map((row) => row.beam_carbon_kgco2e);
      const stresses = shown.map((row) => row.beam_stress_MPa);
      const lowC = Math.min(...carbons);
      const highC = Math.max(...carbons);
      const lowS = Math.min(...stresses);
      const highS = Math.max(...stresses);
      plain.reevaluated_nondominated.forEach((row) => {
        const missed = !row.stress_feasible_on_beam || !row.deflection_feasible_on_beam;
        plot.append(node("circle", {
          cx: mapRange(row.beam_carbon_kgco2e, lowC, highC, 70, 590),
          cy: mapRange(row.beam_stress_MPa, lowS, highS, 260, 40),
          r: missed ? 5 : 6,
          fill: missed ? "#c6b59a" : "#9aa3ab",
        }));
      });
      held.feasible_nondominated.forEach((row) => {
        plot.append(node("circle", {
          cx: mapRange(row.beam_carbon_kgco2e, lowC, highC, 70, 590),
          cy: mapRange(row.beam_stress_MPa, lowS, highS, 260, 40),
          r: 7,
          fill: "#22d3ee",
        }));
      });
      say([
        `pymoo seed ${front.seed}, population ${front.population}, generations ${front.generations}`,
        `Unconstrained re-evaluated non-dominated count ${plain.reevaluated_nondominated_count}`,
        `Unconstrained infeasible count ${plain.infeasible_candidate_count}`,
        `Unconstrained feasible non-dominated count ${plain.feasible_nondominated_count}`,
        `Constrained population infeasible count ${held.population_infeasible_count}`,
        `Constrained feasible non-dominated count ${held.feasible_nondominated_count}`,
        "Sand marks an infeasible unconstrained candidate. It is not a verified feasible design.",
        "Cyan marks the constrained feasible set after an independent beam check. Grey marks a feasible unconstrained candidate. The page did not run pymoo. One seed is not the global front.",
      ]);
    })
    .catch(() => {
      say([
        `Seed control ${which}.`,
        `The analytical grid still has ${points.length} non-dominated designs.`,
        "project/results.json did not load, so no pymoo front is drawn. That absence is not a front.",
      ]);
    });
}

function drawReliability() {
  clearPlot();
  axes();
  const samples = Math.round(numberValue("#samples", 64));
  const alpha = numberValue("#alpha", 0.1);
  const series = monteCarloSeries(7, samples);
  const rate = series.filter((value) => value > LIMITS.stress).length / series.length;
  const gap = rate - alpha;
  plot.append(node("rect", { x: 80, y: mapRange(rate, 0, 1, 280, 40), width: 80, height: 280 - mapRange(rate, 0, 1, 280, 40), fill: "#22d3ee" }));
  plot.append(node("line", { x1: 40, y1: mapRange(alpha, 0, 1, 280, 40), x2: 600, y2: mapRange(alpha, 0, 1, 280, 40), stroke: "#c6b59a" }));
  say([
    `Samples ${samples}, seed 7`,
    `Estimated P[stress > ${LIMITS.stress} MPa] = ${formatNumber(rate, 4)}`,
    `alpha ${formatNumber(alpha, 3)}`,
    gap > 0 ? "The estimate misses a requirement that the exceedance stay at or below alpha." : "The estimate is within alpha. A small sample can pass by luck.",
    "The requirement P[g <= 0] >= 1 - alpha is not proved by this box of live loads.",
  ]);
}

function drawCarbon() {
  clearPlot();
  axes();
  const breadth = numberValue("#breadth", 0.12);
  const depth = numberValue("#depth", 0.3);
  const item = response(breadth, depth);
  const depths = [];
  for (let i = 0; i <= 20; i += 1) depths.push(LIMITS.dMin + (i / 20) * (LIMITS.dMax - LIMITS.dMin));
  const curve = depths.map((depthValue) => {
    const carbon = carbonKg(breadth, depthValue);
    const stress = peakStressMPa(breadth, depthValue);
    return [carbon, stress];
  });
  const carbons = curve.map((pair) => pair[0]);
  const stresses = curve.map((pair) => pair[1]);
  const points = curve.map(([carbon, stress]) => [
    mapRange(carbon, Math.min(...carbons), Math.max(...carbons), 60, 600),
    mapRange(stress, Math.min(...stresses), Math.max(...stresses), 270, 40),
  ]);
  plot.append(node("polyline", { fill: "none", stroke: "#9aa3ab", "stroke-width": "2", points: points.map((pair) => pair.join(",")).join(" ") }));
  plot.append(node("circle", {
    cx: mapRange(item.carbon, Math.min(...carbons), Math.max(...carbons), 60, 600),
    cy: mapRange(item.stress, Math.min(...stresses), Math.max(...stresses), 270, 40),
    r: 6,
    fill: "#22d3ee",
  }));
  say([
    `Carbon ${formatNumber(item.carbon, 2)} kgCO2e`,
    `Stress ${formatNumber(item.stress, 3)} MPa`,
    "Boundary: A1-A3 fossil carbon of the steel beam only. Factor 1.55 kgCO2e/kg. Functional unit: one 6 m beam.",
    "Not a whole-life result. Not the diagrid canopy. The curve is this breadth while depth changes.",
    "Carbon and stress move differently. They are not the same objective written twice.",
  ]);
}

function draw() {
  if (lab === "design") drawDesign();
  else if (lab === "feasible") drawFeasible();
  else if (lab === "gradient") drawGradient();
  else if (lab === "sampling") drawSampling();
  else if (lab === "sensitivity") drawSensitivity();
  else if (lab === "monte-carlo") drawMonteCarlo();
  else if (lab === "gaussian") drawGaussian();
  else if (lab === "grouped") drawGrouped();
  else if (lab === "coverage") drawCoverage();
  else if (lab === "acquisition") drawAcquisition();
  else if (lab === "pareto") drawPareto();
  else if (lab === "nsga") drawNsga();
  else if (lab === "reliability") drawReliability();
  else if (lab === "carbon") drawCarbon();
  else say(["This laboratory has no calculation."]);
}

if (plot && readout) listen();

if (typeof document !== "undefined") mountLaboratory(document);
