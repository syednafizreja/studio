// Mass is 1. The picture and the tests share this step.
// Semi-implicit Euler: velocity updates, then position.

export const HOLD = 0.18;
export const MAX_ARROW = 2.2;

export function add(a, b) {
  return [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
}

export function sub(a, b) {
  return [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
}

export function scale(v, s) {
  return [v[0] * s, v[1] * s, v[2] * s];
}

export function len(v) {
  return Math.hypot(v[0], v[1], v[2]);
}

export function sum(vectors) {
  return vectors.reduce(add, [0, 0, 0]);
}

export function net(fixed, student) {
  return sum([...fixed, student]);
}

export function clampArrow(v) {
  const l = len(v);
  if (l <= MAX_ARROW || l === 0) return [v[0], v[1], v[2]];
  return scale(v, MAX_ARROW / l);
}

export function step(state, force, dt) {
  const v = add(state.v, scale(force, dt));
  const p = add(state.p, scale(v, dt));
  return { p, v };
}

export function simulate(force, seconds, dt = 1 / 60) {
  const n = Math.max(0, Math.round(seconds / dt));
  const frames = [];
  let state = { p: [0, 0, 0], v: [0, 0, 0] };
  frames.push(state);
  for (let i = 0; i < n; i++) {
    state = step(state, force, dt);
    frames.push(state);
  }
  return frames;
}

function reached(frames, center, radius) {
  let nearest = Infinity;
  let ok = false;
  for (const frame of frames) {
    const d = len(sub(frame.p, center));
    if (d < nearest) nearest = d;
    if (d <= radius) ok = true;
  }
  return { ok, nearest };
}

export function judge(goal, fixed, student) {
  const force = net(fixed, student);
  const leftover = len(force);
  if (goal.type === "hold") {
    return { ok: leftover <= HOLD, leftover, force };
  }
  if (goal.type === "reach") {
    const frames = simulate(force, goal.seconds);
    const hit = reached(frames, goal.center, goal.radius);
    return { ok: hit.ok, leftover, force, nearest: hit.nearest };
  }
  throw new Error(`Unknown goal: ${goal.type}`);
}
