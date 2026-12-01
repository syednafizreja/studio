import assert from "node:assert/strict";
import test from "node:test";
import { HOLD, judge, net, scale } from "../src/balance.js";
import { rooms } from "../src/rooms.js";

function answer(room) {
  return scale(net(room.fixed, [0, 0, 0]), -1);
}

test("eight rooms, each id once", () => {
  assert.equal(rooms.length, 8);
  assert.equal(new Set(rooms.map((room) => room.id)).size, 8);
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
