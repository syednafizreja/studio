import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import test from "node:test";
import {
  catalogueCountLabel,
  labCount,
  labCountLabel,
  lessonCountLabel,
  matchesCatalogue,
  pathwayOf,
  publicationLabel,
  publicationState,
} from "../src/learn/front.js";
import { COURSES, PATHWAYS, courseHref } from "../src/learn/map.js";

const pathwaysPage = readFileSync(new URL("../pathways.html", import.meta.url), "utf8");
const catalogue = readFileSync(new URL("../courses.html", import.meta.url), "utf8");

function sliceItem(html, attr, id) {
  const pattern = new RegExp(`<li ${attr}="${id}"[\\s\\S]*?</li>`);
  const match = html.match(pattern);
  assert.ok(match, `${attr} ${id}`);
  return match[0];
}

test("every course belongs to one pathway and the catalogue quotes the registry", () => {
  const seen = [];
  for (const course of COURSES) {
    const path = pathwayOf(course.id);
    assert.ok(path, course.id);
    seen.push(course.id);
    const row = sliceItem(catalogue, "data-course", course.id);
    assert.match(row, new RegExp(course.title.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(row, new RegExp(course.lead.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(row, new RegExp(courseHref(course).replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(row, new RegExp(lessonCountLabel(course.lessons.length)));
    assert.match(row, new RegExp(labCountLabel(labCount(course.id))));
    assert.match(row, new RegExp(`data-pathway="${path.id}"`));
    assert.match(row, new RegExp(publicationLabel(course.publication)));
    const files = readdirSync(new URL(`../courses/${course.folder}/labs/`, import.meta.url))
      .filter((name) => name.endsWith(".html"));
    assert.equal(files.length, labCount(course.id), course.id);
  }
  assert.equal(new Set(seen).size, 16);
  assert.equal(seen.length, 16);
});

test("pathway rows on the pathway page match the registry", () => {
  assert.equal(PATHWAYS.filter((path) => path.publication === "available").map((path) => path.id).join(","), "01,02,03,04,05,06,07,08,09,10,11,12");
  assert.equal(PATHWAYS.filter((path) => path.publication === "partial").map((path) => path.id).join(","), "");
  assert.equal(pathwaysPage.includes("is the whole path"), false);
  assert.equal(catalogue.includes("is the whole path"), false);
  assert.equal(PATHWAYS.filter((path) => path.publication === "planned").map((path) => path.id).join(","), "");
  for (const path of PATHWAYS) {
    const row = sliceItem(pathwaysPage, "data-pathway", path.id);
    assert.match(row, new RegExp(path.title));
    assert.match(row, new RegExp(`data-state="${publicationState(path.publication)}"`));
    assert.match(row, new RegExp(publicationLabel(path.publication)));
    assert.match(row, new RegExp(path.purpose.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    if (path.publication === "planned") {
      assert.equal(row.includes("<a "), false, path.id);
      assert.equal(path.href, undefined, path.id);
    } else {
      assert.match(row, new RegExp(path.href.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
      for (const id of path.courses) {
        const course = COURSES.find((item) => item.id === id);
        assert.match(row, new RegExp(courseHref(course).replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
      }
    }
  }
  assert.equal(pathwaysPage.includes("Four paths stay planned"), false);
});

test("catalogue search matches titles and leads and ignores a blank query", () => {
  const full = COURSES.filter((course) => matchesCatalogue(course, "Engineering Statics and Structural Mechanics I", ""));
  assert.deepEqual(full.map((course) => course.id), ["05"]);
  const partial = COURSES.filter((course) => matchesCatalogue(course, "static", ""));
  assert.deepEqual(partial.map((course) => course.id), ["05"]);
  const keyword = COURSES.filter((course) => matchesCatalogue(course, "reproducib", ""));
  assert.deepEqual(keyword.map((course) => course.id), ["02", "14"]);
  const pathway = COURSES.filter((course) => matchesCatalogue(course, "", "07"));
  assert.deepEqual(pathway.map((course) => course.id), ["09"]);
  const none = COURSES.filter((course) => matchesCatalogue(course, "zzzz-not-a-course", ""));
  assert.equal(none.length, 0);
  assert.equal(catalogueCountLabel(0), "0 courses");
  assert.equal(catalogueCountLabel(1), "1 course");
  assert.equal(catalogueCountLabel(14), "14 courses");
  assert.match(catalogue, /id="course-search"/);
  assert.match(catalogue, /id="pathway-filter"/);
  assert.match(catalogue, /id="catalogue-reset"/);
  assert.match(catalogue, /id="catalogue-empty"/);
  assert.match(catalogue, /All sixteen courses are listed below/);
  assert.match(catalogue, /If you are new, begin with <a href="courses\/01-engineering-foundations\/index.html">Course 01<\/a>/);
  assert.match(catalogue, /<a href="studio.html#\/push">Studio<\/a> is the picture of those first ideas/);
  assert.match(catalogue, /aria-live="polite"/);
  for (const path of PATHWAYS.filter((item) => item.courses.length)) {
    assert.match(catalogue, new RegExp(`<option value="${path.id}">`));
  }
  assert.match(catalogue, /<option value="11">/);
  assert.match(catalogue, /<option value="12">/);
  assert.equal(catalogue.includes("\u2014"), false);
  assert.equal(catalogue.includes("\u2013"), false);
});
