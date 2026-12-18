/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   One simply supported beam used by Courses 03 to 07.
   JavaScript teaching model. It does not run Python or a finite-element package. */

export const BENCH = Object.freeze({
  length_m: 6,
  intensity_N_per_m: 4000,
  modulus_Pa: 200e9,
  width_m: 0.05,
  depth_m: 0.2,
  support: "simple-simple",
  load: "uniform",
});

function positive(name, value) {
  if (typeof value !== "number" || !Number.isFinite(value) || value <= 0) {
    throw new RangeError(`${name} must be a positive finite number`);
  }
  return value;
}

export function benchSecondMomentM4(widthM = BENCH.width_m, depthM = BENCH.depth_m) {
  positive("width", widthM);
  positive("depth", depthM);
  return (widthM * depthM ** 3) / 12;
}

export function benchFlexuralRigidityNm2() {
  return BENCH.modulus_Pa * benchSecondMomentM4();
}

export function benchReactionN(intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  positive("span", spanM);
  if (typeof intensity !== "number" || !Number.isFinite(intensity) || intensity < 0) {
    throw new RangeError("intensity must be a non-negative finite number");
  }
  return (intensity * spanM) / 2;
}

export function benchTotalLoadN(intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  return benchReactionN(intensity, spanM) * 2;
}

export function benchAccumulatedN(xM, intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  benchReactionN(intensity, spanM);
  if (typeof xM !== "number" || !Number.isFinite(xM) || xM < 0 || xM > spanM) {
    throw new RangeError("x is outside the span");
  }
  return intensity * xM;
}

export function benchShearN(xM, intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  if (xM < 0 || xM > spanM) throw new RangeError("x is outside the span");
  return benchReactionN(intensity, spanM) - intensity * xM;
}

export function benchMomentNm(xM, intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  if (xM < 0 || xM > spanM) throw new RangeError("x is outside the span");
  const reaction = benchReactionN(intensity, spanM);
  return reaction * xM - (intensity * xM * xM) / 2;
}

export function benchDeflectionDownM(xM, intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  if (xM < 0 || xM > spanM) throw new RangeError("x is outside the span");
  const flexural = benchFlexuralRigidityNm2();
  return (intensity * xM * (spanM ** 3 - 2 * spanM * xM ** 2 + xM ** 3)) / (24 * flexural);
}

export function benchMidspanDownM(intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  return (5 * intensity * spanM ** 4) / (384 * benchFlexuralRigidityNm2());
}

export function benchEquilibrium(intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  const total = benchTotalLoadN(intensity, spanM);
  const reaction = benchReactionN(intensity, spanM);
  return {
    matrix: [[1, 1], [0, spanM]],
    rhs: [total, total * spanM / 2],
    reaction_N: [reaction, reaction],
  };
}

export function benchStations(segments, intensity = BENCH.intensity_N_per_m, spanM = BENCH.length_m) {
  if (!Number.isInteger(segments) || segments < 1 || segments > 64) {
    throw new RangeError("segments must be an integer from 1 to 64");
  }
  const segmentM = spanM / segments;
  const points = [];
  for (let index = 0; index <= segments; index += 1) {
    const xM = index * segmentM;
    points.push({ x_m: xM, down_m: benchDeflectionDownM(xM, intensity, spanM) });
  }
  return { segment_m: segmentM, points, kind: "teaching polyline, not a Gmsh mesh" };
}
