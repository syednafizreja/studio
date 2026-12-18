/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Teaching model for Course 04. The same relations are in python/linalg.py.
   These functions are JavaScript. They do not run Python.
   A chain of axial springs is not a finite-element program and not a building. */

import { benchEquilibrium } from "../../../src/mechanics/bench-beam.js";

export const STIFFNESS_N_PER_M = 100;
export const END_LOAD_N = 10;
export const PIVOT_TOL = 1e-12;
export const STOP_TOL = 1e-8;

export const LESSONS = [
  ["00", "From equations to systems"],
  ["01", "Vectors and matrices"],
  ["02", "Matrix operations"],
  ["03", "Linear systems"],
  ["04", "Gaussian elimination"],
  ["05", "Pivoting and LU"],
  ["06", "Rank and invertibility"],
  ["07", "Conditioning"],
  ["08", "Least squares"],
  ["09", "QR and SVD"],
  ["10", "Eigenvalues"],
  ["11", "Modal analysis"],
  ["12", "Sparse assembly"],
  ["13", "Iterative solvers"],
  ["14", "Quadrature"],
  ["15", "Stiffness project"],
];

export class SingularSystem extends Error {}

export function shape(matrix) {
  if (!matrix || !Array.isArray(matrix[0])) throw new Error("A matrix needs at least one row of numbers.");
  const columns = matrix[0].length;
  if (columns === 0 || matrix.some((row) => row.length !== columns)) {
    throw new Error("Every row must have the same positive length.");
  }
  return [matrix.length, columns];
}

export function copyMatrix(matrix) {
  return matrix.map((row) => row.slice());
}

export function zeros(rows, columns) {
  return Array.from({ length: rows }, () => Array(columns).fill(0));
}

export function identity(n) {
  return Array.from({ length: n }, (_, i) => Array.from({ length: n }, (__, j) => (i === j ? 1 : 0)));
}

export function transpose(matrix) {
  const [rows, columns] = shape(matrix);
  return Array.from({ length: columns }, (_, j) => Array.from({ length: rows }, (__, i) => matrix[i][j]));
}

export function scale(alpha, matrix) {
  return matrix.map((row) => row.map((value) => alpha * value));
}

export function add(left, right) {
  const [rows, columns] = shape(left);
  const other = shape(right);
  if (rows !== other[0] || columns !== other[1]) {
    throw new Error(`Cannot add shapes ${rows}x${columns} and ${other[0]}x${other[1]}.`);
  }
  return left.map((row, i) => row.map((value, j) => value + right[i][j]));
}

export function subtract(left, right) {
  return add(left, scale(-1, right));
}

export function matmul(left, right) {
  const [rows, inner] = shape(left);
  const [innerRight, columns] = shape(right);
  if (inner !== innerRight) throw new Error(`Inner dimensions ${inner} and ${innerRight} do not agree.`);
  const product = zeros(rows, columns);
  for (let i = 0; i < rows; i += 1) {
    for (let k = 0; k < inner; k += 1) {
      const aik = left[i][k];
      for (let j = 0; j < columns; j += 1) product[i][j] += aik * right[k][j];
    }
  }
  return product;
}

export function matvec(matrix, vector) {
  const [, columns] = shape(matrix);
  if (vector.length !== columns) throw new Error("The vector length must equal the number of columns.");
  return matrix.map((row) => row.reduce((total, value, j) => total + value * vector[j], 0));
}

export function dot(left, right) {
  if (left.length !== right.length || left.length === 0) {
    throw new Error("A dot product needs two vectors of the same positive length.");
  }
  let total = 0;
  for (let i = 0; i < left.length; i += 1) total += left[i] * right[i];
  return total;
}

export function norm2(vector) {
  return Math.sqrt(dot(vector, vector));
}

export function residual(matrix, solution, rhs) {
  const got = matvec(matrix, solution);
  return rhs.map((value, i) => value - got[i]);
}

export function norm1(matrix) {
  const [rows, columns] = shape(matrix);
  let best = 0;
  for (let j = 0; j < columns; j += 1) {
    let total = 0;
    for (let i = 0; i < rows; i += 1) total += Math.abs(matrix[i][j]);
    if (total > best) best = total;
  }
  return best;
}

export function isSymmetric(matrix, tol = 1e-12) {
  const [rows, columns] = shape(matrix);
  if (rows !== columns) return false;
  for (let i = 0; i < rows; i += 1) {
    for (let j = 0; j < i; j += 1) {
      if (Math.abs(matrix[i][j] - matrix[j][i]) > tol) return false;
    }
  }
  return true;
}

function pivotRow(matrix, start, column) {
  let chosen = start;
  for (let i = start + 1; i < matrix.length; i += 1) {
    if (Math.abs(matrix[i][column]) > Math.abs(matrix[chosen][column])) chosen = i;
  }
  return chosen;
}

export function gaussianSolve(matrix, rhs, pivoting = true, tol = PIVOT_TOL) {
  const [n, columns] = shape(matrix);
  if (n !== columns || rhs.length !== n) throw new Error("This elimination solves one square system.");
  const augmented = matrix.map((row, i) => row.slice().concat([rhs[i]]));
  for (let k = 0; k < n; k += 1) {
    if (pivoting) {
      const pivot = pivotRow(augmented, k, k);
      if (pivot !== k) {
        const hold = augmented[k];
        augmented[k] = augmented[pivot];
        augmented[pivot] = hold;
      }
    }
    if (Math.abs(augmented[k][k]) <= tol) {
      throw new SingularSystem("A pivot is numerically zero. There is no unique solution.");
    }
    for (let i = k + 1; i < n; i += 1) {
      const factor = augmented[i][k] / augmented[k][k];
      for (let j = k; j < n + 1; j += 1) augmented[i][j] -= factor * augmented[k][j];
    }
  }
  const solution = Array(n).fill(0);
  for (let i = n - 1; i >= 0; i -= 1) {
    let total = augmented[i][n];
    for (let j = i + 1; j < n; j += 1) total -= augmented[i][j] * solution[j];
    solution[i] = total / augmented[i][i];
  }
  return solution;
}

export function eliminationFrames(matrix, rhs, pivoting = true, tol = PIVOT_TOL) {
  const [n, columns] = shape(matrix);
  if (n !== columns || rhs.length !== n) throw new Error("Frames are built for one square system.");
  const augmented = matrix.map((row, i) => row.slice().concat([rhs[i]]));
  const frames = [{ title: "Augmented matrix", rows: copyMatrix(augmented) }];
  for (let k = 0; k < n - 1; k += 1) {
    if (pivoting) {
      const pivot = pivotRow(augmented, k, k);
      if (pivot !== k) {
        const hold = augmented[k];
        augmented[k] = augmented[pivot];
        augmented[pivot] = hold;
        frames.push({ title: `Swap row ${k + 1} with row ${pivot + 1}`, rows: copyMatrix(augmented) });
      }
    }
    if (Math.abs(augmented[k][k]) <= tol) {
      frames.push({ title: "Zero pivot. Stop.", rows: copyMatrix(augmented) });
      return frames;
    }
    for (let i = k + 1; i < n; i += 1) {
      const factor = augmented[i][k] / augmented[k][k];
      if (factor === 0) continue;
      for (let j = k; j < n + 1; j += 1) augmented[i][j] -= factor * augmented[k][j];
    }
    frames.push({ title: `Clear column ${k + 1} below the pivot`, rows: copyMatrix(augmented) });
  }
  return frames;
}

export function classifySystem(matrix, rhs, tol = 1e-9) {
  const [n, columns] = shape(matrix);
  if (n !== columns || rhs.length !== n) throw new Error("Classification here is for a square system.");
  const augmented = matrix.map((row, i) => row.slice().concat([rhs[i]]));
  const pivotCol = Array(n).fill(-1);
  let row = 0;
  for (let column = 0; column < n; column += 1) {
    if (row >= n) break;
    const pivot = pivotRow(augmented, row, column);
    if (Math.abs(augmented[pivot][column]) <= tol) continue;
    if (pivot !== row) {
      const hold = augmented[row];
      augmented[row] = augmented[pivot];
      augmented[pivot] = hold;
    }
    const scaleBy = augmented[row][column];
    for (let j = column; j < n + 1; j += 1) augmented[row][j] /= scaleBy;
    for (let i = 0; i < n; i += 1) {
      if (i === row) continue;
      const factor = augmented[i][column];
      if (Math.abs(factor) <= tol) continue;
      for (let j = column; j < n + 1; j += 1) augmented[i][j] -= factor * augmented[row][j];
    }
    pivotCol[row] = column;
    row += 1;
  }
  for (let i = 0; i < n; i += 1) {
    let left = 0;
    for (let j = 0; j < n; j += 1) left += Math.abs(augmented[i][j]);
    if (left <= tol && Math.abs(augmented[i][n]) > tol) return "none";
  }
  const pivots = pivotCol.filter((column) => column >= 0).length;
  return pivots === n ? "unique" : "infinite";
}

export function luFactor(matrix, pivoting = true, tol = PIVOT_TOL) {
  const [n, columns] = shape(matrix);
  if (n !== columns) throw new Error("LU here factors a square matrix.");
  const upper = copyMatrix(matrix);
  const lower = identity(n);
  const pivots = Array.from({ length: n }, (_, i) => i);
  let swaps = 0;
  for (let k = 0; k < n; k += 1) {
    if (pivoting) {
      const pivot = pivotRow(upper, k, k);
      if (Math.abs(upper[pivot][k]) <= tol) throw new SingularSystem("LU met a zero pivot.");
      if (pivot !== k) {
        const hold = upper[k];
        upper[k] = upper[pivot];
        upper[pivot] = hold;
        const source = pivots[k];
        pivots[k] = pivots[pivot];
        pivots[pivot] = source;
        for (let j = 0; j < k; j += 1) {
          const entry = lower[k][j];
          lower[k][j] = lower[pivot][j];
          lower[pivot][j] = entry;
        }
        swaps += 1;
      }
    } else if (Math.abs(upper[k][k]) <= tol) {
      throw new SingularSystem("LU met a zero pivot.");
    }
    for (let i = k + 1; i < n; i += 1) {
      lower[i][k] = upper[i][k] / upper[k][k];
      for (let j = k; j < n; j += 1) upper[i][j] -= lower[i][k] * upper[k][j];
    }
  }
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < i; j += 1) upper[i][j] = 0;
    lower[i][i] = 1;
    for (let j = i + 1; j < n; j += 1) lower[i][j] = 0;
  }
  return { lower, upper, pivots, swaps };
}

export function permutationMatrix(pivots) {
  const matrix = zeros(pivots.length, pivots.length);
  pivots.forEach((source, i) => {
    matrix[i][source] = 1;
  });
  return matrix;
}

export function forwardSubstitution(lower, rhs) {
  const y = Array(rhs.length).fill(0);
  for (let i = 0; i < rhs.length; i += 1) {
    let total = rhs[i];
    for (let j = 0; j < i; j += 1) total -= lower[i][j] * y[j];
    y[i] = total / lower[i][i];
  }
  return y;
}

export function backSubstitution(upper, rhs) {
  const x = Array(rhs.length).fill(0);
  for (let i = rhs.length - 1; i >= 0; i -= 1) {
    let total = rhs[i];
    for (let j = i + 1; j < rhs.length; j += 1) total -= upper[i][j] * x[j];
    x[i] = total / upper[i][i];
  }
  return x;
}

export function applyPivots(vector, pivots) {
  return pivots.map((index) => vector[index]);
}

export function luSolve(matrix, rhs) {
  const { lower, upper, pivots } = luFactor(matrix, true);
  return backSubstitution(upper, forwardSubstitution(lower, applyPivots(rhs, pivots)));
}

export function determinant(matrix) {
  try {
    const { upper, swaps } = luFactor(matrix, true);
    let det = swaps % 2 ? -1 : 1;
    for (let i = 0; i < upper.length; i += 1) det *= upper[i][i];
    return det;
  } catch (error) {
    if (error instanceof SingularSystem) return 0;
    throw error;
  }
}

export function rank(matrix, tol = 1e-9) {
  const [n, columns] = shape(matrix);
  if (n !== columns) throw new Error("Rank here is counted on a square matrix.");
  const upper = copyMatrix(matrix);
  let found = 0;
  let row = 0;
  for (let column = 0; column < n; column += 1) {
    if (row >= n) break;
    const pivot = pivotRow(upper, row, column);
    if (Math.abs(upper[pivot][column]) <= tol) continue;
    if (pivot !== row) {
      const hold = upper[row];
      upper[row] = upper[pivot];
      upper[pivot] = hold;
    }
    for (let i = row + 1; i < n; i += 1) {
      const factor = upper[i][column] / upper[row][column];
      for (let j = column; j < n; j += 1) upper[i][j] -= factor * upper[row][j];
    }
    found += 1;
    row += 1;
  }
  return found;
}

export function inverse(matrix) {
  const [n, columns] = shape(matrix);
  if (n !== columns) throw new Error("Only a square matrix can have an inverse.");
  const eye = identity(n);
  const columnsOfInverse = [];
  for (let j = 0; j < n; j += 1) columnsOfInverse.push(gaussianSolve(matrix, eye.map((row) => row[j])));
  return transpose(columnsOfInverse);
}

export function condition1(matrix) {
  return norm1(matrix) * norm1(inverse(matrix));
}

export function symmetricEigenvalues(matrix) {
  const [rows, columns] = shape(matrix);
  if (rows !== 2 || columns !== 2 || Math.abs(matrix[0][1] - matrix[1][0]) > 1e-12) {
    throw new Error("This formula is only the 2 by 2 symmetric case.");
  }
  const a = matrix[0][0];
  const b = matrix[0][1];
  const c = matrix[1][1];
  const half = 0.5 * (a + c);
  const root = Math.sqrt((0.5 * (a - c)) ** 2 + b * b);
  return [half + root, half - root];
}

export function condition2Symmetric(matrix) {
  const [large, small] = symmetricEigenvalues(matrix);
  if (Math.abs(small) <= PIVOT_TOL) throw new SingularSystem("The smaller eigenvalue is numerically zero.");
  return Math.abs(large) / Math.abs(small);
}

export function eigenvectorSymmetric(matrix, eigenvalue) {
  const b = matrix[0][1];
  if (Math.abs(b) <= PIVOT_TOL) {
    if (Math.abs(matrix[0][0] - eigenvalue) <= 1e-8) return [1, 0];
    return [0, 1];
  }
  return [b, eigenvalue - matrix[0][0]];
}

export function powerIteration(matrix, guesses, steps) {
  let vector = guesses.slice();
  let length = norm2(vector);
  if (length === 0) throw new Error("The starting vector must be nonzero.");
  vector = vector.map((value) => value / length);
  let rayleigh = 0;
  for (let step = 0; step < steps; step += 1) {
    const product = matvec(matrix, vector);
    length = norm2(product);
    if (length <= PIVOT_TOL) throw new SingularSystem("Power iteration collapsed to zero.");
    vector = product.map((value) => value / length);
    rayleigh = dot(vector, matvec(matrix, vector));
  }
  return [rayleigh, vector];
}

export function gramSchmidt(matrix) {
  const [rows, columns] = shape(matrix);
  const qColumns = [];
  const r = zeros(columns, columns);
  for (let j = 0; j < columns; j += 1) {
    const v = Array.from({ length: rows }, (_, i) => matrix[i][j]);
    for (let i = 0; i < j; i += 1) {
      let projection = 0;
      for (let k = 0; k < rows; k += 1) projection += qColumns[i][k] * v[k];
      r[i][j] = projection;
      for (let k = 0; k < rows; k += 1) v[k] -= r[i][j] * qColumns[i][k];
    }
    r[j][j] = norm2(v);
    if (r[j][j] <= PIVOT_TOL) throw new SingularSystem("Gram-Schmidt met a dependent column.");
    qColumns.push(v.map((value) => value / r[j][j]));
  }
  const q = Array.from({ length: rows }, (_, i) => Array.from({ length: columns }, (__, j) => qColumns[j][i]));
  return { q, r };
}

export function leastSquaresNormal(matrix, rhs) {
  const [rows, columns] = shape(matrix);
  if (rhs.length !== rows || columns >= rows) {
    throw new Error("Normal equations here are for a tall full-rank matrix.");
  }
  const gram = matmul(transpose(matrix), matrix);
  return gaussianSolve(gram, matvec(transpose(matrix), rhs), true);
}

export function leastSquaresQr(matrix, rhs) {
  const { q, r } = gramSchmidt(matrix);
  return backSubstitution(r, matvec(transpose(q), rhs));
}

export function svdThin(matrix) {
  const [, columns] = shape(matrix);
  if (columns !== 2) throw new Error("This SVD is the two-column teaching case.");
  const gram = matmul(transpose(matrix), matrix);
  const values = symmetricEigenvalues(gram);
  const vectors = [];
  const sigmas = [];
  for (const value of values) {
    const sigma = value > 0 ? Math.sqrt(value) : 0;
    const raw = eigenvectorSymmetric(gram, value);
    const length = norm2(raw);
    vectors.push(raw.map((entry) => entry / length));
    sigmas.push(sigma);
  }
  for (let j = 0; j < 2; j += 1) {
    if (vectors[j][0] < 0) vectors[j] = vectors[j].map((entry) => -entry);
  }
  const v = [
    [vectors[0][0], vectors[1][0]],
    [vectors[0][1], vectors[1][1]],
  ];
  const uColumns = [];
  for (let j = 0; j < 2; j += 1) {
    const image = matvec(matrix, [v[0][j], v[1][j]]);
    if (sigmas[j] <= PIVOT_TOL) uColumns.push(image.map(() => 0));
    else uColumns.push(image.map((entry) => entry / sigmas[j]));
  }
  const u = uColumns[0].map((_, i) => [uColumns[0][i], uColumns[1][i]]);
  return { u, sigmas, v };
}

export function leastSquaresSvd(matrix, rhs) {
  const { u, sigmas, v } = svdThin(matrix);
  const utb = matvec(transpose(u), rhs);
  const coefficients = sigmas.map((sigma, j) => (sigma <= 1e-10 ? 0 : utb[j] / sigma));
  return matvec(v, coefficients);
}

export function springLocal(stiffness) {
  if (stiffness <= 0) throw new Error("A classroom spring stiffness is positive.");
  return [
    [stiffness, -stiffness],
    [-stiffness, stiffness],
  ];
}

export function assembleChain(stiffnesses) {
  const nodes = stiffnesses.length + 1;
  const globalMatrix = zeros(nodes, nodes);
  stiffnesses.forEach((stiffness, member) => {
    const local = springLocal(stiffness);
    const dofs = [member, member + 1];
    for (let i = 0; i < 2; i += 1) {
      for (let j = 0; j < 2; j += 1) globalMatrix[dofs[i]][dofs[j]] += local[i][j];
    }
  });
  return globalMatrix;
}

export function reduceFixedLeft(matrix, loads) {
  return [matrix.slice(1).map((row) => row.slice(1)), loads.slice(1)];
}

export function reactionAtFixedLeft(full, displacements) {
  let total = 0;
  for (let j = 0; j < displacements.length; j += 1) total += full[0][j] * displacements[j];
  return total;
}

export function classroomChain(members) {
  if (members < 1) throw new Error("The chain needs at least one spring.");
  const full = assembleChain(Array(members).fill(STIFFNESS_N_PER_M));
  const loads = Array(members + 1).fill(0);
  loads[loads.length - 1] = END_LOAD_N;
  const [reduced, reducedLoad] = reduceFixedLeft(full, loads);
  const free = gaussianSolve(reduced, reducedLoad);
  return { full, reduced, reducedLoad, displacements: [0].concat(free) };
}

export function cooEntries(matrix, tol = 0) {
  const triples = [];
  matrix.forEach((row, i) => {
    row.forEach((value, j) => {
      if (Math.abs(value) > tol) triples.push([i, j, value]);
    });
  });
  return triples;
}

export function csrFromCoo(triples, rows) {
  const ordered = triples.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const values = ordered.map((item) => item[2]);
  const columns = ordered.map((item) => item[1]);
  const pointers = [0];
  let cursor = 0;
  for (let row = 0; row < rows; row += 1) {
    while (cursor < ordered.length && ordered[cursor][0] === row) cursor += 1;
    pointers.push(cursor);
  }
  return { values, columns, pointers };
}

export function sparseMatvec(values, columns, pointers, vector) {
  const result = [];
  for (let row = 0; row < pointers.length - 1; row += 1) {
    let total = 0;
    for (let index = pointers[row]; index < pointers[row + 1]; index += 1) {
      total += values[index] * vector[columns[index]];
    }
    result.push(total);
  }
  return result;
}

export function bandwidth(matrix, tol = 0) {
  let found = 0;
  matrix.forEach((row, i) => {
    row.forEach((value, j) => {
      if (Math.abs(value) > tol) found = Math.max(found, Math.abs(i - j));
    });
  });
  return found;
}

export function jacobi(matrix, rhs, tol = STOP_TOL, maxSteps = 80) {
  const n = rhs.length;
  let x = Array(n).fill(0);
  for (let step = 1; step <= maxSteps; step += 1) {
    const updated = Array(n).fill(0);
    for (let i = 0; i < n; i += 1) {
      let total = rhs[i];
      for (let j = 0; j < n; j += 1) if (j !== i) total -= matrix[i][j] * x[j];
      if (Math.abs(matrix[i][i]) <= PIVOT_TOL) throw new SingularSystem("Jacobi needs a nonzero diagonal.");
      updated[i] = total / matrix[i][i];
    }
    x = updated;
    const error = norm2(residual(matrix, x, rhs));
    if (error <= tol) return { x, steps: step, error };
  }
  return { x, steps: maxSteps, error: norm2(residual(matrix, x, rhs)) };
}

export function gaussSeidel(matrix, rhs, tol = STOP_TOL, maxSteps = 80) {
  const n = rhs.length;
  const x = Array(n).fill(0);
  for (let step = 1; step <= maxSteps; step += 1) {
    for (let i = 0; i < n; i += 1) {
      let total = rhs[i];
      for (let j = 0; j < n; j += 1) if (j !== i) total -= matrix[i][j] * x[j];
      if (Math.abs(matrix[i][i]) <= PIVOT_TOL) throw new SingularSystem("Gauss-Seidel needs a nonzero diagonal.");
      x[i] = total / matrix[i][i];
    }
    const error = norm2(residual(matrix, x, rhs));
    if (error <= tol) return { x, steps: step, error };
  }
  return { x, steps: maxSteps, error: norm2(residual(matrix, x, rhs)) };
}

export function conjugateGradient(matrix, rhs, tol = STOP_TOL, maxSteps = 80) {
  if (!isSymmetric(matrix)) throw new Error("Conjugate gradient is not used here on a nonsymmetric matrix.");
  const n = rhs.length;
  const x = Array(n).fill(0);
  const r = rhs.slice();
  const p = rhs.slice();
  let rr = dot(r, r);
  const initial = Math.sqrt(rr);
  if (initial <= tol) return { x, steps: 0, error: initial };
  for (let step = 1; step <= maxSteps; step += 1) {
    const ap = matvec(matrix, p);
    const curvature = dot(p, ap);
    if (curvature <= PIVOT_TOL) {
      throw new Error("The search direction is not positive definite. Conjugate gradient stops.");
    }
    const alpha = rr / curvature;
    for (let i = 0; i < n; i += 1) {
      x[i] += alpha * p[i];
      r[i] -= alpha * ap[i];
    }
    const rrNew = dot(r, r);
    const error = Math.sqrt(rrNew);
    if (error <= tol) return { x, steps: step, error };
    const beta = rrNew / rr;
    for (let i = 0; i < n; i += 1) p[i] = r[i] + beta * p[i];
    rr = rrNew;
  }
  return { x, steps: maxSteps, error: Math.sqrt(dot(r, r)) };
}

export function jacobiPreconditionedSymmetric(matrix) {
  const [n] = shape(matrix);
  const scaled = zeros(n, n);
  const diag = [];
  for (let i = 0; i < n; i += 1) {
    if (matrix[i][i] <= 0) throw new Error("Jacobi scaling here needs a positive diagonal.");
    diag.push(Math.sqrt(matrix[i][i]));
  }
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) scaled[i][j] = matrix[i][j] / (diag[i] * diag[j]);
  }
  return scaled;
}

export function trapezoid(fn, left, right, panels) {
  if (panels < 1) throw new Error("Trapezoidal quadrature needs at least one panel.");
  const step = (right - left) / panels;
  let total = 0.5 * (fn(left) + fn(right));
  for (let i = 1; i < panels; i += 1) total += fn(left + i * step);
  return total * step;
}

export function simpson(fn, left, right, panels) {
  if (panels < 2 || panels % 2) throw new Error("Simpson's rule needs a positive even number of panels.");
  const step = (right - left) / panels;
  let total = fn(left) + fn(right);
  for (let i = 1; i < panels; i += 1) total += (i % 2 ? 4 : 2) * fn(left + i * step);
  return (total * step) / 3;
}

export function gaussLegendre(fn, left, right, points) {
  let nodes;
  let weights;
  if (points === 1) {
    nodes = [0];
    weights = [2];
  } else if (points === 2) {
    const node = 1 / Math.sqrt(3);
    nodes = [-node, node];
    weights = [1, 1];
  } else if (points === 3) {
    const node = Math.sqrt(3 / 5);
    nodes = [-node, 0, node];
    weights = [5 / 9, 8 / 9, 5 / 9];
  } else {
    throw new Error("This course implements one, two, and three Gauss points.");
  }
  const mid = 0.5 * (left + right);
  const half = 0.5 * (right - left);
  let total = 0;
  for (let i = 0; i < nodes.length; i += 1) total += weights[i] * fn(mid + half * nodes[i]) * half;
  return total;
}

export function beamReactions() {
  const span = 6;
  const load = 12;
  const arm = 2;
  const right = (load * arm) / span;
  const left = load - right;
  return [left, right];
}

export function noncommutingPair() {
  const first = [
    [1, 1],
    [0, 1],
  ];
  const second = [
    [1, 0],
    [1, 1],
  ];
  return [matmul(first, second), matmul(second, first)];
}

export function forwardErrorExample() {
  const eps = 1 / 1024;
  const matrix = [
    [1, 1],
    [1, 1 + eps],
  ];
  const rhs = [2, 2 + eps];
  const guess = [0, 2];
  const gap = [1 - guess[0], 1 - guess[1]];
  return [norm2(residual(matrix, guess, rhs)), norm2(gap)];
}

export function lineFitData() {
  return {
    matrix: [
      [1, 0],
      [1, 1],
      [1, 2],
    ],
    rhs: [1, 2, 2],
  };
}

function chopNorm(mantissa, exponent, digits = 3) {
  if (mantissa === 0) return [0, 0];
  const sign = mantissa > 0 ? 1 : -1;
  let mant = Math.abs(mantissa);
  let exp = exponent;
  const limit = 10 ** digits;
  const floor = 10 ** (digits - 1);
  while (mant >= limit) {
    mant = Math.trunc(mant / 10);
    exp += 1;
  }
  while (mant < floor) {
    mant *= 10;
    exp -= 1;
  }
  return [sign * mant, exp];
}

function chopMul(left, right, digits = 3) {
  return chopNorm(left[0] * right[0], left[1] + right[1], digits);
}

function chopDiv(left, right, digits = 3) {
  if (right[0] === 0) throw new Error("Chopped division by zero.");
  const sign = left[0] * right[0] > 0 ? 1 : -1;
  const quotient = Math.trunc((Math.abs(left[0]) * 10 ** digits) / Math.abs(right[0]));
  return chopNorm(sign * quotient, left[1] - right[1] - digits, digits);
}

function chopAdd(left, right, digits = 3) {
  if (left[0] === 0) return right;
  if (right[0] === 0) return left;
  let a = left;
  let b = right;
  if (a[1] < b[1]) {
    a = right;
    b = left;
  }
  const shift = a[1] - b[1];
  let shifted = 0;
  if (shift <= digits + 1) {
    const sign = b[0] > 0 ? 1 : -1;
    shifted = sign * Math.trunc(Math.abs(b[0]) / 10 ** shift);
  }
  return chopNorm(a[0] + shifted, a[1], digits);
}

function chopSub(left, right, digits = 3) {
  return chopAdd(left, [-right[0], right[1]], digits);
}

export function choppedElimination(digits = 3) {
  const eps = [100, -6];
  const one = [100, -2];
  const two = [200, -2];
  const rows = [
    [eps, one, one],
    [one, one, two],
  ];
  function run(pivoting) {
    const aug = rows.map((row) => row.map((pair) => pair.slice()));
    const n = 2;
    for (let k = 0; k < n; k += 1) {
      if (pivoting) {
        let pivot = k;
        for (let i = k + 1; i < n; i += 1) {
          const left = Math.abs(aug[i][k][0] * 10 ** aug[i][k][1]);
          const right = Math.abs(aug[pivot][k][0] * 10 ** aug[pivot][k][1]);
          if (left > right) pivot = i;
        }
        if (pivot !== k) {
          const hold = aug[k];
          aug[k] = aug[pivot];
          aug[pivot] = hold;
        }
      }
      for (let i = k + 1; i < n; i += 1) {
        const factor = chopDiv(aug[i][k], aug[k][k], digits);
        for (let j = k; j < n + 1; j += 1) aug[i][j] = chopSub(aug[i][j], chopMul(factor, aug[k][j], digits), digits);
      }
    }
    const solution = [
      [0, 0],
      [0, 0],
    ];
    for (let i = n - 1; i >= 0; i -= 1) {
      let total = aug[i][n];
      for (let j = i + 1; j < n; j += 1) total = chopSub(total, chopMul(aug[i][j], solution[j], digits), digits);
      solution[i] = chopDiv(total, aug[i][i], digits);
    }
    return solution.map((item) => item[0] * 10 ** item[1]);
  }
  return [run(false), run(true)];
}

export function zeroPivotCase() {
  const matrix = [
    [0, 1],
    [1, 1],
  ];
  const rhs = [1, 2];
  let failed = 0;
  try {
    gaussianSolve(matrix, rhs, false);
  } catch (error) {
    if (error instanceof SingularSystem) failed = 1;
    else throw error;
  }
  const solved = gaussianSolve(matrix, rhs, true);
  return [failed, solved];
}

export function modalPair() {
  const { reduced } = classroomChain(2);
  const values = symmetricEigenvalues(reduced);
  const ratios = values.map((value) => {
    const raw = eigenvectorSymmetric(reduced, value);
    return Math.abs(raw[0]) <= PIVOT_TOL ? Infinity : raw[1] / raw[0];
  });
  return { reduced, values, omegas: values.map((value) => Math.sqrt(value)), ratios };
}

export function snapshot() {
  const [ab, ba] = noncommutingPair();
  const chain2 = classroomChain(2);
  const chain3 = classroomChain(3);
  const { lower, upper, pivots } = luFactor(chain2.reduced);
  const rebuilt = matmul(permutationMatrix(pivots), chain2.reduced);
  const factors = matmul(lower, upper);
  let rebuildGap = 0;
  for (let i = 0; i < 2; i += 1) {
    for (let j = 0; j < 2; j += 1) rebuildGap = Math.max(rebuildGap, Math.abs(rebuilt[i][j] - factors[i][j]));
  }
  const mild = [
    [100, 100],
    [100, 101],
  ];
  const [residNorm, solutionError] = forwardErrorExample();
  const { matrix: design, rhs: observations } = lineFitData();
  const fit = leastSquaresNormal(design, observations);
  const fitQr = leastSquaresQr(design, observations);
  const fitSvd = leastSquaresSvd(design, observations);
  const eigenMatrix = [
    [2, 1],
    [1, 2],
  ];
  const [eigenLarge, eigenSmall] = symmetricEigenvalues(eigenMatrix);
  const [rayleigh] = powerIteration(eigenMatrix, [1, 0], 12);
  const modal = modalPair();
  const [naive, pivoted] = choppedElimination();
  const [zeroFailed, zeroSolved] = zeroPivotCase();
  const jac = jacobi(chain2.reduced, chain2.reducedLoad);
  const gs = gaussSeidel(chain2.reduced, chain2.reducedLoad);
  const cg = conjugateGradient(chain2.reduced, chain2.reducedLoad);
  const triples = cooEntries(chain3.reduced);
  const packed = csrFromCoo(triples, 3);
  const sparseProduct = sparseMatvec(packed.values, packed.columns, packed.pointers, chain3.displacements.slice(1));
  let sparseGap = 0;
  const sparseResidual = chain3.reducedLoad.map((value, i) => sparseProduct[i] - value);
  sparseGap = norm2(sparseResidual);
  const singular = assembleChain([STIFFNESS_N_PER_M, STIFFNESS_N_PER_M]);
  const [leftReaction, rightReaction] = beamReactions();
  const support = reactionAtFixedLeft(chain2.full, chain2.displacements);
  const scaled = jacobiPreconditionedSymmetric(chain2.reduced);
  const { q, r } = gramSchmidt(design);
  const qtq = matmul(transpose(q), q);
  const orthogonality = Math.max(Math.abs(qtq[0][1]), Math.abs(qtq[1][0]), Math.abs(qtq[0][0] - 1), Math.abs(qtq[1][1] - 1));
  const { sigmas } = svdThin([
    [1, 1],
    [2, 2],
  ]);
  const u1 = chain2.displacements[1];
  const u2 = chain2.displacements[2];
  return {
    reaction_left_kN: leftReaction,
    reaction_right_kN: rightReaction,
    product_ab_00: ab[0][0],
    product_ba_00: ba[0][0],
    dot_example: dot([1, 2, 3], [1, 2, 2]),
    two_u1: u1,
    two_u2: u2,
    three_u3: chain3.displacements[3],
    det_two: determinant(chain2.reduced),
    det_singular: determinant(singular),
    rank_singular: rank(singular),
    cond1_two: condition1(chain2.reduced),
    cond2_two: condition2Symmetric(chain2.reduced),
    cond1_ill: condition1(mild),
    cond1_identity: condition1(identity(2)),
    cond2_preconditioned: condition2Symmetric(scaled),
    resid_norm: residNorm,
    forward_error: solutionError,
    ls_intercept: fit[0],
    ls_slope: fit[1],
    ls_qr_gap: Math.abs(fit[0] - fitQr[0]) + Math.abs(fit[1] - fitQr[1]),
    ls_svd_gap: Math.abs(fit[0] - fitSvd[0]) + Math.abs(fit[1] - fitSvd[1]),
    eigen_large: eigenLarge,
    eigen_small: eigenSmall,
    power_rayleigh: rayleigh,
    omega_high: modal.omegas[0],
    omega_low: modal.omegas[1],
    mode_ratio_low: modal.ratios[1],
    lu_u22: upper[1][1],
    lu_gap: rebuildGap,
    chop_naive_x0: naive[0],
    chop_pivoted_x0: pivoted[0],
    chop_naive_x1: naive[1],
    chop_pivoted_x1: pivoted[1],
    zero_pivot_failed: zeroFailed,
    zero_pivot_x0: zeroSolved[0],
    zero_pivot_x1: zeroSolved[1],
    jacobi_steps: jac.steps,
    jacobi_u2: jac.x[1],
    gs_steps: gs.steps,
    gs_u1: gs.x[0],
    cg_steps: cg.steps,
    cg_residual: cg.error,
    sparse_nnz: triples.length,
    dense_entries: 9,
    sparse_bandwidth: bandwidth(chain3.reduced),
    sparse_gap: sparseGap,
    support_reaction_N: support,
    chain_residual: norm2(residual(chain2.reduced, chain2.displacements.slice(1), chain2.reducedLoad)),
    float_gap: 0.1 + 0.2 - 0.3,
    trap_x2: trapezoid((t) => t * t, 0, 1, 2),
    simpson_x2: simpson((t) => t * t, 0, 1, 2),
    gl2_x4: gaussLegendre((t) => t ** 4, 0, 1, 2),
    gl3_x4: gaussLegendre((t) => t ** 4, 0, 1, 3),
    exact_x4: 0.2,
    qr_orthogonality: orthogonality,
    svd_sigma_0: sigmas[0],
    svd_sigma_1: sigmas[1],
    stored_energy_J: 0.5 * STIFFNESS_N_PER_M * (u1 ** 2 + (u2 - u1) ** 2),
    gram_r00: r[0][0],
  };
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

export function formatRows(rows, digits = 4) {
  return rows.map((row) => row.map((value) => formatNumber(value, digits)).join("   ")).join("\n");
}

export function benchReactionSolve(intensity, spanM) {
  const system = benchEquilibrium(intensity, spanM);
  const solution = gaussianSolve(system.matrix, system.rhs);
  return {
    ...system,
    solved_N: solution,
    residual_N: norm2(residual(system.matrix, solution, system.rhs)),
  };
}
