/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Words around a judge() result. This file does not decide pass or fail. */

import { HOLD, len, net } from "../balance.js";

export function formatTrio(force) {
  const [x, y, z] = force || [0, 0, 0];
  return `x ${x.toFixed(2)}, y ${y.toFixed(2)}, z ${z.toFixed(2)}`;
}

export function dominantComponent(force) {
  const [x, y, z] = force || [0, 0, 0];
  const ranked = [
    { axis: "x", value: x },
    { axis: "y", value: y },
    { axis: "z", value: z },
  ].sort((a, b) => Math.abs(b.value) - Math.abs(a.value));
  return ranked[0];
}

export function toleranceOf(room) {
  if (room?.check?.tolerance) return room.check.tolerance;
  if (room?.goal?.type === "count") return "stored mark";
  if (room?.goal?.type === "reach") return `ring radius ${room.goal.radius}`;
  return `HOLD ${HOLD}`;
}

export function liveReadout(room, student) {
  const yours = student || [0, 0, 0];
  const count = room?.goal?.type === "count" || room?.picture === "count";
  const residualVector = count ? [0, 0, 0] : net(room?.fixed || [], yours);
  return {
    yours,
    magnitude: len(yours),
    residual: count ? null : len(residualVector),
    residualVector,
    count,
    yoursText: formatTrio(yours),
    residualText: count
      ? "Residual is checked when you press Try. This room compares a stored mark and does not calculate it."
      : formatTrio(residualVector),
  };
}

export function explainTry(room, result, student) {
  const force = result?.force || net(room?.fixed || [], student || [0, 0, 0]);
  const leftover = Number.isFinite(result?.leftover) ? result.leftover : len(force);
  const part = dominantComponent(force);
  const named = `The leftover ${part.axis} component is ${part.value.toFixed(2)}.`;
  const base = {
    residual: leftover,
    residualText: formatTrio(force),
    tolerance: toleranceOf(room),
    condition: room?.check?.condition || "",
    lessonHref: room?.check?.lessonHref || "",
    lessonTitle: room?.check?.lessonTitle || "",
    statement: room?.statement || "",
    why: room?.done || "",
  };
  if (result?.ok) {
    return { ok: true, ...base, text: room?.statement || room?.done || "The check passed." };
  }
  if (room?.goal?.type === "reach" && Number.isFinite(result?.nearest)) {
    const text = `The point misses the ring. The nearest distance is ${result.nearest.toFixed(2)}.`;
    return { ok: false, ...base, text };
  }
  const prior = room?.miss?.[result?.reason];
  const text = prior ? `${prior} ${named}` : `The point still has a push. ${named}`;
  return { ok: false, ...base, text };
}

export function hintAt(room, level) {
  const hints = room?.hints || [];
  if (!hints.length) return { text: "", index: 0, last: true, count: 0 };
  const index = Math.max(0, Math.min(hints.length - 1, level));
  return { text: hints[index], index, last: index >= hints.length - 1, count: hints.length };
}

export const CHAPTER_CHECKS = {
  arrows: {
    id: "arrows-check",
    title: "Personal check. Two opposite forces.",
    prompt: "A fixed force points along x. The student force is the opposite force of the same length.",
    goal: { type: "hold" },
    fixed: [[0.8, 0, 0]],
    student: [-0.8, 0, 0],
  },
  members: {
    id: "members-check",
    title: "Personal check. Tension along a rope.",
    prompt: "The rope axis is along x. The student arrow pulls along that axis against the fixed push.",
    goal: { type: "hold", carry: "rope", axis: [1, 0, 0] },
    fixed: [[-1, 0, 0]],
    student: [1, 0, 0],
  },
  shape: {
    id: "shape-check",
    title: "Personal check. Equilibrium of a point.",
    prompt: "This reuses judge() on a point in equilibrium. It is not a shell analysis and not ShellForm.",
    goal: { type: "hold" },
    fixed: [[0, -1, 0]],
    student: [0, 1, 0],
  },
  thickness: {
    id: "thickness-check",
    title: "Personal check. Teaching depth.",
    prompt: "Capacity is k t squared with k = 16. This is not a code check.",
    goal: { type: "section", mode: "depth", half: 1.2, moment: 0.5, k: 16 },
    fixed: [[0, -1, 0]],
    student: [0, 0.2, 0],
  },
  count: {
    id: "count-check",
    title: "Personal check. A stored flat mark.",
    prompt: "The line sits on the stored base. This check does not calculate a building.",
    goal: { type: "count", mode: "flat", base: 1, grace: 0.02 },
    fixed: [],
    student: [0, 1, 0],
  },
};
