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
  if (mode === "line") {
    const { at, axis, min, max } = room.line;
    const u = unit(axis);
    if (!u) return [at[0], at[1], at[2]];
    const t = Math.min(max, Math.max(min, dot(sub(vector, at), u)));
    return add(at, scale(u, t));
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

function solveTwo(u, v, load) {
  const b = scale(load, -1);
  const a11 = dot(u, u);
  const a12 = dot(u, v);
  const a22 = dot(v, v);
  const det = a11 * a22 - a12 * a12;
  if (Math.abs(det) < 1e-10) return [0, 0];
  const c1 = dot(u, b);
  const c2 = dot(v, b);
  return [(c1 * a22 - a12 * c2) / det, (a11 * c2 - a12 * c1) / det];
}

function solveShared(units, load) {
  const gathered = units.reduce(add, [0, 0, 0]);
  const denom = dot(gathered, gathered);
  if (denom < 1e-10) return units.map(() => 0);
  const tension = dot(scale(load, -1), gathered) / denom;
  return units.map(() => tension);
}

function admit(tension, carry) {
  if (carry === "rope" && tension < 0) return 0;
  if (carry === "rope" || carry === "stick") return tension;
  throw new Error(`Unknown carry: ${carry}`);
}

function clip(force, goal) {
  if (!goal.limitOn) return { force, capped: false };
  if (goal.limitOn === "force") {
    const mag = len(force);
    if (mag > goal.limit) return { force: scale(force, goal.limit / mag), capped: true };
    return { force, capped: false };
  }
  if (goal.limitOn === "thrust") {
    const horizontal = Math.hypot(force[0], force[2]);
    if (horizontal > goal.limit) return { force: scale(force, goal.limit / horizontal), capped: true };
    return { force, capped: false };
  }
  throw new Error(`Unknown limit: ${goal.limitOn}`);
}

function pack(goal, joint, load, units, tensions) {
  let capped = false;
  const members = [];
  const forces = [load];
  units.forEach((direction, index) => {
    const clipped = clip(scale(direction, admit(tensions[index], goal.carry)), goal);
    if (clipped.capped) capped = true;
    members.push({ at: joint.slice(), force: clipped.force });
    forces.push(clipped.force);
  });
  const force = sum(forces);
  const leftover = len(force);
  return { ok: leftover <= HOLD && !capped, leftover, force, members };
}

function judgeKink(goal, fixed, joint) {
  const seat = goal.hung.at;
  const loadP = goal.hung.load;
  const loadQ = sum(fixed);
  const left = unit(sub(goal.anchors[0], seat));
  const middle = unit(sub(joint, seat));
  const right = unit(sub(goal.anchors[1], joint));
  if (!left || !middle || !right) {
    return { ok: false, leftover: len(loadQ), force: loadQ.slice(), members: [] };
  }
  const solved = solveTwo(left, middle, loadP);
  const tLeft = admit(solved[0], goal.carry);
  const tMid = admit(solved[1], goal.carry);
  const onPLeft = scale(left, tLeft);
  const onPMid = scale(middle, tMid);
  const residualP = sum([loadP, onPLeft, onPMid]);
  const tRight = admit(dot(sub(scale(middle, tMid), loadQ), right), goal.carry);
  const residualQ = sum([loadQ, scale(middle, -tMid), scale(right, tRight)]);
  return {
    ok: len(residualQ) <= HOLD && len(residualP) <= HOLD,
    leftover: len(residualQ),
    force: residualQ,
    members: [
      { at: seat.slice(), force: onPLeft },
      { at: seat.slice(), force: onPMid },
      { at: joint.slice(), force: scale(middle, -tMid) },
      { at: joint.slice(), force: scale(right, tRight) },
    ],
  };
}

const SECTION_GRACE = 0.02;

function momentAlong(goal, x) {
  if (goal.root !== undefined) {
    const span = goal.tip - goal.root;
    return goal.peak * Math.max(0, (goal.tip - x) / span);
  }
  return goal.peak * Math.max(0, 1 - Math.abs(x) / goal.half);
}

function sectionFail(reason, excess) {
  return {
    ok: false,
    reason,
    leftover: Math.max(excess, 0.4),
    force: [0, -1, 0],
  };
}

function withPicture(state, picture) {
  return { ...picture, ...state };
}

export function sectionState(goal, student) {
  if (goal.mode === "depth") {
    const thickness = Math.max(0, student[1]);
    const excess = goal.moment - goal.k * thickness * thickness;
    const state = excess <= SECTION_GRACE
      ? { ok: true, leftover: 0, force: [0, 0, 0] }
      : sectionFail("thin", excess);
    return withPicture(state, {
      loadPoint: [0, thickness, 0],
      slabs: [{ from: [-goal.half, 0, 0], to: [goal.half, 0, 0], thickness }],
    });
  }
  if (goal.mode === "patch") {
    const centre = student[0];
    const skinCap = goal.k * goal.skin * goal.skin;
    const thickCap = goal.k * goal.thick * goal.thick;
    const from = goal.root ?? -goal.half;
    const to = goal.tip ?? goal.half;
    let worst = 0;
    for (let i = 0; i <= 64; i++) {
      const x = from + (to - from) * (i / 64);
      const inside = Math.abs(x - centre) <= goal.width;
      worst = Math.max(worst, momentAlong(goal, x) - (inside ? thickCap : skinCap));
    }
    const loadX = goal.load ?? 0;
    const underLoad = Math.abs(loadX - centre) <= goal.width ? goal.thick : goal.skin;
    const state = worst <= SECTION_GRACE
      ? { ok: true, leftover: 0, force: [0, 0, 0] }
      : sectionFail("place", worst);
    return withPicture(state, {
      loadPoint: [loadX, underLoad, 0],
      slabs: [
        { from: [from, 0, 0], to: [to, 0, 0], thickness: goal.skin },
        { from: [centre - goal.width, 0, 0], to: [centre + goal.width, 0, 0], thickness: goal.thick },
      ],
      blocks: goal.blocks || [],
    });
  }
  if (goal.mode === "plumb") {
    const offset = student[0];
    const excess = goal.weight * Math.abs(offset) - goal.k * goal.thick * goal.thick;
    const state = excess <= SECTION_GRACE
      ? { ok: true, leftover: 0, force: [0, 0, 0] }
      : sectionFail("place", excess);
    return withPicture(state, {
      loadPoint: [0, goal.height, 0],
      slabs: [{ from: [offset, 0, 0], to: [offset, goal.height, 0], thickness: goal.thick }],
      guide: [[0, 0, 0], [0, goal.height, 0]],
    });
  }
  if (goal.mode === "dent" || goal.mode === "spare") {
    const thickness = Math.max(0, student[1] - goal.crown[1]);
    const excess = goal.moment - goal.k * thickness * thickness;
    const volume = thickness * goal.length;
    let state = { ok: true, leftover: 0, force: [0, 0, 0] };
    if (excess > SECTION_GRACE) state = sectionFail("thin", excess);
    else if (goal.cap !== undefined && volume > goal.cap) state = sectionFail("pile", volume - goal.cap);
    const crown = [goal.crown[0], goal.crown[1], 0];
    return withPicture(state, {
      loadPoint: [crown[0], crown[1] + thickness * 0.5, 0],
      slabs: goal.feet.map((foot) => ({ from: foot, to: crown, thickness })),
      blocks: goal.feet.map((foot) => ({ size: [0.14, 0.12, 0.14], at: [foot[0], -0.06, 0] })),
      pile: goal.cap === undefined ? null : { used: volume, cap: goal.cap, at: [goal.half + 0.85, 0, 0] },
    });
  }
  if (goal.mode === "rib") {
    const reach = Math.max(0, student[0]);
    const span = goal.half * 2;
    const thickLen = Math.min(span, reach * 2);
    const volume = goal.thick * thickLen + goal.skin * (span - thickLen);
    let state = { ok: true, leftover: 0, force: [0, 0, 0] };
    if (reach < goal.cover) state = sectionFail("place", goal.cover - reach);
    else if (volume > goal.cap) state = sectionFail("pile", volume - goal.cap);
    const crown = goal.crown;
    return withPicture(state, {
      loadPoint: [0, crown[1] + goal.thick * 0.5, 0],
      slabs: [
        ...goal.feet.map((foot) => ({ from: foot, to: crown, thickness: goal.skin })),
        { from: [-reach, crown[1], 0], to: [reach, crown[1], 0], thickness: goal.thick },
      ],
      blocks: goal.feet.map((foot) => ({ size: [0.14, 0.12, 0.14], at: [foot[0], -0.06, 0] })),
      pile: { used: volume, cap: goal.cap, at: [goal.half + 0.85, 0, 0] },
    });
  }
  if (goal.mode === "rise") {
    const rise = Math.max(0, student[1]);
    const bending = goal.peak * Math.max(0, 1 - rise / goal.yf);
    const thickness = Math.max(goal.dent, Math.sqrt(bending / goal.k));
    const length = 2 * Math.hypot(goal.half, rise);
    const volume = thickness * length;
    const state = volume <= goal.cap
      ? { ok: true, leftover: 0, force: [0, 0, 0] }
      : sectionFail("pile", volume - goal.cap);
    const crown = [0, rise, 0];
    return withPicture(state, {
      loadPoint: [0, rise + thickness * 0.5, 0],
      slabs: [[-goal.half, 0, 0], [goal.half, 0, 0]].map((foot) => ({ from: foot, to: crown, thickness })),
      blocks: [[-goal.half, 0, 0], [goal.half, 0, 0]].map((foot) => ({
        size: [0.14, 0.12, 0.14],
        at: [foot[0], -0.06, 0],
      })),
      pile: { used: volume, cap: goal.cap, at: [goal.half + 0.85, 0, 0] },
    });
  }
  throw new Error(`Unknown section: ${goal.mode}`);
}

function countPass() {
  return { ok: true, leftover: 0, force: [0, 0, 0] };
}

function countFail(reason) {
  return { ok: false, reason, leftover: 0, force: [0, 0, 0] };
}

function near(value, target, reach) {
  return Math.abs(value - target) <= reach;
}

function savingPicture(height, scale, ticks, z) {
  const shell = Math.max(0.04, height);
  return {
    slabs: [],
    solids: [
      { size: [0.46, scale, 0.3], at: [-0.7, scale / 2, z], paint: "block" },
      { size: [0.46, shell, 0.3], at: [0.48, shell / 2, z], paint: "member" },
      ...ticks.map((tick) => ({
        size: [0.86, 0.035, 0.05],
        at: [0.48, (1 - tick) * scale, z],
        paint: "sand",
      })),
    ],
    lines: [],
  };
}

export function countState(goal, student) {
  if (goal.mode === "saving") {
    const shell = student[1] / goal.scale;
    const saving = 1 - shell;
    let state = countFail("off");
    if (near(saving, goal.mark, goal.grace)) state = countPass();
    else {
      for (const decoy of goal.decoys || []) {
        if (near(saving, decoy.saving, decoy.reach)) {
          state = countFail(decoy.reason);
          break;
        }
      }
    }
    return { ...state, ...savingPicture(student[1], goal.scale, goal.ticks || [goal.mark], student[2]) };
  }
  if (goal.mode === "posts") {
    const t = (student[0] - goal.from) / (goal.to - goal.from);
    const count = goal.low + t * (goal.high - goal.low);
    const shown = Math.min(goal.posts, Math.max(0, Math.round(count)));
    const state = shown === goal.mark ? countPass() : countFail("count");
    const spacing = (goal.to - goal.from) / goal.posts;
    const solids = [];
    for (let i = 0; i < goal.posts; i++) {
      const lit = i + 1 <= shown;
      const h = lit ? 0.46 : 0.24;
      solids.push({
        size: [0.04, h, 0.08],
        at: [goal.from + (i + 0.5) * spacing, h / 2, student[2]],
        paint: lit ? "member" : "faint",
      });
    }
    const markT = (goal.mark - goal.low) / (goal.high - goal.low);
    const markX = goal.from + markT * (goal.to - goal.from);
    solids.push({ size: [0.035, 0.7, 0.05], at: [markX, 0.35, student[2]], paint: "sand" });
    return { ...state, slabs: [], solids, lines: [] };
  }
  if (goal.mode === "flat") {
    const gap = student[1] - goal.base;
    const state = Math.abs(gap) <= goal.grace ? countPass() : countFail(gap > 0 ? "rise" : "fall");
    const solids = [];
    for (let i = 0; i < 6; i++) {
      const h = 0.32 + i * 0.1;
      solids.push({
        size: [0.16, h, 0.16],
        at: [-1.2 + i * 0.4, h / 2, student[2]],
        paint: "block",
      });
    }
    return {
      ...state,
      slabs: [],
      solids,
      lines: [{ from: [-1.45, goal.base, student[2]], to: [student[0], student[1], student[2]] }],
    };
  }
  if (goal.mode === "topping") {
    const thickness = Math.max(0, student[1] - goal.crown);
    const state = thickness <= goal.grace ? countPass() : countFail("thick");
    const crown = [0, goal.crown, 0];
    const feet = [[-1.15, 0, 0], [1.15, 0, 0]];
    const solids = feet.map((foot) => ({
      size: [0.16, 0.1, 0.16],
      at: [foot[0], -0.05, 0],
      paint: "block",
    }));
    if (!state.ok) {
      solids.push({
        size: [1.5, thickness, 0.24],
        at: [0, goal.crown + thickness / 2, 0],
        paint: "member",
      });
    }
    return {
      ...state,
      slabs: feet.map((foot) => ({ from: foot, to: crown, thickness: 0.07 })),
      solids,
      lines: [],
    };
  }
  throw new Error(`Unknown count: ${goal.mode}`);
}

function judgeForm(goal, fixed, joint) {
  if (goal.hung) return judgeKink(goal, fixed, joint);
  const load = sum(fixed);
  const units = goal.anchors.map((anchor) => unit(sub(anchor, joint)));
  if (units.some((direction) => !direction)) {
    return { ok: false, leftover: len(load), force: load.slice(), members: [] };
  }
  const tensions = units.length === 2 ? solveTwo(units[0], units[1], load) : solveShared(units, load);
  return pack(goal, joint, load, units, tensions);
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
  if (goal.type === "form") return judgeForm(goal, fixed, student);
  if (goal.type === "section") {
    const state = sectionState(goal, student);
    return { ok: state.ok, leftover: state.leftover, force: state.force, reason: state.reason };
  }
  if (goal.type === "count") {
    const state = countState(goal, student);
    return { ok: state.ok, leftover: state.leftover, force: state.force, reason: state.reason };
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
