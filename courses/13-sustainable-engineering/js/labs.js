/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser teaching calculations. Not NumPy, not an EPD database. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  BAR_FACTOR,
  CONCRETE_FACTOR,
  COATING_FACTOR,
  D_STEEL,
  EOL_FACTOR,
  LIVE_N_PER_M,
  RC_BAR_AREA_M2,
  RC_BREADTH_M,
  RC_D_EFF_M,
  RC_DEPTH_M,
  RHO_CONCRETE,
  RHO_STEEL,
  SPAN_M,
  STEEL_AREA_M2,
  STEEL_FACTOR,
  STEEL_I_M4,
  STEEL_Y_M,
  TRANSPORT_FACTOR,
  barMassKg,
  breakEvenSteelFactor,
  browserShocks,
  concreteVolumeM3,
  formatNumber,
  rcModules,
  rcResponse,
  replacements,
  steelMassKg,
  steelModules,
  steelResponse,
} from "./lca.js";

const INK = "#ecebe8";
const CYAN = "#22d3ee";
const SAND = "#c6b59a";
const GREY = "#9aa3ab";

function num(id, fallback) {
  const node = document.getElementById(id);
  const value = node ? Number(node.value) : fallback;
  return Number.isFinite(value) ? value : fallback;
}

function checked(id) {
  const node = document.getElementById(id);
  return Boolean(node && node.checked);
}

function write(text) {
  const node = document.getElementById("readout");
  if (node) node.textContent = text;
}

function svg() {
  return document.getElementById("plot");
}

function bars(pairs) {
  const board = svg();
  if (!board) return;
  const width = 640;
  const height = 280;
  const max = Math.max(...pairs.map((pair) => Math.abs(pair.value)), 1);
  const gap = width / (pairs.length + 1);
  const marks = pairs.map((pair, index) => {
    const h = Math.abs(pair.value) / max * 180;
    const x = gap * (index + 0.5);
    const y = pair.value >= 0 ? 220 - h : 220;
    return `<rect x="${x}" y="${y}" width="28" height="${h}" fill="${pair.color}" stroke="${INK}"></rect>
      <text x="${x + 14}" y="248" fill="${INK}" font-size="12" text-anchor="middle">${pair.label}</text>`;
  }).join("");
  board.innerHTML = `<line x1="24" y1="220" x2="616" y2="220" stroke="${GREY}"></line>${marks}`;
}

function functional() {
  const steelKg = num("steel-kg", 211.95);
  const concreteKg = num("concrete-kg", 2592);
  const steelMember = steelKg * STEEL_FACTOR;
  const concreteMember = concreteKg * (CONCRETE_FACTOR / RHO_CONCRETE);
  const perKgConcreteWins = CONCRETE_FACTOR / RHO_CONCRETE < STEEL_FACTOR;
  const memberSteelWins = steelMember < concreteMember;
  write([
    `Synthetic steel factor ${STEEL_FACTOR} kgCO2e/kg.`,
    `Synthetic concrete factor ${(CONCRETE_FACTOR / RHO_CONCRETE).toFixed(4)} kgCO2e/kg.`,
    `This steel mass gives ${formatNumber(steelMember, 2)} kgCO2e.`,
    `This concrete mass gives ${formatNumber(concreteMember, 2)} kgCO2e.`,
    perKgConcreteWins && memberSteelWins
      ? "Per kilogram, concrete is lower. For these masses, steel is lower. The rankings disagree."
      : "Read both rankings before you name a winner.",
    "Factors are synthetic. This is not an industry comparison.",
  ].join("\n"));
  bars([
    { label: "steel/kg", value: STEEL_FACTOR, color: SAND },
    { label: "conc/kg", value: CONCRETE_FACTOR / RHO_CONCRETE, color: GREY },
    { label: "steel", value: steelMember / 100, color: CYAN },
    { label: "conc", value: concreteMember / 100, color: GREY },
  ]);
}

function boundary() {
  const mode = document.getElementById("boundary")?.value || "member";
  const steel = steelModules(STEEL_AREA_M2, num("distance", 80));
  const rc = rcModules(RC_BREADTH_M, RC_DEPTH_M, RC_BAR_AREA_M2, num("distance", 80));
  let left = steel.aToC;
  let right = rc.aToC;
  let name = "A to C, Module D excluded";
  if (mode === "gate") {
    left = steel.a1a3;
    right = rc.a1a3;
    name = "A1-A3 only";
  } else if (mode === "folded") {
    left = steel.folded;
    right = rc.folded;
    name = "A to C plus D, not the reported result";
  } else if (mode === "kilogram") {
    left = STEEL_FACTOR;
    right = CONCRETE_FACTOR / RHO_CONCRETE;
    name = "per kilogram, not the functional unit";
  }
  const winner = left === right ? "tie" : left < right ? "steel lower" : "concrete lower";
  write(`${name}\nSteel ${formatNumber(left, 3)}\nConcrete ${formatNumber(right, 3)}\n${winner}`);
  bars([
    { label: "steel", value: left, color: CYAN },
    { label: "concrete", value: right, color: GREY },
  ]);
}

function modules() {
  const distance = num("distance", 80);
  const steel = steelModules(STEEL_AREA_M2, distance);
  const rows = [
    ["A1-A3", steel.a1a3],
    ["A4", steel.a4],
    ["A5", steel.a5],
    ["B4", steel.b4],
    ["C", steel.cStage],
  ];
  write(`Steel member at ${formatNumber(distance, 1)} km.\n` +
    rows.map(([label, value]) => `${label} ${formatNumber(value, 3)} kgCO2e`).join("\n") +
    `\nA to C ${formatNumber(steel.aToC, 3)} kgCO2e\nModule D ${formatNumber(steel.dStage, 3)} kgCO2e, not added.`);
  bars(rows.map(([label, value]) => ({ label, value, color: CYAN })).concat([
    { label: "D", value: steel.dStage, color: SAND },
  ]));
}

function epd() {
  const perTonne = num("per-tonne", 2000);
  const tonnes = num("tonnes", 0.21195);
  const perKg = perTonne / 1000;
  write([
    `Declared factor ${formatNumber(perTonne, 3)} kgCO2e per tonne.`,
    `Same factor ${formatNumber(perKg, 6)} kgCO2e/kg.`,
    `${formatNumber(tonnes, 5)} t gives ${formatNumber(tonnes * perTonne, 3)} kgCO2e.`,
    "This converts a declared unit. It does not make the number an EPD, and it is not the capstone claim.",
  ].join("\n"));
  bars([{ label: "kgCO2e", value: tonnes * perTonne, color: CYAN }]);
}

function quantities() {
  const breadth = num("breadth", 0.3);
  const depth = num("depth", 0.6);
  const barArea = num("bars", 0.0018);
  const area = num("area", 0.0045);
  const volume = concreteVolumeM3(breadth, depth);
  write([
    `Concrete volume ${formatNumber(volume, 4)} m3.`,
    `Concrete mass ${formatNumber(RHO_CONCRETE * volume, 2)} kg.`,
    `Bar mass ${formatNumber(barMassKg(barArea), 3)} kg.`,
    `Steel mass ${formatNumber(steelMassKg(area), 3)} kg.`,
    "Waste is not inside these placed masses.",
  ].join("\n"));
  bars([
    { label: "conc", value: RHO_CONCRETE * volume, color: GREY },
    { label: "bar", value: barMassKg(barArea), color: SAND },
    { label: "steel", value: steelMassKg(area), color: CYAN },
  ]);
}

function a1a3() {
  const quantity = num("quantity", 211.95);
  const factor = num("factor", 2);
  const impact = quantity * factor;
  write(`A1-A3 = ${formatNumber(quantity, 3)} x ${formatNumber(factor, 4)} = ${formatNumber(impact, 3)} kgCO2e.\nThis product is not a whole-life result. The factor is whatever you typed. A typed factor is not an EPD.`);
  bars([{ label: "A1-A3", value: impact, color: CYAN }]);
}

function transport() {
  const mass = num("mass", 216.189);
  const distance = num("distance", 80);
  const impact = mass * distance * TRANSPORT_FACTOR;
  write(`A4 = ${formatNumber(mass, 3)} kg x ${formatNumber(distance, 1)} km x ${TRANSPORT_FACTOR} = ${formatNumber(impact, 4)} kgCO2e.\nThe factor is synthetic: 120 gCO2e per tonne-kilometre. Vehicle and load factor are unspecified.`);
  bars([{ label: "A4", value: impact, color: CYAN }]);
}

function replacement() {
  const study = num("study", 50);
  const service = num("service", 25);
  const coating = num("coating", 8);
  let times = 0;
  let note = "Enter a positive service life.";
  if (study > 0 && service > 0) {
    times = replacements(study, service);
    note = `${times} replacement(s). B4 = ${formatNumber(times * coating * COATING_FACTOR, 3)} kgCO2e.`;
  }
  write(`${note}\nB4 is the coating product stage counted again. It is not operational energy.`);
  bars([{ label: "B4", value: times * coating * COATING_FACTOR, color: CYAN }]);
}

function endOfLife() {
  const mass = num("mass", 211.95);
  const cStage = mass * EOL_FACTOR;
  const dStage = mass * D_STEEL;
  const reported = 100 + cStage;
  write([
    `C, one lumped process, ${formatNumber(cStage, 3)} kgCO2e.`,
    `Module D ${formatNumber(dStage, 3)} kgCO2e.`,
    `A reported sum that already contains 100 kgCO2e of earlier modules stays ${formatNumber(reported, 3)}.`,
    `Folding D would show ${formatNumber(reported + dStage, 3)}. That fold is not the result.`,
  ].join("\n"));
  bars([
    { label: "C", value: cStage, color: CYAN },
    { label: "D", value: dStage, color: SAND },
  ]);
}

function inventory() {
  const steel = steelModules(num("area", STEEL_AREA_M2), 80);
  const rc = rcModules(num("breadth", RC_BREADTH_M), num("depth", RC_DEPTH_M), num("bars", RC_BAR_AREA_M2), 80);
  write([
    `Steel A1-A3 ${formatNumber(steel.a1a3, 3)} kgCO2e from ${formatNumber(steel.mass, 3)} kg.`,
    `Concrete plus bar A1-A3 ${formatNumber(rc.a1a3, 3)} kgCO2e.`,
    "Same synthetic factors. No manufacturing route is identified. Do not treat the lower number as a market result.",
  ].join("\n"));
  bars([
    { label: "steel", value: steel.a1a3, color: CYAN },
    { label: "rc", value: rc.a1a3, color: GREY },
  ]);
}

function equivalence() {
  const area = num("area", STEEL_AREA_M2);
  const inertia = num("inertia", STEEL_I_M4);
  const y = num("fibre", STEEL_Y_M);
  const response = steelResponse(area, inertia, y);
  const life = steelModules(area, 80);
  const rc = rcResponse();
  const rcLife = rcModules(RC_BREADTH_M, RC_DEPTH_M, RC_BAR_AREA_M2, 80);
  const gate = response.feasible
    ? "This steel section passes the classroom checks."
    : "This steel section fails a classroom check. Its carbon is not an accepted design.";
  let decision = "No feasible steel section is on the controls.";
  if (response.feasible && rc.feasible) {
    decision = life.aToC < rcLife.aToC
      ? "Among these two feasible members, steel has the lower A-to-C."
      : "Among these two feasible members, reinforced concrete has the lower A-to-C.";
  }
  write([
    `Stress ${formatNumber(response.stress, 3)} MPa. Limit 120 MPa.`,
    `Deflection ${formatNumber(response.deflection * 1000, 3)} mm. Limit ${formatNumber(SPAN_M / 250 * 1000, 2)} mm.`,
    `A to C ${formatNumber(life.aToC, 3)} kgCO2e.`,
    gate,
    decision,
    "The reinforced-concrete member on this page stays at the reference section.",
  ].join("\n"));
  bars([
    { label: "stress", value: response.stress, color: response.feasible ? CYAN : SAND },
    { label: "carbon", value: life.aToC, color: response.feasible ? CYAN : SAND },
  ]);
}

function monteCarlo() {
  const draws = Math.max(20, Math.min(400, Math.round(num("draws", 200))));
  const sigma = num("sigma", 0.15);
  const shocks = browserShocks(13, draws, sigma);
  const totals = shocks.map((shock) => 211.95 * 2 * shock);
  totals.sort((a, b) => a - b);
  const pick = (p) => totals[Math.min(totals.length - 1, Math.max(0, Math.floor(p * (totals.length - 1))))];
  write([
    `Browser generator, seed 13, ${draws} draws, sigma ${formatNumber(sigma, 3)}.`,
    `5 percent ${formatNumber(pick(0.05), 2)} kgCO2e.`,
    `50 percent ${formatNumber(pick(0.5), 2)} kgCO2e.`,
    `95 percent ${formatNumber(pick(0.95), 2)} kgCO2e.`,
    "This is not the NumPy quantile in project/results.json. Concrete is not in this draw.",
  ].join("\n"));
  bars([
    { label: "p05", value: pick(0.05), color: GREY },
    { label: "p50", value: pick(0.5), color: CYAN },
    { label: "p95", value: pick(0.95), color: SAND },
  ]);
}

function sensitivity() {
  const factor = num("factor", 2);
  const distance = num("distance", 80);
  const mass = steelMassKg(STEEL_AREA_M2);
  const base = steelModules(STEEL_AREA_M2, distance);
  const other = base.aToC - mass * 1.02 * STEEL_FACTOR;
  const steel = other + mass * 1.02 * factor;
  const rc = rcModules(RC_BREADTH_M, RC_DEPTH_M, RC_BAR_AREA_M2, distance).aToC;
  const even = breakEvenSteelFactor(distance);
  const winner = steel < rc ? "steel lower" : steel > rc ? "concrete lower" : "tie";
  write([
    `Steel A-to-C at factor ${formatNumber(factor, 3)} is ${formatNumber(steel, 3)} kgCO2e.`,
    `Concrete A-to-C is ${formatNumber(rc, 3)} kgCO2e.`,
    `The steel factor that matches is ${formatNumber(even, 3)} kgCO2e/kg.`,
    winner,
    "Module D is not in either total.",
  ].join("\n"));
  bars([
    { label: "steel", value: steel, color: CYAN },
    { label: "rc", value: rc, color: GREY },
  ]);
}

function tradeoff() {
  const depth = num("depth", 0.3);
  const breadth = 0.1;
  const area = breadth * depth;
  const inertia = breadth * depth ** 3 / 12;
  const y = depth / 2;
  const response = steelResponse(area, inertia, y);
  const life = steelModules(area, 80);
  const samples = [];
  for (let step = 8; step <= 40; step += 1) {
    const trial = step / 100;
    const trialArea = breadth * trial;
    const trialI = breadth * trial ** 3 / 12;
    const trialResponse = steelResponse(trialArea, trialI, trial / 2);
    samples.push({ depth: trial, carbon: steelModules(trialArea, 80).aToC, feasible: trialResponse.feasible });
  }
  const feasible = samples.filter((row) => row.feasible);
  const cheapest = feasible.reduce((best, row) => (row.carbon < best.carbon ? row : best), feasible[0]);
  const shallow = samples[0];
  write([
    `Rectangular sweep, breadth fixed at 0.10 m. This is not the reference section.`,
    `Depth ${formatNumber(depth, 3)} m gives stress ${formatNumber(response.stress, 2)} MPa and A-to-C ${formatNumber(life.aToC, 2)} kgCO2e.`,
    response.feasible ? "This depth passes the classroom steel checks." : "This depth fails a classroom check. Lower carbon does not make it a design.",
    cheapest ? `Lowest feasible A-to-C on the sweep is ${formatNumber(cheapest.carbon, 2)} kgCO2e at depth ${formatNumber(cheapest.depth, 2)} m.` : "No feasible depth is on this sweep.",
    `The shallow end, depth ${formatNumber(shallow.depth, 2)} m, is ${shallow.feasible ? "feasible" : "infeasible"} at ${formatNumber(shallow.carbon, 2)} kgCO2e.`,
    `Live load remains ${LIVE_N_PER_M} N/m.`,
  ].join("\n"));
  const board = svg();
  if (!board) return;
  const max = Math.max(...samples.map((row) => row.carbon));
  const marks = samples.map((row, index) => {
    const h = row.carbon / max * 180;
    const x = 20 + index * 15;
    return `<rect x="${x}" y="${220 - h}" width="10" height="${h}" fill="${row.feasible ? CYAN : SAND}"></rect>`;
  }).join("");
  board.innerHTML = `<line x1="16" y1="220" x2="620" y2="220" stroke="${GREY}"></line>${marks}`;
}

const DRAW = {
  functional,
  boundary,
  modules,
  epd,
  quantities,
  a1a3,
  transport,
  replacement,
  "end-of-life": endOfLife,
  inventory,
  equivalence,
  "monte-carlo": monteCarlo,
  sensitivity,
  tradeoff,
};

function boot() {
  const draw = DRAW[document.body.dataset.lab];
  if (!draw) return;
  document.querySelectorAll("[data-sync]").forEach((range) => {
    const target = document.getElementById(range.dataset.sync);
    if (!target) return;
    range.addEventListener("input", () => {
      target.value = range.value;
    });
    target.addEventListener("input", () => {
      range.value = target.value;
    });
  });
  const update = () => draw();
  document.querySelectorAll("input, select").forEach((node) => {
    node.addEventListener("input", update);
    node.addEventListener("change", update);
  });
  update();
}

if (typeof document !== "undefined") boot();

if (typeof document !== "undefined") mountLaboratory(document);
