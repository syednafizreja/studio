import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { LABS } from "../src/learn/map.js";
import {
  isLaboratoryBody,
  laboratoryPlace,
  sequenceFromLinks,
  laboratoryPlan,
  mediumFromFlags,
  parameterLabel,
  regionOf,
  captureControls,
  restoreControls,
  ensureSkipTarget,
  acceptTypedValue,
} from "../src/learn/laboratory.js";

const courses = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "courses");

function node(tagName, className = "", id = "") {
  return { tagName, className, id };
}

test("a typed laboratory value stays inside the control range", () => {
  assert.equal(acceptTypedValue("4", "0", "6"), 4);
  assert.equal(acceptTypedValue("9", "0", "6"), null);
  assert.equal(acceptTypedValue("nope", "0", "6"), null);
  assert.equal(acceptTypedValue("Infinity", "0", "6"), null);
  assert.equal(acceptTypedValue("", "0", "6"), null);
});

test("laboratory files and the registry name the same pages", () => {
  const files = [];
  for (const course of fs.readdirSync(courses)) {
    const dir = path.join(courses, course, "labs");
    if (!fs.existsSync(dir)) continue;
    for (const name of fs.readdirSync(dir)) {
      if (name.endsWith(".html")) files.push(`courses/${course}/labs/${name}`);
    }
  }
  assert.equal(files.length, 175);
  assert.deepEqual(LABS.map((item) => item.href).sort(), files.sort());
});

test("a laboratory main can receive the skip link", () => {
  const attrs = new Set();
  let index = null;
  const main = {
    hasAttribute: (name) => attrs.has(name),
    set tabIndex(value) {
      index = value;
      attrs.add("tabindex");
    },
  };
  const doc = { getElementById: (id) => (id === "main" ? main : null) };
  ensureSkipTarget(doc);
  assert.equal(index, -1);
  ensureSkipTarget(doc);
  assert.equal(index, -1);
});

test("a laboratory body is a lab class, a data-lab page, or the course 01 lesson lab", () => {
  assert.equal(isLaboratoryBody("course lab wide", {}), true);
  assert.equal(isLaboratoryBody("course", { lab: "a1a3" }), true);
  assert.equal(isLaboratoryBody("course lab", { lesson: "lab" }), true);
  assert.equal(isLaboratoryBody("course wide", { lesson: "index" }), false);
  assert.equal(isLaboratoryBody("course", {}), false);
});

test("the bench keeps the introduction above the picture and the limit with the title", () => {
  const plan = laboratoryPlan([
    node("p", "kicker"),
    node("h1"),
    node("p", "stand"),
    node("p", "callout"),
    node("p"),
    node("div", "lab-grid"),
    node("p"),
    node("svg", "svg-lab", "plot"),
    node("pre", "step-readout", "readout"),
    node("p"),
  ]);
  assert.deepEqual(plan.identity, [0, 1, 2]);
  assert.deepEqual(plan.limit, [3]);
  assert.deepEqual(plan.before, [4]);
  assert.deepEqual(plan.control, [5]);
  assert.deepEqual(plan.notes, [6]);
  assert.deepEqual(plan.stage, [7]);
  assert.deepEqual(plan.readout, [8]);
  assert.deepEqual(plan.after, [9]);
  assert.equal(plan.mount, true);
});

test("a vector laboratory keeps its own layout and the prose that introduces it", () => {
  const plan = laboratoryPlan([
    node("p", "kicker"),
    node("h1"),
    node("p", "stand"),
    node("p"),
    node("div", "lab-layout"),
    node("h2"),
  ]);
  assert.deepEqual(plan.before, [3]);
  assert.deepEqual(plan.stage, [4]);
  assert.deepEqual(plan.control, []);
  assert.deepEqual(plan.after, [5]);
  assert.equal(regionOf(node("div", "controls")), "control");
  assert.equal(regionOf(node("table")), "stage");
});

test("laboratory place reads the registry and does not invent a neighbour", () => {
  const place = laboratoryPlace("/courses/05-statics-structural-mechanics/labs/shear-moment.html");
  assert.equal(place.id, "05");
  assert.equal(place.short, "Course 05");
  assert.equal(place.title, "Engineering Statics and Structural Mechanics I");
  assert.equal(place.count, 14);
  assert.equal(place.index >= 0, true);
  assert.equal(Boolean(place.previous && place.next), true);
  const taught = sequenceFromLinks([
    { title: "Sections", href: "sections.html" },
    { title: "Diagrams", href: "shear-moment.html" },
    { title: "Frame", href: "frame.html" },
  ], "shear-moment.html");
  assert.equal(taught.index, 1);
  assert.equal(taught.previous.title, "Sections");
  assert.equal(taught.next.title, "Frame");
  const only = laboratoryPlace("/courses/01-engineering-foundations/labs/vectors.html");
  assert.equal(only.index, 0);
  assert.equal(only.previous, null);
  assert.equal(only.next, null);
  assert.equal(laboratoryPlace("/index.html"), null);
});

test("reset restores the default control value and does not invent a new one", () => {
  const input = {
    type: "number",
    tagName: "INPUT",
    defaultValue: "2",
    value: "9",
    events: [],
    dispatchEvent(event) {
      this.events.push(event.type);
    },
  };
  const button = { type: "button", tagName: "BUTTON", events: [], dispatchEvent() {} };
  assert.equal(restoreControls([input, button]), 1);
  assert.equal(input.value, "2");
  assert.deepEqual(input.events, ["input", "change"]);
  const written = {
    type: "number",
    tagName: "INPUT",
    defaultValue: "",
    value: "6",
    events: [],
    dispatchEvent(event) {
      this.events.push(event.type);
    },
  };
  captureControls([written]);
  written.value = "0";
  restoreControls([written]);
  assert.equal(written.value, "6");
});

test("the medium names the drawing that is on the page", () => {
  assert.equal(mediumFromFlags({ svg: true }), "SVG");
  assert.equal(mediumFromFlags({ canvas: true, webgl: true }), "WebGL");
  assert.equal(mediumFromFlags({ svg: true, webgl: true }), "SVG and WebGL");
  assert.equal(mediumFromFlags({ table: true }), "Table");
  assert.equal(mediumFromFlags({}), "");
  assert.equal(parameterLabel([node("div", "controls")]), "Parameters");
  assert.equal(parameterLabel([node("button")]), "");
});
