import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { rooms } from "../src/rooms.js";

const home = readFileSync(new URL("../index.html", import.meta.url), "utf8");
const lesson = readFileSync(new URL("../studio.html", import.meta.url), "utf8");
const homeCss = readFileSync(new URL("../src/home.css", import.meta.url), "utf8");

function roomOrder(html) {
  const match = html.match(/window\.studioRoomOrder = (\[[\s\S]*?\]);/);
  assert.ok(match, "home names the room order used for legacy hashes");
  return JSON.parse(match[1]);
}

test("the lesson file is the studio application", () => {
  assert.match(lesson, /id="stage"/);
  assert.match(lesson, /id="try"/);
  assert.match(lesson, /src="src\/app\.js"/);
  assert.match(lesson, /href="src\/style\.css"/);
  assert.match(lesson, /vendor\/three\/three\.module\.js/);
  assert.match(lesson, /href="#\/push">Studio/);
  assert.match(lesson, /href="index\.html">Academy/);
  assert.equal(lesson.includes("studioRoomOrder"), false);
});

test("the root page is the academy and keeps room hashes", () => {
  const order = roomOrder(home);
  assert.deepEqual(order, rooms.map((room) => room.id));
  assert.match(home, /<title>Computational Engineering Academy<\/title>/);
  assert.match(home, /href="studio\.html#\/push"/);
  assert.match(home, /location\.replace\("studio\.html"/);
  assert.match(home, /studio-arrows-cleared/);
  assert.equal(home.includes("src/app.js"), false);
  assert.equal(home.includes("\u2014"), false);
  assert.equal(homeCss.includes("\u2014"), false);
});

test("the home states the live boundary and the count", () => {
  assert.match(home, /A force, and a point that stays when the forces cancel/);
  assert.match(home, /ShellForm are not lessons here yet/);
  assert.match(home, /5\.66%/);
  assert.match(home, /14\.3%/);
  assert.match(home, /one decimal place/);
  assert.match(home, /5\.7%/);
  assert.match(home, /A1-A3/);
  assert.match(home, /not a life-cycle total/);
  assert.match(home, /not a seismic-safety claim/);
  assert.match(home, /It is not open/);
  assert.match(home, /Finite elements/);
  assert.match(home, /not a certificate/);
  assert.equal(home.includes("OpenSees"), false);
  assert.equal(home.includes("CalculiX"), false);
  assert.equal(home.includes("Erasmus"), false);
  assert.equal(home.includes("docs/"), false);
});
