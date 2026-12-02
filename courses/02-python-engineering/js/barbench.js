/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   The same relations are in python/barbench.py.
   This file runs in the browser. It does not run Python. */

export const CLASSROOM_LIMIT_MPA = Object.freeze({
  steel: 250,
  aluminium: 150,
  timber: 10,
});

export const STEEL_TIE = Object.freeze({
  name: "T1",
  material: "steel",
  length_m: 2.4,
  width_mm: 20,
  depth_mm: 40,
  force_kN: 25,
  young_GPa: 200,
});

export const LOAD_CASES_KN = Object.freeze([5, 10, 15, 20, 25, 30]);
export const TIE_TABLE_FORCE_KN = Object.freeze([0, 10, 20, 30]);
export const TIE_TABLE_ELONGATION_MM = Object.freeze([0, 0.15, 0.3, 0.45]);
export const SPRING_K1_N_PER_M = 100000;
export const SPRING_K2_N_PER_M = 200000;
export const SPRING_F1_N = 500;
export const SPRING_F2_N = 300;

const FAMILY = {
  N: "force",
  kN: "force",
  m: "length",
  mm: "length",
  Pa: "stress",
  MPa: "stress",
  GPa: "stress",
};

const TO_SI = {
  N: 1,
  kN: 1000,
  m: 1,
  mm: 0.001,
  Pa: 1,
  MPa: 1e6,
  GPa: 1e9,
};

export const LESSONS = Object.freeze([
  { id: "00", file: "00-environment.html", title: "The engineering computing environment" },
  { id: "01", file: "01-variables.html", title: "Variables, types and expressions" },
  { id: "02", file: "02-decisions.html", title: "Decisions and repetition" },
  { id: "03", file: "03-functions.html", title: "Functions and modular programming" },
  { id: "04", file: "04-structures.html", title: "Engineering data structures" },
  { id: "05", file: "05-errors.html", title: "Errors, debugging and defensive programming" },
  { id: "06", file: "06-files.html", title: "Files, engineering data and reproducibility" },
  { id: "07", file: "07-numpy.html", title: "NumPy foundations" },
  { id: "08", file: "08-matplotlib.html", title: "Scientific visualisation with Matplotlib" },
  { id: "09", file: "09-scipy.html", title: "SciPy and numerical computation" },
  { id: "10", file: "10-pandas.html", title: "pandas and engineering datasets" },
  { id: "11", file: "11-testing.html", title: "Automated testing and verification" },
  { id: "12", file: "12-git.html", title: "Git, research projects and reproducibility" },
  { id: "13", file: "13-project.html", title: "Integrated scientific computing project" },
]);

export function finiteNumber(name, value) {
  if (typeof value !== "number" || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number`);
  }
  return value;
}

export function formatNumber(value, digits = 3) {
  const number = finiteNumber("value", value);
  if (!Number.isInteger(digits) || digits < 0 || digits > 12) {
    throw new RangeError("digits must be an integer from 0 to 12");
  }
  const scale = 10 ** digits;
  const scaled = number * scale;
  const rounded = (scaled >= 0 ? Math.floor(scaled + 0.5) : Math.ceil(scaled - 0.5)) / scale;
  const clean = Object.is(rounded, -0) ? 0 : rounded;
  return clean.toFixed(digits);
}

const NUMBER_TEXT = /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/;

export function parseNumber(text) {
  if (typeof text !== "string") throw new TypeError("enter the digits of the number");
  const trimmed = text.trim();
  if (!NUMBER_TEXT.test(trimmed)) throw new Error("enter a number, such as 25 or 0.375");
  const value = Number(trimmed);
  if (!Number.isFinite(value)) throw new Error("enter a finite number");
  return value;
}

export function gradeNumeric(entry, expected, tolerance) {
  finiteNumber("expected", expected);
  finiteNumber("tolerance", tolerance);
  if (!(tolerance >= 0)) throw new RangeError("tolerance cannot be negative");
  const got = parseNumber(String(entry));
  const diff = Math.abs(got - expected);
  return { ok: diff <= tolerance, got, expected, diff };
}

export function convertUnit(value, fromUnit, toUnit) {
  if (!(fromUnit in TO_SI) || !(toUnit in TO_SI)) {
    throw new Error(`unknown unit ${fromUnit} or ${toUnit}`);
  }
  if (FAMILY[fromUnit] !== FAMILY[toUnit]) {
    throw new Error(`cannot convert ${FAMILY[fromUnit]} (${fromUnit}) to ${FAMILY[toUnit]} (${toUnit})`);
  }
  const si = finiteNumber("value", value) * TO_SI[fromUnit];
  return si / TO_SI[toUnit];
}

export function rectangleAreaM2(widthMm, depthMm) {
  const width = finiteNumber("width_mm", widthMm);
  const depth = finiteNumber("depth_mm", depthMm);
  if (width <= 0 || depth <= 0) {
    throw new RangeError("A section area must use positive dimensions. The area is not reported as zero.");
  }
  return (width * depth) / 1_000_000;
}

export function axialStressPa(forceN, areaM2) {
  const force = finiteNumber("force_n", forceN);
  const area = finiteNumber("area_m2", areaM2);
  if (area <= 0) {
    throw new RangeError("A section area must be positive. The stress is not reported as zero.");
  }
  return force / area;
}

export function axialStrain(stressPa, youngPa) {
  const stress = finiteNumber("stress_pa", stressPa);
  const young = finiteNumber("young_pa", youngPa);
  if (young <= 0) {
    throw new RangeError("Young's modulus must be positive. The strain is not reported as zero.");
  }
  return stress / young;
}

export function elongationM(forceN, lengthM, areaM2, youngPa) {
  const length = finiteNumber("length_m", lengthM);
  if (length <= 0) {
    throw new RangeError("Length must be positive. The elongation is not reported as zero.");
  }
  return axialStrain(axialStressPa(forceN, areaM2), youngPa) * length;
}

export function barReport(bar) {
  const length = finiteNumber("length_m", bar.length_m);
  const width = finiteNumber("width_mm", bar.width_mm);
  const depth = finiteNumber("depth_mm", bar.depth_mm);
  const forceKn = finiteNumber("force_kN", bar.force_kN);
  const youngGpa = finiteNumber("young_GPa", bar.young_GPa);
  if (length <= 0) throw new RangeError("Length must be positive.");
  const area = rectangleAreaM2(width, depth);
  const forceN = convertUnit(forceKn, "kN", "N");
  const youngPa = convertUnit(youngGpa, "GPa", "Pa");
  const stressPa = axialStressPa(forceN, area);
  const strain = axialStrain(stressPa, youngPa);
  const change = elongationM(forceN, length, area, youngPa);
  return {
    name: bar.name,
    material: bar.material,
    length_m: length,
    width_mm: width,
    depth_mm: depth,
    force_kN: forceKn,
    force_n: forceN,
    young_GPa: youngGpa,
    young_pa: youngPa,
    area_m2: area,
    area_mm2: width * depth,
    stress_pa: stressPa,
    stress_mpa: convertUnit(stressPa, "Pa", "MPa"),
    strain,
    elongation_m: change,
    elongation_mm: convertUnit(change, "m", "mm"),
  };
}

export function workedTie() {
  return barReport(STEEL_TIE);
}

export function stressesForLoadCases(areaM2, forcesKn) {
  return forcesKn.map((forceKn) => convertUnit(axialStressPa(convertUnit(forceKn, "kN", "N"), areaM2), "Pa", "MPa"));
}

export function forceForElongationN(changeM, lengthM, areaM2, youngPa) {
  const change = finiteNumber("elongation_m", changeM);
  const length = finiteNumber("length_m", lengthM);
  const area = finiteNumber("area_m2", areaM2);
  const young = finiteNumber("young_pa", youngPa);
  if (length <= 0 || area <= 0 || young <= 0) {
    throw new RangeError("length, area, and Young's modulus must be positive");
  }
  return (change * area * young) / length;
}

export function bisection(fn, low, high, tolerance = 1e-9, maxIter = 80) {
  let left = finiteNumber("low", low);
  let right = finiteNumber("high", high);
  const tol = finiteNumber("tolerance", tolerance);
  if (tol <= 0) throw new RangeError("tolerance must be positive");
  if (left > right) {
    const swap = left;
    left = right;
    right = swap;
  }
  let fLeft = finiteNumber("function(low)", fn(left));
  let fRight = finiteNumber("function(high)", fn(right));
  const steps = [];
  if (fLeft === 0) return { root: left, steps };
  if (fRight === 0) return { root: right, steps };
  if (fLeft * fRight > 0) throw new Error("bisection needs the function to change sign on the interval");
  for (let i = 0; i < maxIter; i += 1) {
    const mid = 0.5 * (left + right);
    const fMid = finiteNumber("function(mid)", fn(mid));
    steps.push({ mid, residual: fMid, width: Math.abs(right - left) });
    if (Math.abs(fMid) <= tol || Math.abs(right - left) <= tol) return { root: mid, steps };
    if (fLeft * fMid <= 0) {
      right = mid;
      fRight = fMid;
    } else {
      left = mid;
      fLeft = fMid;
    }
  }
  throw new Error("bisection did not meet the tolerance. The last midpoint is not returned as a success.");
}

export function twoSpringChain(k1, k2, f1, f2) {
  const stiffness1 = finiteNumber("k1_n_per_m", k1);
  const stiffness2 = finiteNumber("k2_n_per_m", k2);
  const force1 = finiteNumber("f1_n", f1);
  const force2 = finiteNumber("f2_n", f2);
  if (stiffness1 <= 0 || stiffness2 <= 0) {
    throw new RangeError("spring stiffness must be positive. A zero stiffness is not a solved displacement of zero.");
  }
  const u1 = (force1 + force2) / stiffness1;
  const u2 = u1 + force2 / stiffness2;
  return {
    u1_m: u1,
    u2_m: u2,
    u1_mm: convertUnit(u1, "m", "mm"),
    u2_mm: convertUnit(u2, "m", "mm"),
    k11: stiffness1 + stiffness2,
    k12: -stiffness2,
    k22: stiffness2,
  };
}

export function conditionNumberSymmetric2x2(a, b, c) {
  const aa = finiteNumber("a", a);
  const bb = finiteNumber("b", b);
  const cc = finiteNumber("c", c);
  const trace = aa + cc;
  const det = aa * cc - bb * bb;
  let gap = trace * trace - 4 * det;
  if (gap < 0 && gap > -1e-12) gap = 0;
  if (gap < 0) throw new Error("this symmetric matrix produced a negative discriminant");
  const root = Math.sqrt(gap);
  const lam1 = 0.5 * (trace + root);
  const lam2 = 0.5 * (trace - root);
  const big = Math.max(Math.abs(lam1), Math.abs(lam2));
  const small = Math.min(Math.abs(lam1), Math.abs(lam2));
  if (small === 0) throw new Error("the matrix is singular. A condition number is not defined for it here.");
  return big / small;
}

export function springConditionNumber() {
  const chain = twoSpringChain(SPRING_K1_N_PER_M, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N);
  return conditionNumberSymmetric2x2(chain.k11, chain.k12, chain.k22);
}

export function governingAreaM2(forceN, lengthM, youngPa, stressLimitPa, elongationLimitM) {
  const force = finiteNumber("force_n", forceN);
  const length = finiteNumber("length_m", lengthM);
  const young = finiteNumber("young_pa", youngPa);
  const stressLimit = finiteNumber("stress_limit_pa", stressLimitPa);
  const elongationLimit = finiteNumber("elongation_limit_m", elongationLimitM);
  if (force < 0) throw new RangeError("this teaching limit uses a tensile force");
  if (length <= 0 || young <= 0 || stressLimit <= 0 || elongationLimit <= 0) {
    throw new RangeError("length, modulus, and both limits must be positive");
  }
  const areaStress = force / stressLimit;
  const areaElongation = (force * length) / (young * elongationLimit);
  const governed = areaElongation >= areaStress ? "elongation" : "stress";
  const chosen = governed === "elongation" ? areaElongation : areaStress;
  return {
    area_m2: chosen,
    area_mm2: chosen * 1_000_000,
    governed_by: governed,
    area_stress_m2: areaStress,
    area_elongation_m2: areaElongation,
  };
}

export function linearInterpolate(xs, ys, x) {
  if (xs.length !== ys.length || xs.length < 2) {
    throw new Error("interpolation needs two equal lists of at least two points");
  }
  const target = finiteNumber("x", x);
  if (target < xs[0] || target > xs[xs.length - 1]) {
    throw new Error("this course does not extrapolate past the table");
  }
  for (let index = 0; index < xs.length; index += 1) {
    if (target <= xs[index]) {
      if (index === 0) return ys[0];
      const span = xs[index] - xs[index - 1];
      const weight = (target - xs[index - 1]) / span;
      return ys[index - 1] + weight * (ys[index] - ys[index - 1]);
    }
  }
  return ys[ys.length - 1];
}

export function vectorMagnitude(components) {
  const sum = components.reduce((acc, item) => acc + finiteNumber("component", item) ** 2, 0);
  return Math.sqrt(sum);
}
