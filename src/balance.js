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

export function dot(a, b) {
  return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

function unit(v) {
  const l = len(v);
  if (l < 1e-12) return null;
  return scale(v, 1 / l);
}

// A rope or a surface keeps a push only along +axis. A stick keeps both ways.
function alongAxis(axis, attempt, keepNegative) {
  const u = unit(axis);
  if (!u) return [0, 0, 0];
  const scalar = dot(attempt, u);
  if (!keepNegative && scalar <= 0) return [0, 0, 0];
  return scale(u, scalar);
}

function applied(goal, fixed, student) {
  if (goal.type === "aim") {
    const u = unit(student);
    if (!u) return [0, 0, 0];
    return scale(u, -dot(sum(fixed), u));
  }
  if (goal.carry === "rope" || goal.carry === "surface") return alongAxis(goal.axis, student, false);
  if (goal.carry === "stick") return alongAxis(goal.axis, student, true);
  return student;
}

export function constrain(vector, room) {
  const mode = room.control || "free";
  if (mode === "free") return clampArrow(vector);
  if (mode === "axis") {
    const u = unit(room.goal.axis);
    if (!u) return [0, 0, 0];
    return clampArrow(scale(u, dot(vector, u)));
  }
  if (mode === "aim") {
    const u = unit([vector[0], vector[1], 0]);
    if (!u) return null;
    return scale(u, room.span);
  }
  throw new Error(`Unknown control: ${mode}`);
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
  if (goal.type === "slack") {
    const u = unit(goal.axis);
    const scalar = u ? dot(student, u) : 0;
    const force = net(fixed, alongAxis(goal.axis, student, false));
    const leftover = len(force);
    let reason = "idle";
    if (scalar < -HOLD) reason = "slack";
    else if (scalar > HOLD) reason = "tension";
    return { ok: reason === "slack", leftover, force, reason };
  }
  if (goal.type === "slide") {
    const u = unit(goal.axis);
    const scalar = u ? Math.max(0, dot(student, u)) : 0;
    const ideal = u ? Math.max(0, -dot(sum(fixed), u)) : 0;
    const force = net(fixed, alongAxis(goal.axis, student, false));
    const leftover = len(force);
    const ok = Math.abs(scalar - ideal) <= HOLD && leftover > HOLD;
    return { ok, leftover, force, reason: ok ? "slide" : "short" };
  }
  const force = net(fixed, applied(goal, fixed, student));
  const leftover = len(force);
  if (goal.type === "hold" || goal.type === "aim") {
    return { ok: leftover <= HOLD, leftover, force };
  }
  if (goal.type === "reach") {
    const frames = simulate(force, goal.seconds);
    const hit = reached(frames, goal.center, goal.radius);
    return { ok: hit.ok, leftover, force, nearest: hit.nearest };
  }
  throw new Error(`Unknown goal: ${goal.type}`);
}
