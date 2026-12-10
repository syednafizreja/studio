/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Homepage drawing of the Course 14 teaching beam.
   Numbers come from courses/14 js/repro.js. */

import {
  DEFAULTS,
  midspanDeflectionClosedM,
  midspanMomentNm,
  midspanStressPa,
  reactionsN,
} from "../../courses/14-research-software-reproducibility/js/repro.js";

export const BEAM_LOAD_MIN = 1000;
export const BEAM_LOAD_MAX = 30000;
export const BEAM_LOAD_STEP = 500;
export const BEAM_LOAD_DEFAULT = DEFAULTS.load_N_per_m;

const PUBLISHED_DEFLECTION_M = 8 / 525;

export function teachingConfig(loadNPerM = BEAM_LOAD_DEFAULT) {
  return { ...DEFAULTS, load_N_per_m: loadNPerM };
}

export function downwardDeflectionM(config, x) {
  const w = config.load_N_per_m;
  const length = config.span_m;
  const ei = config.elastic_modulus_Pa * config.second_moment_m4;
  return (w * x * (length ** 3 - 2 * length * x * x + x ** 3)) / (24 * ei);
}

export function saggingMomentNm(config, x) {
  const reaction = (config.load_N_per_m * config.span_m) / 2;
  return reaction * x - (config.load_N_per_m * x * x) / 2;
}

export function beamState(loadNPerM = BEAM_LOAD_DEFAULT) {
  const config = teachingConfig(loadNPerM);
  const [left, right] = reactionsN(config.span_m, config.load_N_per_m);
  const moment = midspanMomentNm(config.span_m, config.load_N_per_m);
  const stress = midspanStressPa(config);
  const deflection = midspanDeflectionClosedM(config);
  return { config, left, right, moment, stress, deflection };
}

function trim(value, digits) {
  return value.toLocaleString("en-GB", { maximumFractionDigits: digits, minimumFractionDigits: 0 });
}

export function formatNewton(value) {
  const abs = Math.abs(value);
  const sign = value < 0 ? "-" : "";
  if (abs >= 1000) return `${sign}${trim(abs / 1000, 3)} kN`;
  return `${sign}${trim(abs, 1)} N`;
}

export function formatMoment(value) {
  const abs = Math.abs(value);
  const sign = value < 0 ? "-" : "";
  if (abs >= 1000) return `${sign}${trim(abs / 1000, 3)} kN m`;
  return `${sign}${trim(abs, 1)} N m`;
}

export function formatStressMPa(pascals) {
  return `${trim(pascals / 1e6, 3)} MPa`;
}

export function beamNote(loadNPerM = BEAM_LOAD_DEFAULT) {
  const state = beamState(loadNPerM);
  const kn = trim(state.config.load_N_per_m / 1000, 3);
  return `Load ${kn} kN/m. Midspan moment ${formatMoment(state.moment)}. Span stays ${state.config.span_m} m. The moment follows M = w L\u00b2 / 8.`;
}

export function formatDeflection(metres) {
  const mm = metres * 1000;
  const published = Math.abs(metres - PUBLISHED_DEFLECTION_M) < 1e-12;
  const decimal = `${trim(mm, 3)} mm downward`;
  return published ? `${decimal} (8/525 m)` : decimal;
}

function esc(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

export function beamSvg(loadNPerM = BEAM_LOAD_DEFAULT) {
  const state = beamState(loadNPerM);
  const { config } = state;
  const length = config.span_m;
  const x0 = 72;
  const x1 = 430;
  const yBeam = 148;
  const width = x1 - x0;
  const mid = downwardDeflectionM(config, length / 2);
  const reference = downwardDeflectionM(teachingConfig(BEAM_LOAD_DEFAULT), length / 2);
  const drop = Math.max(18, Math.min(86, 62 * (mid / reference)));
  const samples = 32;
  const points = [];
  for (let i = 0; i <= samples; i += 1) {
    const x = (length * i) / samples;
    const v = downwardDeflectionM(config, x);
    points.push(`${(x0 + (width * x) / length).toFixed(2)},${(yBeam + drop * (v / mid)).toFixed(2)}`);
  }
  const momentPeak = state.moment || 1;
  const chart = [];
  const c0 = 468;
  const c1 = 648;
  const base = 188;
  const top = 48;
  for (let i = 0; i <= samples; i += 1) {
    const x = (length * i) / samples;
    const moment = saggingMomentNm(config, x);
    const px = c0 + ((c1 - c0) * x) / length;
    const py = base - ((base - top) * moment) / momentPeak;
    chart.push(`${px.toFixed(2)},${py.toFixed(2)}`);
  }
  const loadLabel = `${trim(config.load_N_per_m / 1000, 3)} kN/m`;
  const reaction = formatNewton(state.left);
  return `<svg class="beam-svg" viewBox="0 0 680 268" role="img" aria-labelledby="beam-title beam-desc">
    <title id="beam-title">Simply supported beam with a uniform load</title>
    <desc id="beam-desc">A pin at the left and a roller at the right carry a uniform downward load. Upward reactions balance the load. A dashed curve is the downward displacement, exaggerated so it can be seen. A second plot is the sagging moment. Educational closed form, not a measured structure.</desc>
    <rect x="8" y="8" width="664" height="252" fill="none" stroke="#2c3b48"/>
    <g class="plate-system">
    <text x="72" y="32" fill="#c5d2dc" font-family="Consolas, ui-monospace, monospace" font-size="12">Physical system</text>
    <line x1="${x0}" y1="${yBeam}" x2="${x1}" y2="${yBeam}" stroke="#e7eef3" stroke-width="3"/>
    <path d="${points.map((point, index) => `${index === 0 ? "M" : "L"}${point}`).join(" ")}" fill="none" stroke="#67e8f9" stroke-width="2" stroke-dasharray="5 4"/>
    <path d="M${x0} ${yBeam + 8} l-14 22 h28 z" fill="none" stroke="#e7eef3" stroke-width="1.6"/>
    <path d="M${x0 - 22} ${yBeam + 36} h44 M${x0 - 16} ${yBeam + 42} h32" fill="none" stroke="#e7eef3" stroke-width="1.4"/>
    <path d="M${x1} ${yBeam + 8} l-14 22 h28 z" fill="none" stroke="#e7eef3" stroke-width="1.6"/>
    <circle cx="${x1}" cy="${yBeam + 36}" r="5" fill="none" stroke="#e7eef3" stroke-width="1.6"/>
    <path d="M${x1 - 18} ${yBeam + 46} h36" fill="none" stroke="#e7eef3" stroke-width="1.4"/>
    ${[0.12, 0.28, 0.44, 0.6, 0.76, 0.88].map((t) => {
      const x = x0 + width * t;
      return `<line x1="${x}" y1="58" x2="${x}" y2="132" stroke="#fdba74" stroke-width="1.6"/><path d="M${x - 4} 124 l4 10 4-10" fill="none" stroke="#fdba74" stroke-width="1.6"/>`;
    }).join("")}
    <text x="${(x0 + x1) / 2}" y="52" text-anchor="middle" fill="#fdba74" font-family="Consolas, ui-monospace, monospace" font-size="12">load ${esc(loadLabel)}</text>
    <line x1="${x0}" y1="${yBeam + 62}" x2="${x0}" y2="${yBeam + 18}" stroke="#5eead4" stroke-width="1.8"/>
    <path d="M${x0 - 5} ${yBeam + 28} l5-10 5 10" fill="none" stroke="#5eead4" stroke-width="1.8"/>
    <text x="${x0 + 54}" y="228" text-anchor="start" fill="#5eead4" font-family="Consolas, ui-monospace, monospace" font-size="11">reaction ${esc(reaction)}</text>
    <line x1="${x1}" y1="${yBeam + 70}" x2="${x1}" y2="${yBeam + 28}" stroke="#5eead4" stroke-width="1.8"/>
    <path d="M${x1 - 5} ${yBeam + 38} l5-10 5 10" fill="none" stroke="#5eead4" stroke-width="1.8"/>
    <text x="${(x0 + x1) / 2}" y="248" text-anchor="middle" fill="#67e8f9" font-family="Consolas, ui-monospace, monospace" font-size="11">deflection, exaggerated</text>
    <text x="64" y="248" fill="#c5d2dc" font-family="Consolas, ui-monospace, monospace" font-size="11">pin</text>
    <text x="392" y="248" fill="#c5d2dc" font-family="Consolas, ui-monospace, monospace" font-size="11">roller</text>
    </g>
    <g class="plate-moment">
    <text x="468" y="32" fill="#c5d2dc" font-family="Consolas, ui-monospace, monospace" font-size="12">Sagging moment</text>
    <line x1="${c0}" y1="${base}" x2="${c1}" y2="${base}" stroke="#c5d2dc" stroke-width="1"/>
    <line x1="${c0}" y1="${base}" x2="${c0}" y2="${top - 8}" stroke="#c5d2dc" stroke-width="1"/>
    <text x="${c0 + 8}" y="${top + 4}" fill="#c5d2dc" font-family="Consolas, ui-monospace, monospace" font-size="11">M</text>
    <text x="${c1 - 8}" y="${base + 16}" fill="#c5d2dc" font-family="Consolas, ui-monospace, monospace" font-size="11">x</text>
    <path d="${chart.map((point, index) => `${index === 0 ? "M" : "L"}${point}`).join(" ")}" fill="none" stroke="#93c5fd" stroke-width="2"/>
    <text x="${(c0 + c1) / 2}" y="${top + 28}" text-anchor="middle" fill="#93c5fd" font-family="Consolas, ui-monospace, monospace" font-size="11">${esc(formatMoment(state.moment))} at midspan</text>
    </g>
  </svg>`;
}

export function readoutList(loadNPerM = BEAM_LOAD_DEFAULT) {
  const state = beamState(loadNPerM);
  const rows = [
    ["Left reaction", formatNewton(state.left)],
    ["Right reaction", formatNewton(state.right)],
    ["Midspan moment", formatMoment(state.moment)],
    ["Bending stress", formatStressMPa(state.stress)],
    ["Downward deflection", formatDeflection(state.deflection)],
  ];
  return `<dl class="readout">${rows.map(([name, value]) => `<div><dt>${name}</dt><dd>${esc(value)}</dd></div>`).join("")}</dl>`;
}
