import assert from "node:assert/strict";
import test from "node:test";
import { labCount } from "../src/learn/front.js";
import { COURSES } from "../src/learn/map.js";
import {
  codeLanguage,
  courseFactRows,
  lessonNeighbours,
  outlineEntries,
  progressSentence,
  readingKind,
} from "../src/learn/reading.js";

const course14 = COURSES.find((course) => course.id === "14");

test("reading kind follows the document, not a copied lesson attribute", () => {
  assert.equal(readingKind("/courses/07-finite-element-methods/index.html", "index", "course wide"), "index");
  assert.equal(readingKind("/courses/07-finite-element-methods/lessons/01-governing-equations.html", "01", "course"), "lesson");
  assert.equal(readingKind("/courses/07-finite-element-methods/labs/beam.html", "lab", "course lab wide"), "laboratory");
  assert.equal(readingKind("/courses/07-finite-element-methods/assessment.html", "page", "course"), "page");
  assert.equal(readingKind("/courses/03-calculus-differential-equations/oral.html", "index", "course wide"), "page");
  assert.equal(readingKind("/courses/04-linear-algebra-numerical-methods/assessment.html", "index", "course wide"), "page");
});

test("course progress is the stored lesson count and has no invented percentage", () => {
  assert.equal(progressSentence({ lessonTotal: 21, marked: 0, mastery: 0, inProgress: 0 }).text, "Not started. 0 lessons visited. 0 of 21 lessons marked.");
  assert.equal(progressSentence({ lessonTotal: 21, marked: 2, mastery: 1, inProgress: 4 }).state, "In progress");
  assert.equal(progressSentence({ lessonTotal: 21, marked: 2, mastery: 1, inProgress: 4 }).text, "In progress. 4 lessons visited. 2 of 21 lessons marked. 1 mastery check passed.");
  assert.equal(progressSentence({ lessonTotal: 9, marked: 4, mastery: 5, inProgress: 0 }).state, "Completed");
  assert.equal(progressSentence({ lessonTotal: 9, marked: 0, mastery: 0, inProgress: 1 }).text, "Started. 1 lesson visited. 0 of 9 lessons marked.");
  assert.equal(progressSentence({ lessonTotal: 16, marked: 16, mastery: 0, inProgress: 0 }).text.includes("%"), false);
});

test("course facts name the count once", () => {
  for (const course of COURSES) {
    const rows = courseFactRows(course);
    assert.deepEqual(rows.map((row) => row[0]), ["Lessons", "Laboratories"]);
    assert.equal(rows[0][1], String(course.lessons.length));
    assert.equal(rows[1][1], String(labCount(course.id)));
    assert.equal(rows[0][1].includes("lesson"), false, course.id);
    assert.equal(rows[1][1].includes("laborator"), false, course.id);
  }
});

test("course 14 keeps twenty-one lessons and honest first and last neighbours", () => {
  assert.equal(course14.lessons.length, 21);
  assert.equal(labCount("14"), 14);
  assert.equal(labCount("01"), 1);
  const first = lessonNeighbours(course14, "00");
  const last = lessonNeighbours(course14, "20");
  assert.equal(first.previous, null);
  assert.equal(first.next.file, "01-script.html");
  assert.equal(last.next, null);
  assert.equal(last.previous.file, "19-archive.html");
  assert.equal(lessonNeighbours(course14, "page").index, -1);
  const ids = course14.lessons.map((lesson) => lesson.id);
  assert.deepEqual(ids, Array.from({ length: 21 }, (_item, index) => String(index).padStart(2, "0")));
});

test("outline and code labels stay inside the lesson text", () => {
  assert.deepEqual(outlineEntries([
    { id: "objectives", text: "Learning objectives" },
    { id: "", text: "Skipped" },
    { id: "worked", text: "Worked example" },
  ]), [
    { id: "objectives", text: "Learning objectives" },
    { id: "worked", text: "Worked example" },
  ]);
  assert.equal(codeLanguage("def axial_stress_pa(force_n, area_m2):\n    return force_n / area_m2\n"), "Python");
  assert.equal(codeLanguage("epsilon = du/dx\n"), "Code");
  assert.equal(codeLanguage("git status\n"), "Shell");
});
