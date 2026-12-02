import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { HOLD, constrain, countState, judge, net, scale, sectionState } from "../src/balance.js";
import { rooms } from "../src/rooms.js";

function answer(room) {
  return scale(net(room.fixed, [0, 0, 0]), -1);
}

const arrowStarts = {
  push: [0.35, 0.25, 0],
  still: [-0.721, 0.33, 0.465],
  match: [-1.821, 0.323, 0.259],
  slant: [-1.324, -0.47, 0.11],
  two: [-1.693, -0.688, 0.517],
  weight: [-0.591, 1.344, 0.615],
  shove: [-1.594, 1.336, 0.423],
  joint: [0.5, -0.2, 0.4],
};

test("forty rooms, five chapters, each id once", () => {
  assert.equal(rooms.length, 40);
  assert.equal(new Set(rooms.map((room) => room.id)).size, 40);
  assert.deepEqual(
    rooms.filter((room) => room.chapter === "arrows").map((room) => room.id),
    ["push", "still", "match", "slant", "two", "weight", "shove", "joint"],
  );
  assert.deepEqual(
    rooms.filter((room) => room.chapter === "members").map((room) => room.id),
    ["rope", "slack", "stick", "tie", "across", "floor", "roller", "pin"],
  );
  assert.deepEqual(
    rooms.filter((room) => room.chapter === "shape").map((room) => room.id),
    ["sag", "kink", "arch", "thrust", "bound", "crossing", "vault", "edge"],
  );
  assert.deepEqual(
    rooms.filter((room) => room.chapter === "thickness").map((room) => room.id),
    ["depth", "middle", "root", "plumb", "dent", "spare", "rib", "pile"],
  );
  assert.deepEqual(
    rooms.filter((room) => room.chapter === "count").map((room) => room.id),
    ["cut", "whole", "pair", "rose", "far", "flat", "bare", "held"],
  );
});

test("the arrow rooms keep their starts", () => {
  for (const [id, start] of Object.entries(arrowStarts)) {
    const room = rooms.find((item) => item.id === id);
    assert.deepEqual(room.start, start);
    assert.equal(room.chapter, "arrows");
  }
  const joint = rooms.find((item) => item.id === "joint");
  assert.equal(joint.caveat.includes("next rooms"), true);
});

test("a room is not solved by the arrow it starts with", () => {
  for (const room of rooms) {
    const result = judge(room.goal, room.fixed, room.start);
    assert.equal(result.ok, false, room.id);
  }
});

test("the cancelling arrow holds, and a zero arrow does not, except in Nothing", () => {
  for (const room of rooms) {
    if (room.goal.type !== "hold") continue;
    const held = judge(room.goal, room.fixed, answer(room));
    assert.equal(held.ok, true, room.id);
    const idle = judge(room.goal, room.fixed, [0, 0, 0]);
    assert.equal(idle.ok, room.id === "still", room.id);
  }
});

test("a push aimed at the ring passes through it", () => {
  const room = rooms.find((item) => item.id === "push");
  const hit = judge(room.goal, room.fixed, [0.72, 0, 0]);
  assert.equal(hit.ok, true);
  const miss = judge(room.goal, room.fixed, [0.2, 0, 0]);
  assert.equal(miss.ok, false);
  const away = judge(room.goal, room.fixed, [-0.8, 0, 0]);
  assert.equal(away.ok, false);
});

test("the new joint sums to the pushes that were set", () => {
  const room = rooms.find((item) => item.id === "joint");
  const force = net(room.fixed, [0, 0, 0]);
  assert.ok(Math.abs(force[0] - 0.45) < 1e-12);
  assert.ok(Math.abs(force[1] + 0.7) < 1e-12);
  assert.ok(Math.abs(force[2] - 0.3) < 1e-12);
  const wide = judge(room.goal, room.fixed, [-0.45, 0.7, 0]);
  assert.equal(wide.ok, false);
  assert.ok(wide.leftover > HOLD);
});

test("a rope holds in tension and carries nothing in compression", () => {
  const room = rooms.find((item) => item.id === "rope");
  assert.equal(judge(room.goal, room.fixed, [1, 0, 0]).ok, true);
  assert.equal(judge(room.goal, room.fixed, [-1, 0, 0]).ok, false);
  const off = constrain([1, 0.6, -0.4], room);
  assert.ok(Math.abs(off[1]) < 1e-12);
  assert.ok(Math.abs(off[2]) < 1e-12);
  assert.equal(judge(room.goal, room.fixed, off).ok, true);
});

test("pushing a rope slack is the pass, and pulling it is not", () => {
  const room = rooms.find((item) => item.id === "slack");
  assert.equal(judge(room.goal, room.fixed, [-0.7, 0, 0]).ok, true);
  const pull = judge(room.goal, room.fixed, [0.7, 0, 0]);
  assert.equal(pull.ok, false);
  assert.equal(pull.reason, "tension");
  assert.equal(judge(room.goal, room.fixed, [0, 0, 0]).reason, "idle");
});

test("a stick holds both ways, and only when it lines up", () => {
  const stick = rooms.find((item) => item.id === "stick");
  const tie = rooms.find((item) => item.id === "tie");
  assert.equal(judge(stick.goal, stick.fixed, [-1, 0.4, 0.2]).ok, true);
  assert.equal(judge(tie.goal, tie.fixed, [1, 0, 0]).ok, true);
  const across = rooms.find((item) => item.id === "across");
  assert.equal(judge(across.goal, across.fixed, [1.25, 0, 0]).ok, true);
  assert.equal(judge(across.goal, across.fixed, [-1.25, 0, 0]).ok, true);
  assert.equal(judge(across.goal, across.fixed, [0, 1.25, 0]).ok, false);
  const turned = constrain([0.2, 1, 0.4], across);
  assert.equal(turned[2], 0);
  assert.ok(Math.abs(Math.hypot(turned[0], turned[1]) - across.span) < 1e-12);
});

test("the ground and a roller push only upwards, and a pin answers both", () => {
  const floor = rooms.find((item) => item.id === "floor");
  assert.equal(judge(floor.goal, floor.fixed, [0, 1, 0]).ok, true);
  assert.equal(judge(floor.goal, floor.fixed, [0, -1, 0]).ok, false);
  const roller = rooms.find((item) => item.id === "roller");
  const held = judge(roller.goal, roller.fixed, [0, 1, 0]);
  assert.equal(held.ok, true);
  assert.ok(held.leftover > HOLD);
  assert.equal(judge(roller.goal, roller.fixed, [0, 0, 0]).ok, false);
  assert.equal(judge(roller.goal, roller.fixed, [0.85, 1, 0]).ok, true);
  const pin = rooms.find((item) => item.id === "pin");
  assert.equal(judge(pin.goal, pin.fixed, [-0.85, 1, 0]).ok, true);
});

test("a deeper sag holds, a flat rope does not, and the drag stays on the line", () => {
  const room = rooms.find((item) => item.id === "sag");
  assert.equal(judge(room.goal, room.fixed, [0, 0.4, 0]).ok, true);
  assert.equal(judge(room.goal, room.fixed, [0, 0.43, 0]).ok, false);
  const snapped = constrain([0.4, 0.5, -0.3], room);
  assert.deepEqual(snapped.map((value) => Math.round(value * 1e6) / 1e6), [0, 0.5, 0]);
  const capped = constrain([1, 2, 0], room);
  assert.equal(capped[1], room.line.max);
});

test("the second weight holds off centre and misses in the middle", () => {
  const room = rooms.find((item) => item.id === "kink");
  assert.equal(judge(room.goal, room.fixed, [0.45, 0.3, 0]).ok, true);
  assert.equal(judge(room.goal, room.fixed, [0, 0.3, 0]).ok, false);
  assert.equal(judge(room.goal, room.fixed, [1, 0.3, 0]).ok, false);
});

test("an arch holds in compression once it has rise, and the feet care about thrust", () => {
  const arch = rooms.find((item) => item.id === "arch");
  const high = judge(arch.goal, arch.fixed, [0, 0.58, 0]);
  assert.equal(high.ok, true);
  assert.ok(high.members[0].force[1] > 0);
  assert.equal(judge(arch.goal, arch.fixed, [0, 0.22, 0]).ok, false);
  const thrust = rooms.find((item) => item.id === "thrust");
  assert.equal(judge(thrust.goal, thrust.fixed, [0, 0.7, 0]).ok, false);
  assert.equal(judge(thrust.goal, thrust.fixed, [0, 0.9, 0]).ok, true);
});

test("a tie holds the outward push and a push the other way does not", () => {
  const room = rooms.find((item) => item.id === "bound");
  assert.equal(judge(room.goal, room.fixed, [0.8, 0, 0]).ok, false);
  assert.equal(judge(room.goal, room.fixed, [-1, 0, 0]).ok, true);
});

test("a crossing, a vault, and its edge each have a rise that holds", () => {
  const crossing = rooms.find((item) => item.id === "crossing");
  assert.equal(judge(crossing.goal, crossing.fixed, [0, 0.58, 0]).ok, true);
  assert.equal(judge(crossing.goal, crossing.fixed, [0, 0.84, 0]).ok, false);
  const vault = rooms.find((item) => item.id === "vault");
  assert.equal(judge(vault.goal, vault.fixed, [0, 0.4, 0]).ok, true);
  assert.equal(judge(vault.goal, vault.fixed, [0, 0.2, 0]).ok, false);
  const edge = rooms.find((item) => item.id === "edge");
  assert.equal(judge(edge.goal, edge.fixed, [0, 0.5, 0]).ok, false);
  assert.equal(judge(edge.goal, edge.fixed, [0, 0.85, 0]).ok, true);
});

function roomBy(id) {
  return rooms.find((item) => item.id === id);
}

function verdict(id, point) {
  const room = roomBy(id);
  return judge(room.goal, room.fixed, point);
}

test("depth holds once the rib is deep enough", () => {
  const thin = verdict("depth", [0, 0.08, 0]);
  assert.equal(thin.ok, false);
  assert.equal(thin.reason, "thin");
  const held = verdict("depth", [0, 0.24, 0]);
  assert.equal(held.ok, true);
  assert.equal(held.leftover, 0);
  assert.deepEqual(held.force, [0, 0, 0]);
});

test("the thick patch holds in the middle and at the root", () => {
  assert.equal(verdict("middle", [0.85, 0.22, 0]).reason, "place");
  assert.equal(verdict("middle", [0, 0.22, 0]).ok, true);
  assert.equal(verdict("root", [0.45, 0.22, 0]).ok, false);
  assert.equal(verdict("root", [-0.8, 0.22, 0]).ok, true);
});

test("a pier holds on the line of the weight", () => {
  assert.equal(verdict("plumb", [0.62, 1.15, 0]).reason, "place");
  assert.equal(verdict("plumb", [0, 1.15, 0]).ok, true);
});

test("a little crown depth stops the dent, and spare depth overflows the pile", () => {
  assert.equal(verdict("dent", [0, 0.66, 0]).reason, "thin");
  assert.equal(verdict("dent", [0, 0.76, 0]).ok, true);
  assert.equal(sectionState(roomBy("dent").goal, [0, 0.76, 0]).pile, null);
  assert.equal(verdict("spare", [0, 0.66, 0]).reason, "thin");
  assert.equal(verdict("spare", [0, 0.94, 0]).reason, "pile");
  assert.equal(verdict("spare", [0, 0.78, 0]).ok, true);
  const spare = sectionState(roomBy("spare").goal, [0, 0.78, 0]);
  assert.ok(spare.pile.used <= spare.pile.cap);
});

test("a short rib covers the dent inside the pile", () => {
  assert.equal(verdict("rib", [0.08, 0.78, 0]).reason, "place");
  assert.equal(verdict("rib", [1.05, 0.78, 0]).reason, "pile");
  assert.equal(verdict("rib", [0.35, 0.78, 0]).ok, true);
});

test("lifting the span lets the pile cover the dent", () => {
  assert.equal(verdict("pile", [0, 0.05, 0]).reason, "pile");
  assert.equal(verdict("pile", [0, 0.6, 0]).ok, true);
  const flat = sectionState(roomBy("pile").goal, [0, 0.05, 0]);
  const risen = sectionState(roomBy("pile").goal, [0, 0.6, 0]);
  assert.ok(flat.pile.used > flat.pile.cap);
  assert.ok(risen.pile.used <= risen.pile.cap);
});

const published = {
  sFMedian: 0.143377,
  sBMedian: 0.0566346,
  sBMin: -0.00331251,
  sBMax: 0.306756,
  dropMedian: 0.0565499,
  dropMax: 0.0963668,
};

function roundedPercent(fraction, digits) {
  const factor = 10 ** digits;
  const value = Math.round(Math.abs(fraction) * 100 * factor) / factor;
  return value.toFixed(digits);
}

test("the count sentences round the published fractions", () => {
  const cut = roomBy("cut");
  const whole = roomBy("whole");
  const rose = roomBy("rose");
  const far = roomBy("far");
  const held = roomBy("held");
  assert.equal(cut.goal.mark, published.sFMedian);
  assert.equal(whole.goal.mark, published.sBMedian);
  assert.equal(far.goal.mark, published.sBMax);
  assert.equal(held.goal.mark, published.sBMedian);
  assert.equal(cut.done.includes(`${roundedPercent(published.sFMedian, 1)}%`), true);
  assert.equal(whole.done.includes(`${roundedPercent(published.sBMedian, 2)}%`), true);
  assert.equal(whole.done.includes(`${roundedPercent(published.sFMedian, 1)}%`), true);
  assert.equal(rose.done.includes(`${roundedPercent(published.sBMin, 2)}%`), true);
  assert.equal(far.done.includes(`${roundedPercent(published.sBMax, 2)}%`), true);
  assert.equal(far.caveat.includes(`${roundedPercent(published.dropMax, 1)}%`), true);
  assert.equal(far.caveat.includes(`${roundedPercent(published.dropMedian, 2)}%`), true);
  assert.equal(held.done.includes(`${roundedPercent(published.sBMedian, 1)}%`), true);
  assert.equal(held.caveat.includes(`${roundedPercent(published.sBMedian, 2)}%`), true);
  assert.equal(whole.caveat.includes("27 of the 33"), true);
  assert.equal(rose.done.includes("32 came in lighter"), true);
  assert.equal(roomBy("pair").done.includes("33 buildings"), true);
  assert.equal(roomBy("pair").done.includes("36"), true);
  assert.equal(roomBy("flat").done.includes("0 of 6"), true);
  assert.equal(roomBy("flat").done.includes("1 of 6"), true);
  assert.equal(roomBy("bare").done.includes("1,180"), true);
});

test("the shell pile meets the floor tick, and misses when it matches the slab", () => {
  const room = roomBy("cut");
  const onTick = (1 - room.goal.mark) * room.goal.scale;
  const picture = countState(room.goal, [0.48, onTick, room.line.at[2]]);
  assert.equal(picture.solids[1].at[2], room.line.at[2]);
  assert.equal(picture.solids[0].at[2], room.line.at[2]);
  assert.equal(verdict("cut", [0.48, onTick, 0]).ok, true);
  const missed = verdict("cut", room.start);
  assert.equal(missed.reason, "same");
  assert.equal(missed.leftover, 0);
  assert.equal(verdict("cut", [0.48, 1.3, 0]).reason, "deep");
});

test("the building tick is above the floor tick", () => {
  const room = roomBy("whole");
  const onTick = (1 - room.goal.mark) * room.goal.scale;
  assert.equal(verdict("whole", [0.48, onTick, 0]).ok, true);
  assert.equal(verdict("whole", room.start).reason, "floor");
});

test("the row counts pairs, and then the buildings that came in lighter", () => {
  assert.equal(verdict("pair", [0, 0.55, 0]).ok, true);
  assert.equal(verdict("pair", [1.5, 0.55, 0]).reason, "count");
  assert.equal(verdict("rose", [0.4, 0.55, 0]).ok, true);
  assert.equal(verdict("rose", [1.2, 0.55, 0]).reason, "count");
  const picture = countState(roomBy("rose").goal, [0.4, 0.55, 0]);
  const lit = picture.solids.filter((block) => block.paint === "member").length;
  assert.equal(lit, 32);
  const edge = countState(roomBy("pair").goal, [-0.225, 0.55, 0]);
  assert.equal(edge.ok, true);
  assert.equal(edge.solids.filter((block) => block.paint === "member").length, 33);
  assert.equal(verdict("pair", [-0.3, 0.55, 0]).reason, "count");
});

test("the far cut is the lower tick, and the quoted cut is the median", () => {
  const far = roomBy("far");
  const held = roomBy("held");
  assert.equal(verdict("far", [0.48, (1 - far.goal.mark) * far.goal.scale, 0]).ok, true);
  assert.equal(verdict("far", far.start).reason, "median");
  assert.equal(verdict("held", [0.48, (1 - held.goal.mark) * held.goal.scale, 0]).ok, true);
  assert.equal(verdict("held", held.start).reason, "far");
  assert.equal(verdict("held", [0.48, (1 - 0.143377) * 2, 0]).reason, "floor");
});

test("a flat line holds, and a topping does not", () => {
  assert.equal(verdict("flat", [1.2, 0.5, 0]).ok, true);
  assert.equal(verdict("flat", [1.2, 0.86, 0]).reason, "rise");
  assert.equal(verdict("flat", [1.2, 0.32, 0]).reason, "fall");
  assert.match(roomBy("flat").miss.fall, /falls/);
  assert.equal(roomBy("far").miss.off.includes("lower"), false);
  assert.equal(verdict("bare", [0, 0.52, 0]).ok, true);
  assert.equal(verdict("bare", [0, 0.78, 0]).reason, "thick");
  assert.equal(countState(roomBy("bare").goal, [0, 0.52, 0]).solids.length, 2);
  const sliver = countState(roomBy("bare").goal, [0, 0.55, 0]);
  assert.equal(sliver.ok, true);
  assert.equal(sliver.solids.length, 2);
  assert.equal(countState(roomBy("bare").goal, [0, 0.78, 0]).solids.length, 3);
});

test("every room teaches the idea before the task", () => {
  for (const room of rooms) {
    assert.equal(typeof room.learn, "string");
    assert.equal(room.learn.length > 80, true);
    assert.equal(room.learn.includes("\u2014"), false);
  }
  assert.equal(rooms[0].learn.includes("A force is a push or a pull."), true);
  assert.equal(roomBy("cut").learn.includes("ShellBench"), true);
  assert.equal(roomBy("cut").learn.includes("does not calculate"), true);
  assert.equal(roomBy("held").learn.includes("not a life-cycle total"), true);
  assert.equal(roomBy("held").prompt.includes("upper tick"), true);
});

test("the readme boards quote the count the rooms state", () => {
  const hero = readFileSync(new URL("../assets/hero.svg", import.meta.url), "utf8");
  const pieces = readFileSync(new URL("../assets/pieces.svg", import.meta.url), "utf8");
  const limits = readFileSync(new URL("../assets/limits.svg", import.meta.url), "utf8");
  const readme = readFileSync(new URL("../README.md", import.meta.url), "utf8");
  const whole = roomBy("whole");
  const cut = roomBy("cut");
  const building = `${roundedPercent(whole.goal.mark, 2)}%`;
  const floor = `${roundedPercent(cut.goal.mark, 1)}%`;
  for (const board of [hero, pieces]) {
    assert.equal(board.includes(building), true);
    assert.equal(board.includes(floor), true);
    assert.equal(board.includes("32 of 33"), true);
  }
  assert.equal(hero.includes("Not a life-cycle total."), true);
  assert.equal(limits.includes("Not a life-cycle total."), true);
  for (const file of [hero, pieces, limits, readme]) {
    assert.equal(file.includes("\u2014"), false);
    assert.equal(file.includes("\u2013"), false);
  }
  assert.equal(readme.startsWith("# studio\n"), true);
  assert.equal(readme.includes("assets/hero.svg"), true);
  assert.equal(readme.includes("assets/pieces.svg"), true);
  assert.equal(readme.includes("assets/limits.svg"), true);
  assert.equal(readme.includes("readme_board.svg"), false);
});
