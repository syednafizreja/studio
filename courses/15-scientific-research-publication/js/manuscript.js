/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Classroom manuscript beam. Same teaching case as Course 14.
   It is not a measured structure. */

export const LESSONS = [
  ["00", "00-question.html", "A question before a manuscript"],
  ["01", "01-evidence.html", "Evidence, units, and a checkable claim"],
  ["02", "02-beam.html", "The teaching beam, written as a manuscript"],
  ["03", "03-limits.html", "The stress the manuscript must not overclaim"],
  ["04", "04-figure.html", "A figure with units and a sign"],
  ["05", "05-citation.html", "A repository is not a paper"],
  ["06", "06-limitations.html", "Limitations that stay in the paragraph"],
  ["07", "07-defence.html", "Defend one claim without offering publication"],
];

export const LOAD_N_PER_M = 12000;
export const SPAN_M = 8;
export const MODULUS_PA = 210e9;
export const INERTIA_M4 = 0.0002;
export const DEPTH_M = 0.3;

export function reactionN(load = LOAD_N_PER_M, span = SPAN_M) {
  return (load * span) / 2;
}

export function momentNm(load = LOAD_N_PER_M, span = SPAN_M) {
  return (load * span * span) / 8;
}

export function stressPa(load = LOAD_N_PER_M, span = SPAN_M, depth = DEPTH_M, inertia = INERTIA_M4) {
  return (momentNm(load, span) * (depth / 2)) / inertia;
}

export function deflectionM(load = LOAD_N_PER_M, span = SPAN_M, modulus = MODULUS_PA, inertia = INERTIA_M4) {
  return (5 * load * span ** 4) / (384 * modulus * inertia);
}

export function snapshot(load = LOAD_N_PER_M, span = SPAN_M) {
  const stress = stressPa(load, span);
  return {
    load_N_per_m: load,
    span_m: span,
    depth_m: DEPTH_M,
    modulus_GPa: MODULUS_PA / 1e9,
    reaction_N: reactionN(load, span),
    moment_Nm: momentNm(load, span),
    stress_MPa: stress / 1e6,
    deflection_m: deflectionM(load, span),
    doubled_reaction_N: reactionN(load * 2, span),
    equal_reactions: 2,
  };
}

export function parseNumber(text) {
  const value = Number(String(text).trim());
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

export function formatNumber(value, digits) {
  return Number(value).toFixed(digits);
}
