/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Teaching geometry for Course 06. These functions are JavaScript.
   They do not run Python. A picture drawn from them is not a structural analysis. */

export const NODE_A = [0, 0, 0];
export const NODE_B = [6, 4, 0];
export const FLOOR_POINT = [2, 4.5, 3];
export const FLOOR_NORMAL = [0, 1, 0];
export const LINE_ORIGIN = [0, 5, 0];
export const LINE_DIRECTION = [1, -1, 0];
export const CIRCLE_RADIUS_M = 5;
export const ARCH_SPAN_M = 8;
export const ARCH_RISE_M = 2;
export const BEZIER = [[0, 0, 0], [2, 4, 0], [4, 0, 0]];
export const CYLINDER_RADIUS_M = 3;
export const SPHERE_RADIUS_M = 2;
export const SHELL_RISE_M = 1.2;
export const SHELL_HALF_X_M = 4;
export const SHELL_HALF_Z_M = 3;
export const GRID_LX_M = 6;
export const GRID_LZ_M = 4;
export const GRID_RISE_M = 1.5;
export const COARSE_NU = 4;
export const COARSE_NV = 3;
export const FINE_NU = 8;
export const FINE_NV = 6;

export const LESSONS = [
  ["00", "What Is Computational Geometry?"],
  ["01", "Coordinates and Reference Frames"],
  ["02", "Geometric Transformations"],
  ["03", "Lines, Planes and Intersections"],
  ["04", "Parametric Curves"],
  ["05", "Tangents, Normals and Curvature"],
  ["06", "Parametric Surfaces"],
  ["07", "Engineering Geometry and CAD Concepts"],
  ["08", "Parametric Modelling and Design Variables"],
  ["09", "Python Computational Geometry"],
  ["10", "From Continuous Geometry to Meshes"],
  ["11", "Mesh Quality and Geometric Reliability"],
  ["12", "Introduction to Gmsh"],
  ["13", "FreeCAD, Rhino and Grasshopper Workflows"],
  ["14", "Geometry Export, Inspection and Reproducibility"],
  ["15", "Integrated Project: Parametric Shell"],
];

function xyz(point) {
  if (point.length === 2) return [Number(point[0]), Number(point[1]), 0];
  if (point.length !== 3) throw new Error("A point needs two or three coordinates.");
  const values = point.map(Number);
  if (values.some((part) => !Number.isFinite(part))) throw new Error("A coordinate must be finite.");
  return values;
}

export function add(left, right) {
  const a = xyz(left);
  const b = xyz(right);
  return [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
}

export function sub(left, right) {
  const a = xyz(left);
  const b = xyz(right);
  return [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
}

export function scale(factor, vector) {
  if (!Number.isFinite(factor)) throw new Error("A scale factor must be finite.");
  return xyz(vector).map((part) => factor * part);
}

export function dot(left, right) {
  const a = xyz(left);
  const b = xyz(right);
  return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

export function cross(left, right) {
  const a = xyz(left);
  const b = xyz(right);
  return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
}

export function norm(vector) {
  return Math.sqrt(dot(vector, vector));
}

export function unit(vector) {
  const length = norm(vector);
  if (length === 0) throw new Error("A zero vector has no direction.");
  return scale(1 / length, vector);
}

export function distance(start, end) {
  return norm(sub(end, start));
}

export function requirePositive(name, value) {
  if (!Number.isFinite(value) || value <= 0) throw new Error(`${name} must be a positive finite number.`);
  return value;
}

export function rotateXy(point, degrees) {
  const item = xyz(point);
  const radians = (degrees * Math.PI) / 180;
  const cosine = Math.cos(radians);
  const sine = Math.sin(radians);
  return [cosine * item[0] - sine * item[1], sine * item[0] + cosine * item[1], item[2]];
}

export function reflectXAxis(point) {
  const item = xyz(point);
  return [item[0], -item[1], item[2]];
}

export function memberFrame(start = NODE_A, end = NODE_B) {
  const localX = unit(sub(end, start));
  const localZ = [0, 0, 1];
  if (Math.abs(dot(localX, localZ)) > 1e-9) {
    throw new Error("This frame assumes the member lies in a plane of constant z.");
  }
  const localY = cross(localZ, localX);
  return { x: localX, y: localY, z: localZ };
}

export function pointPlaneDistance(point, planePoint, normal) {
  return Math.abs(dot(sub(point, planePoint), unit(normal)));
}

export function linePlaneIntersection(origin, direction, planePoint, normal) {
  const denom = dot(direction, normal);
  if (Math.abs(denom) < 1e-12) throw new Error("The line is parallel to the plane, or the direction is zero.");
  const parameter = dot(sub(planePoint, origin), normal) / denom;
  return { t: parameter, point: add(origin, scale(parameter, direction)) };
}

export function circleCurvature(radius) {
  return 1 / requirePositive("Radius", radius);
}

export function planarCurvature(xPrime, yPrime, xSecond, ySecond) {
  const speedSquared = xPrime * xPrime + yPrime * yPrime;
  if (speedSquared === 0) throw new Error("A stationary parameter has no tangent.");
  return (xPrime * ySecond - yPrime * xSecond) / speedSquared ** 1.5;
}

export function circularArchRadius(span, rise) {
  requirePositive("Span", span);
  requirePositive("Rise", rise);
  const half = span / 2;
  return (half * half + rise * rise) / (2 * rise);
}

export function parabolaHeight(xPosition, span, rise) {
  requirePositive("Span", span);
  requirePositive("Rise", rise);
  return (4 * rise * xPosition * (span - xPosition)) / (span * span);
}

export function parabolaCrownCurvature(span, rise) {
  requirePositive("Span", span);
  requirePositive("Rise", rise);
  return (8 * rise) / (span * span);
}

function blend(controls, weights) {
  const points = controls.map(xyz);
  return [0, 1, 2].map((index) => weights[0] * points[0][index] + weights[1] * points[1][index] + weights[2] * points[2][index]);
}

export function bezierQuadratic(controls, parameter) {
  if (controls.length !== 3) throw new Error("A quadratic Bezier curve needs three control points.");
  if (parameter < 0 || parameter > 1) throw new Error("The Bezier parameter is kept on 0 to 1.");
  const remain = 1 - parameter;
  return blend(controls, [remain * remain, 2 * remain * parameter, parameter * parameter]);
}

export function bsplineQuadraticSegment(controls, parameter) {
  if (controls.length !== 3) throw new Error("This segment needs three control points.");
  if (parameter < 0 || parameter > 1) throw new Error("The segment parameter is kept on 0 to 1.");
  const remain = 1 - parameter;
  return blend(controls, [
    0.5 * remain * remain,
    0.5 * (1 + 2 * parameter - 2 * parameter * parameter),
    0.5 * parameter * parameter,
  ]);
}

export function cylinderFundamentals(radius) {
  const value = requirePositive("Radius", radius);
  const firstE = value * value;
  const secondE = -value;
  return { E: firstE, F: 0, G: 1, e: secondE, f: 0, g: 0, K: 0, H: secondE / (2 * firstE) };
}

export function sphereCurvature(radius) {
  const principal = -1 / requirePositive("Radius", radius);
  return { k: principal, K: principal * principal, H: principal };
}

export function hyparCrown() {
  return { k1: 0.5, k2: -0.5, K: -0.25, H: 0 };
}

export function shellHeight(xPosition, zPosition, rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M, halfZ = SHELL_HALF_Z_M) {
  requirePositive("Rise", rise);
  requirePositive("Half-span x", halfX);
  requirePositive("Half-span z", halfZ);
  return rise * (1 - (xPosition / halfX) ** 2) * (1 - (zPosition / halfZ) ** 2);
}

export function shellCrownCurvature(rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M, halfZ = SHELL_HALF_Z_M) {
  const k1 = (-2 * rise) / (halfX * halfX);
  const k2 = (-2 * rise) / (halfZ * halfZ);
  return { k1, k2, K: k1 * k2, H: 0.5 * (k1 + k2) };
}

export function shellPoint(xPosition, zPosition, rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M, halfZ = SHELL_HALF_Z_M) {
  return [xPosition, shellHeight(xPosition, zPosition, rise, halfX, halfZ), zPosition];
}

export function shellNormal(xPosition, zPosition, rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M, halfZ = SHELL_HALF_Z_M) {
  const factorX = ((-2 * rise * xPosition) / (halfX * halfX)) * (1 - (zPosition / halfZ) ** 2);
  const factorZ = ((-2 * rise * zPosition) / (halfZ * halfZ)) * (1 - (xPosition / halfX) ** 2);
  return scale(-1, unit([factorX, -1, factorZ]));
}

export function chordError(dx, rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M) {
  if (dx === 0) throw new Error("A chord needs a nonzero length.");
  const crown = shellHeight(0, 0, rise, halfX, SHELL_HALF_Z_M);
  const end = shellHeight(dx, 0, rise, halfX, SHELL_HALF_Z_M);
  const trueMid = shellHeight(0.5 * dx, 0, rise, halfX, SHELL_HALF_Z_M);
  return trueMid - 0.5 * (crown + end);
}

export function surfaceMesh(divisionsX, divisionsZ, rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M, halfZ = SHELL_HALF_Z_M) {
  if (divisionsX < 1 || divisionsZ < 1) throw new Error("A mesh needs at least one division in each plan direction.");
  const nodes = [];
  for (let row = 0; row <= divisionsZ; row += 1) {
    const zPosition = -halfZ + ((2 * halfZ) * row) / divisionsZ;
    for (let column = 0; column <= divisionsX; column += 1) {
      const xPosition = -halfX + ((2 * halfX) * column) / divisionsX;
      nodes.push(shellPoint(xPosition, zPosition, rise, halfX, halfZ));
    }
  }
  const triangles = [];
  const width = divisionsX + 1;
  const index = (column, row) => row * width + column;
  for (let row = 0; row < divisionsZ; row += 1) {
    for (let column = 0; column < divisionsX; column += 1) {
      const southWest = index(column, row);
      const southEast = index(column + 1, row);
      const northWest = index(column, row + 1);
      const northEast = index(column + 1, row + 1);
      triangles.push([southWest, southEast, northEast]);
      triangles.push([southWest, northEast, northWest]);
    }
  }
  return { nodes, triangles };
}

export function meshCounts(nodes, triangles) {
  const edges = new Set();
  for (const [first, second, third] of triangles) {
    for (const edge of [[first, second], [second, third], [third, first]]) {
      const ordered = edge[0] < edge[1] ? edge : [edge[1], edge[0]];
      edges.add(`${ordered[0]}:${ordered[1]}`);
    }
  }
  return {
    vertices: nodes.length,
    edges: edges.size,
    faces: triangles.length,
    euler: nodes.length - edges.size + triangles.length,
  };
}

export function triangleMetrics(first, second, third) {
  const points = [xyz(first), xyz(second), xyz(third)];
  const edgeLength = (start, end) => Math.hypot(end[0] - start[0], end[1] - start[1]);
  const lengths = [
    edgeLength(points[0], points[1]),
    edgeLength(points[1], points[2]),
    edgeLength(points[2], points[0]),
  ];
  const aspect = Math.min(...lengths) === 0 ? Infinity : Math.max(...lengths) / Math.min(...lengths);
  const corner = (opposite, sideA, sideB) => {
    let cosine = (sideA * sideA + sideB * sideB - opposite * opposite) / (2 * sideA * sideB);
    cosine = Math.max(-1, Math.min(1, cosine));
    return (Math.acos(cosine) * 180) / Math.PI;
  };
  const angles = [
    corner(lengths[1], lengths[0], lengths[2]),
    corner(lengths[2], lengths[0], lengths[1]),
    corner(lengths[0], lengths[2], lengths[1]),
  ];
  let skew = 0;
  for (const angle of angles) skew = Math.max(skew, (angle - 60) / 120, (60 - angle) / 60);
  const jacobian = (points[1][0] - points[0][0]) * (points[2][1] - points[0][1])
    - (points[1][1] - points[0][1]) * (points[2][0] - points[0][0]);
  return { aspect, min_deg: Math.min(...angles), max_deg: Math.max(...angles), skew, jacobian };
}

function bernstein2(index, parameter) {
  if (index === 0) return (1 - parameter) ** 2;
  if (index === 1) return 2 * parameter * (1 - parameter);
  if (index === 2) return parameter ** 2;
  throw new Error("This patch uses Bernstein index 0, 1, or 2.");
}

export function shellBezierControls(rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M, halfZ = SHELL_HALF_Z_M) {
  const xs = [-halfX, 0, halfX];
  const zs = [-halfZ, 0, halfZ];
  return xs.map((xPosition, i) => zs.map((zPosition, j) => [xPosition, i === 1 && j === 1 ? 4 * rise : 0, zPosition]));
}

export function shellBezierPoint(uParameter, vParameter, rise = SHELL_RISE_M, halfX = SHELL_HALF_X_M, halfZ = SHELL_HALF_Z_M) {
  const controls = shellBezierControls(rise, halfX, halfZ);
  const point = [0, 0, 0];
  for (let i = 0; i < 3; i += 1) {
    for (let j = 0; j < 3; j += 1) {
      const weight = bernstein2(i, uParameter) * bernstein2(j, vParameter);
      point[0] += weight * controls[i][j][0];
      point[1] += weight * controls[i][j][1];
      point[2] += weight * controls[i][j][2];
    }
  }
  return point;
}

export function faceMetrics(first, second, third) {
  const points = [xyz(first), xyz(second), xyz(third)];
  const lengths = [
    distance(points[0], points[1]),
    distance(points[1], points[2]),
    distance(points[2], points[0]),
  ];
  if (Math.min(...lengths) === 0) throw new Error("A face with a zero edge has no angle.");
  const aspect = Math.max(...lengths) / Math.min(...lengths);
  const corner = (opposite, sideA, sideB) => {
    let cosine = (sideA * sideA + sideB * sideB - opposite * opposite) / (2 * sideA * sideB);
    cosine = Math.max(-1, Math.min(1, cosine));
    return (Math.acos(cosine) * 180) / Math.PI;
  };
  const angles = [
    corner(lengths[1], lengths[0], lengths[2]),
    corner(lengths[2], lengths[0], lengths[1]),
    corner(lengths[0], lengths[2], lengths[1]),
  ];
  let skew = 0;
  for (const angle of angles) skew = Math.max(skew, (angle - 60) / 120, (60 - angle) / 60);
  const edgeU = sub(points[1], points[0]);
  const edgeV = sub(points[2], points[0]);
  const planJacobian = edgeU[0] * edgeV[2] - edgeU[2] * edgeV[0];
  return {
    aspect,
    min_deg: Math.min(...angles),
    max_deg: Math.max(...angles),
    skew,
    plan_jacobian: planJacobian,
    area_m2: 0.5 * norm(cross(edgeU, edgeV)),
  };
}

export function meshQualitySummary(nodes, triangles) {
  if (!triangles.length) throw new Error("A quality summary needs at least one triangle.");
  const rows = triangles.map((triangle) => faceMetrics(nodes[triangle[0]], nodes[triangle[1]], nodes[triangle[2]]));
  return {
    triangles: rows.length,
    min_plan_jacobian: Math.min(...rows.map((row) => row.plan_jacobian)),
    max_aspect: Math.max(...rows.map((row) => row.aspect)),
    min_angle_deg: Math.min(...rows.map((row) => row.min_deg)),
    max_angle_deg: Math.max(...rows.map((row) => row.max_deg)),
    max_skew: Math.max(...rows.map((row) => row.skew)),
    min_area_m2: Math.min(...rows.map((row) => row.area_m2)),
    inverted: rows.filter((row) => row.plan_jacobian < 0).length,
    degenerate: rows.filter((row) => row.plan_jacobian === 0).length,
  };
}

export function duplicatePairs(nodes, tolerance = 1e-9) {
  let count = 0;
  for (let index = 0; index < nodes.length; index += 1) {
    for (let later = index + 1; later < nodes.length; later += 1) {
      if (distance(nodes[index], nodes[later]) <= tolerance) count += 1;
    }
  }
  return count;
}

export function gridHeight(xPosition, zPosition, spanX = GRID_LX_M, spanZ = GRID_LZ_M, rise = GRID_RISE_M) {
  requirePositive("Span x", spanX);
  requirePositive("Span z", spanZ);
  requirePositive("Rise", rise);
  return rise * Math.sin((Math.PI * xPosition) / spanX) * Math.sin((Math.PI * zPosition) / spanZ);
}

export function parabolaInterpolationGap() {
  const sampled = 0.5 * (parabolaHeight(2, ARCH_SPAN_M, ARCH_RISE_M) + parabolaHeight(6, ARCH_SPAN_M, ARCH_RISE_M));
  const truth = parabolaHeight(4, ARCH_SPAN_M, ARCH_RISE_M);
  return { sampled_m: sampled, true_m: truth, gap_m: truth - sampled };
}

export function writeMsh(nodes, triangles, physicalName = "shell") {
  if (physicalName.includes("\"") || physicalName.includes("\n")) {
    throw new Error("The physical name must be a single plain word or phrase.");
  }
  const lines = [
    "$MeshFormat",
    "4.1 0 8",
    "$EndMeshFormat",
    "$PhysicalNames",
    "1",
    `2 1 "${physicalName}"`,
    "$EndPhysicalNames",
    "$Nodes",
    `1 ${nodes.length} 1 ${nodes.length}`,
    `2 1 0 ${nodes.length}`,
  ];
  for (let tag = 1; tag <= nodes.length; tag += 1) lines.push(String(tag));
  for (const node of nodes) {
    const item = xyz(node);
    lines.push(`${item[0]} ${item[1]} ${item[2]}`);
  }
  lines.push("$EndNodes", "$Elements", `1 ${triangles.length} 1 ${triangles.length}`, `2 1 2 ${triangles.length}`);
  triangles.forEach((triangle, index) => {
    lines.push(`${index + 1} ${triangle[0] + 1} ${triangle[1] + 1} ${triangle[2] + 1}`);
  });
  lines.push("$EndElements");
  return `${lines.join("\n")}\n`;
}

export function formatNumber(value, digits = 4) {
  if (!Number.isFinite(value)) return "not a finite number";
  const abs = Math.abs(value);
  if (abs !== 0 && (abs < 1e-3 || abs >= 1e5)) return value.toExponential(digits);
  return value.toFixed(digits);
}

export function parseNumber(text) {
  const value = Number(String(text).trim());
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

export function snapshot() {
  const length = distance(NODE_A, NODE_B);
  const frame = memberFrame();
  const hit = linePlaneIntersection(LINE_ORIGIN, LINE_DIRECTION, NODE_A, FLOOR_NORMAL);
  const rotated = rotateXy([4, 0, 0], 90);
  const translated = add([3, 4, 0], [1, 2, 0]);
  const reflected = reflectXAxis([3, 1, 0]);
  const scaledPoint = scale(2, [2, 1, 0]);
  const bezier = bezierQuadratic(BEZIER, 0.5);
  const spline = bsplineQuadraticSegment(BEZIER, 0.5);
  const cylinder = cylinderFundamentals(CYLINDER_RADIUS_M);
  const sphere = sphereCurvature(SPHERE_RADIUS_M);
  const hypar = hyparCrown();
  const crown = shellCrownCurvature();
  const coarseMesh = surfaceMesh(COARSE_NU, COARSE_NV);
  const fineMesh = surfaceMesh(FINE_NU, FINE_NV);
  const coarse = meshCounts(coarseMesh.nodes, coarseMesh.triangles);
  const fine = meshCounts(fineMesh.nodes, fineMesh.triangles);
  const right = triangleMetrics([0, 0], [1, 0], [0, 1]);
  const flat = triangleMetrics([0, 0], [2, 0], [1, 0.05]);
  const gap = parabolaInterpolationGap();
  const normal = shellNormal(0, 0);
  const coarseQuality = meshQualitySummary(coarseMesh.nodes, coarseMesh.triangles);
  const fineQuality = meshQualitySummary(fineMesh.nodes, fineMesh.triangles);
  return {
    member_length_m: length,
    member_lx: frame.x[0],
    member_ly: frame.x[1],
    local_y_x: frame.y[0],
    local_y_y: frame.y[1],
    floor_distance_m: pointPlaneDistance(FLOOR_POINT, NODE_A, FLOOR_NORMAL),
    intersection_t: hit.t,
    intersection_x_m: hit.point[0],
    rotated_y_m: rotated[1],
    translated_x_m: translated[0],
    translated_y_m: translated[1],
    reflected_y_m: reflected[1],
    scaled_x_m: scaledPoint[0],
    circle_kappa_per_m: circleCurvature(CIRCLE_RADIUS_M),
    arch_radius_m: circularArchRadius(ARCH_SPAN_M, ARCH_RISE_M),
    parabola_kappa_per_m: parabolaCrownCurvature(ARCH_SPAN_M, ARCH_RISE_M),
    parabola_radius_m: 1 / parabolaCrownCurvature(ARCH_SPAN_M, ARCH_RISE_M),
    parabola_crown_m: parabolaHeight(4, ARCH_SPAN_M, ARCH_RISE_M),
    bezier_y_m: bezier[1],
    bspline_y_m: spline[1],
    chord_y_m: 0,
    cylinder_E: cylinder.E,
    cylinder_e: cylinder.e,
    cylinder_K: cylinder.K,
    cylinder_H: cylinder.H,
    sphere_K: sphere.K,
    sphere_H: sphere.H,
    hypar_K: hypar.K,
    hypar_H: hypar.H,
    shell_crown_m: shellHeight(0, 0),
    shell_k1_per_m: crown.k1,
    shell_k2_per_m: crown.k2,
    shell_K: crown.K,
    shell_H: crown.H,
    shell_normal_y: normal[1],
    chord_error_coarse_m: chordError((SHELL_HALF_X_M * 2) / COARSE_NU),
    chord_error_fine_m: chordError((SHELL_HALF_X_M * 2) / FINE_NU),
    coarse_nodes: coarse.vertices,
    coarse_triangles: coarse.faces,
    coarse_edges: coarse.edges,
    coarse_euler: coarse.euler,
    fine_nodes: fine.vertices,
    fine_triangles: fine.faces,
    fine_edges: fine.edges,
    fine_euler: fine.euler,
    coarse_min_angle_deg: coarseQuality.min_angle_deg,
    coarse_max_aspect: coarseQuality.max_aspect,
    coarse_plan_jacobian: coarseQuality.min_plan_jacobian,
    fine_min_angle_deg: fineQuality.min_angle_deg,
    fine_max_aspect: fineQuality.max_aspect,
    bezier_centre_y_m: shellBezierControls()[1][1][1],
    right_aspect: right.aspect,
    right_skew: right.skew,
    right_jacobian: right.jacobian,
    right_min_deg: right.min_deg,
    right_max_deg: right.max_deg,
    flat_aspect: flat.aspect,
    flat_skew: flat.skew,
    flat_jacobian: flat.jacobian,
    flat_min_deg: flat.min_deg,
    flat_max_deg: flat.max_deg,
    inverted_jacobian: triangleMetrics([0, 0], [0, 1], [1, 0]).jacobian,
    degenerate_jacobian: triangleMetrics([0, 0], [1, 0], [2, 0]).jacobian,
    duplicate_pairs: duplicatePairs([[0, 0, 0], [0, 0, 1e-12], [1, 0, 0]]),
    grid_centre_y_m: gridHeight(3, 2),
    grid_nodes: 9,
    interp_sampled_m: gap.sampled_m,
    interp_true_m: gap.true_m,
    interp_gap_m: gap.gap_m,
    arch_radius_rise_1_m: circularArchRadius(ARCH_SPAN_M, 1),
    arch_radius_rise_3_m: circularArchRadius(ARCH_SPAN_M, 3),
  };
}
