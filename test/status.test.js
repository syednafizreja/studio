import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { COURSES, PATHWAYS } from "../src/learn/map.js";

const read = (name) => readFileSync(new URL(`../${name}`, import.meta.url), "utf8");

test("course publication and pathway publication stay separate", () => {
  assert.equal(COURSES.length, 16);
  assert.equal(PATHWAYS.length, 12);
  for (const course of COURSES) {
    assert.equal(course.publication, "available", course.id);
    assert.match(course.folder, /^[0-9]{2}-/);
  }
  assert.deepEqual(PATHWAYS.filter((item) => item.publication === "available").map((item) => item.id), ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"]);
  assert.deepEqual(PATHWAYS.filter((item) => item.publication === "partial").map((item) => item.id), []);
  assert.equal(PATHWAYS.some((item) => item.publication === "planned"), false);
  for (const path of PATHWAYS) {
    assert.equal(typeof path.href, "string");
    assert.equal(path.href.length > 0, true, path.id);
    for (const courseId of path.courses) {
      const course = COURSES.find((item) => item.id === courseId);
      assert.equal(course.publication, "available");
      assert.equal(course.publication === path.publication || path.publication === "partial" || path.publication === "available", true);
    }
  }
  const eleventh = PATHWAYS.find((item) => item.id === "11");
  const twelfth = PATHWAYS.find((item) => item.id === "12");
  assert.equal(eleventh.publication, "available");
  assert.equal(twelfth.publication, "available");
  assert.match(eleventh.href, /15-scientific-research-publication/);
  assert.match(twelfth.href, /16-research-specialisations/);
});

test("catalogue badges do not give a course the pathway status", () => {
  const catalogue = read("courses.html");
  assert.equal((catalogue.match(/data-kind="course"[^>]*>Course status: Available now/g) || []).length, 16);
  assert.equal(catalogue.includes(">Partly open<"), false);
  assert.equal(catalogue.includes("Pathway status: Partly open"), false);
  assert.equal(catalogue.includes("partly open"), false);
  assert.equal(catalogue.includes("Pathway status: Available now"), true);
  assert.equal(catalogue.includes('value="partial"'), false);
  const home = read("index.html");
  assert.match(home, /Every taught course is available now/);
  assert.match(home, /A pathway status is not a course status/);
  assert.match(home, /All twelve pathways are available/);
  assert.equal(home.includes("partly open"), false);
  assert.match(home, /No path is planned/);
  const pathways = read("pathways.html");
  assert.equal(pathways.includes("Pathway status: Partly open"), false);
  assert.equal(pathways.includes("partly open"), false);
  assert.match(pathways, /Pathway status: Available now/);
  assert.match(pathways, /No pathway is in development/);
  assert.match(pathways, /No path is planned/);
});
