/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   The same equations are in python/foundations.py.
   Angle convention: theta is measured from the positive x-axis,
   anticlockwise, in degrees. Positive x points right. Positive y points up.
   In 3D, positive z points toward the reader. Azimuth is measured in the
   horizontal xz plane from +x toward +z. Elevation is measured from that
   horizontal plane toward +y. */

export const G_M_S2 = 9.81;
export const RESIDUAL_TOL_KN = 5e-4;
export const DRAW_KN_TO_UNIT = 0.25;
export const DRAW_AXIS = 5;

const FAMILY = {
  N: "force",
  kN: "force",
  m: "length",
  mm: "length",
  kg: "mass",
  g: "mass",
  s: "time",
};

const TO_SI = {
  N: 1,
  kN: 1000,
  m: 1,
  mm: 0.001,
  kg: 1,
  g: 0.001,
  s: 1,
};

export function assertFiniteNumber(name, value) {
  if (typeof value !== "number" || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number`);
  }
}

export function toRad(degrees) {
  assertFiniteNumber("degrees", degrees);
  return (degrees * Math.PI) / 180;
}

export function toDeg(radians) {
  assertFiniteNumber("radians", radians);
  return (radians * 180) / Math.PI;
}

export function vec(x, y, z = 0) {
  assertFiniteNumber("x", x);
  assertFiniteNumber("y", y);
  assertFiniteNumber("z", z);
  return { x, y, z };
}

export function asVec(value) {
  if (!value || typeof value !== "object") {
    throw new TypeError("a vector needs x, y, and z");
  }
  return vec(value.x, value.y, value.z ?? 0);
}

export function magnitude(value) {
  const v = asVec(value);
  return Math.hypot(v.x, v.y, v.z);
}

export function add(a, b) {
  const left = asVec(a);
  const right = asVec(b);
  return vec(left.x + right.x, left.y + right.y, left.z + right.z);
}

export function sub(a, b) {
  const left = asVec(a);
  const right = asVec(b);
  return vec(left.x - right.x, left.y - right.y, left.z - right.z);
}

export function scale(value, factor) {
  assertFiniteNumber("factor", factor);
  const v = asVec(value);
  return vec(v.x * factor, v.y * factor, v.z * factor);
}

export function sum(vectors) {
  if (!Array.isArray(vectors)) throw new TypeError("vectors must be a list");
  return vectors.reduce((acc, item) => add(acc, item), vec(0, 0, 0));
}

export function dot(a, b) {
  const left = asVec(a);
  const right = asVec(b);
  return left.x * right.x + left.y * right.y + left.z * right.z;
}

export function unit(value) {
  const v = asVec(value);
  const length = magnitude(v);
  if (length === 0) throw new RangeError("a zero vector has no direction");
  return scale(v, 1 / length);
}

export function components2d(force, thetaDeg) {
  assertFiniteNumber("force", force);
  const t = toRad(thetaDeg);
  return vec(force * Math.cos(t), force * Math.sin(t), 0);
}

export function components3d(force, azimuthDeg, elevationDeg) {
  assertFiniteNumber("force", force);
  const azimuth = toRad(azimuthDeg);
  const elevation = toRad(elevationDeg);
  const horizontal = force * Math.cos(elevation);
  return vec(
    horizontal * Math.cos(azimuth),
    force * Math.sin(elevation),
    horizontal * Math.sin(azimuth),
  );
}

export function direction2d(value) {
  const v = asVec(value);
  if (magnitude(v) === 0) return null;
  return toDeg(Math.atan2(v.y, v.x));
}

export function direction3d(value) {
  const v = asVec(value);
  const horizontal = Math.hypot(v.x, v.z);
  const elevationDeg = toDeg(Math.atan2(v.y, horizontal));
  if (magnitude(v) === 0) return { azimuthDeg: null, elevationDeg: null };
  if (horizontal < 1e-12) return { azimuthDeg: null, elevationDeg };
  return { azimuthDeg: toDeg(Math.atan2(v.z, v.x)), elevationDeg };
}

export function convertUnit(value, from, to) {
  assertFiniteNumber("value", value);
  if (!FAMILY[from] || !FAMILY[to]) {
    throw new Error(`unknown unit ${!FAMILY[from] ? from : to}`);
  }
  if (FAMILY[from] !== FAMILY[to]) {
    throw new Error(`cannot convert ${from} to ${to}`);
  }
  return (value * TO_SI[from]) / TO_SI[to];
}

export function addQuantities(terms) {
  if (!Array.isArray(terms) || terms.length === 0) {
    throw new RangeError("nothing to add");
  }
  const unit = terms[0].unit;
  if (!FAMILY[unit]) throw new Error(`unknown unit ${unit}`);
  let total = 0;
  for (const term of terms) {
    assertFiniteNumber("value", term.value);
    if (term.unit !== unit) throw new Error(`cannot add ${term.unit} to ${unit}`);
    total += term.value;
  }
  return { value: total, unit };
}

export function weightN(massKg, g = G_M_S2) {
  assertFiniteNumber("massKg", massKg);
  assertFiniteNumber("g", g);
  if (massKg < 0) throw new RangeError("mass cannot be negative");
  if (!(g > 0)) throw new RangeError("g must be positive");
  return massKg * g;
}

export function scientificParts(value) {
  assertFiniteNumber("value", value);
  if (value === 0) return { mantissa: 0, exponent: 0 };
  const sign = value < 0 ? -1 : 1;
  const abs = Math.abs(value);
  let exponent = Math.floor(Math.log10(abs));
  let mantissa = abs / 10 ** exponent;
  if (mantissa >= 9.999999999) {
    mantissa /= 10;
    exponent += 1;
  }
  if (mantissa < 1) {
    mantissa *= 10;
    exponent -= 1;
  }
  return { mantissa: sign * mantissa, exponent };
}

export function roundTo(value, digits = 3) {
  assertFiniteNumber("value", value);
  if (!Number.isInteger(digits) || digits < 0 || digits > 12) {
    throw new RangeError("digits must be an integer from 0 to 12");
  }
  const scaleFactor = 10 ** digits;
  const rounded = Math.round(value * scaleFactor) / scaleFactor;
  return Object.is(rounded, -0) ? 0 : rounded;
}

export function formatForce(value, digits = 3) {
  return roundTo(value, digits).toFixed(digits);
}

export function formatScientific(value, digits = 1) {
  const parts = scientificParts(value);
  return `${formatForce(parts.mantissa, digits)} × 10^${parts.exponent}`;
}

const FORCE_TEXT = /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/;

export function parseForce(text) {
  if (typeof text !== "string") throw new TypeError("enter the digits of the number");
  const trimmed = text.trim();
  if (!FORCE_TEXT.test(trimmed)) {
    throw new Error("enter a number, such as 10 or -2.5");
  }
  const value = Number(trimmed);
  if (!Number.isFinite(value)) throw new Error("enter a finite number");
  return value;
}

export function verbalCableAngles({ aboveNegativeXDeg, abovePositiveXDeg }) {
  assertFiniteNumber("aboveNegativeXDeg", aboveNegativeXDeg);
  assertFiniteNumber("abovePositiveXDeg", abovePositiveXDeg);
  if (!(aboveNegativeXDeg >= 0 && aboveNegativeXDeg < 180)) {
    throw new RangeError("the rise above the negative horizontal must be from 0 up to, but not including, 180 degrees");
  }
  if (!(abovePositiveXDeg >= 0 && abovePositiveXDeg < 180)) {
    throw new RangeError("the rise above the positive horizontal must be from 0 up to, but not including, 180 degrees");
  }
  return {
    thetaADeg: 180 - aboveNegativeXDeg,
    thetaBDeg: abovePositiveXDeg,
  };
}

export function twoCableJoint({ loadKN, thetaADeg, thetaBDeg }) {
  assertFiniteNumber("loadKN", loadKN);
  assertFiniteNumber("thetaADeg", thetaADeg);
  assertFiniteNumber("thetaBDeg", thetaBDeg);
  if (loadKN < 0) throw new RangeError("loadKN is the downward load and cannot be negative");
  const thetaA = toRad(thetaADeg);
  const thetaB = toRad(thetaBDeg);
  const cosA = Math.cos(thetaA);
  const sinA = Math.sin(thetaA);
  const cosB = Math.cos(thetaB);
  const sinB = Math.sin(thetaB);
  const det = cosA * sinB - cosB * sinA;
  if (Math.abs(det) < 1e-12) {
    throw new RangeError("the two directions are parallel, so two cables along them cannot balance a general load");
  }
  const tensionA = (-loadKN * cosB) / det;
  const tensionB = (loadKN * cosA) / det;
  const forceA = components2d(tensionA, thetaADeg);
  const forceB = components2d(tensionB, thetaBDeg);
  const load = vec(0, -loadKN, 0);
  const residual = sum([forceA, forceB, load]);
  return {
    tensionA,
    tensionB,
    thetaADeg,
    thetaBDeg,
    forceA,
    forceB,
    load,
    residual,
    residualMagnitude: magnitude(residual),
    det,
  };
}

export const WORKED_JOINT = Object.freeze({
  loadKN: 10,
  aboveNegativeXDeg: 30,
  abovePositiveXDeg: 45,
});

export const MINI_PROJECT = Object.freeze({
  loadKN: 8,
  aboveNegativeXDeg: 40,
  abovePositiveXDeg: 60,
});

export function jointFromWords(spec) {
  const angles = verbalCableAngles(spec);
  return twoCableJoint({ loadKN: spec.loadKN, ...angles });
}

export function workedJoint() {
  return jointFromWords(WORKED_JOINT);
}

export function miniProject() {
  return jointFromWords(MINI_PROJECT);
}

export function cableVerdict(tensionKN) {
  assertFiniteNumber("tensionKN", tensionKN);
  if (tensionKN < -RESIDUAL_TOL_KN) return "compression";
  return "tension";
}

export function systemReport(vectors) {
  const items = vectors.map((value, index) => {
    const components = asVec(value);
    return {
      index,
      name: typeof value.name === "string" ? value.name : `Vector ${index + 1}`,
      components,
      magnitude: magnitude(components),
    };
  });
  const resultant = sum(items.map((item) => item.components));
  return {
    vectors: items,
    resultant,
    resultantMagnitude: magnitude(resultant),
    residual: resultant,
    residualMagnitude: magnitude(resultant),
  };
}

export function drawLength(magnitudeKN) {
  assertFiniteNumber("magnitudeKN", magnitudeKN);
  const raw = Math.abs(magnitudeKN) * DRAW_KN_TO_UNIT;
  return {
    raw,
    clipped: Math.min(raw, DRAW_AXIS),
    clippedForDrawing: raw > DRAW_AXIS + 1e-9,
  };
}

export function componentMeaning(value, axis) {
  const amount = formatForce(value, 3);
  const names = { x: "horizontal", y: "vertical", z: "out-of-plane" };
  const label = names[axis];
  if (!label) throw new Error("axis must be x, y, or z");
  if (Math.abs(value) < RESIDUAL_TOL_KN) {
    return `The ${label} component is ${amount} kN, so at this rounding the force has no ${label} part.`;
  }
  const way = {
    x: value > 0 ? "to the right" : "to the left",
    y: value > 0 ? "upward" : "downward",
    z: value > 0 ? "toward you" : "away from you",
  }[axis];
  return `The ${label} component is ${amount} kN. It points ${way}.`;
}

export function equilibriumMeaning(residualMagnitude) {
  assertFiniteNumber("residualMagnitude", residualMagnitude);
  if (residualMagnitude < RESIDUAL_TOL_KN) {
    return "The residual is below 0.001 kN. In this model the forces cancel. A cancelled sum is not a statement that a structure is safe.";
  }
  return `The residual magnitude is ${formatForce(residualMagnitude, 3)} kN. The forces do not cancel. A particle carrying this unbalanced force would accelerate.`;
}

export function gradeNumeric(entry, expected, tolerance) {
  assertFiniteNumber("expected", expected);
  assertFiniteNumber("tolerance", tolerance);
  if (!(tolerance >= 0)) throw new RangeError("tolerance cannot be negative");
  const got = parseForce(String(entry));
  const diff = Math.abs(got - expected);
  return { ok: diff <= tolerance, got, expected, diff };
}

export const LESSONS = Object.freeze([
  { id: "00", file: "00-entering.html", title: "Entering computational engineering" },
  { id: "01", file: "01-quantities.html", title: "Quantities, units and measurement" },
  { id: "02", file: "02-coordinates.html", title: "Coordinates and vectors" },
  { id: "03", file: "03-components.html", title: "Vector components and trigonometry" },
  { id: "04", file: "04-equilibrium.html", title: "Vector addition and engineering equilibrium" },
  { id: "05", file: "05-python.html", title: "Python from absolute zero" },
  { id: "06", file: "06-first-program.html", title: "Your first engineering calculation in Python" },
  { id: "07", file: "07-verification.html", title: "Verification and engineering judgement" },
  { id: "08", file: "08-mini-project.html", title: "Mini project and oral defence" },
]);
