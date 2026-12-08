/* Adds the Atlas overview to each course index. Lesson pages are left as they are. */

import { readFileSync, writeFileSync } from "node:fs";
import { courseById, courseHref, PATHWAYS } from "../src/learn/map.js";
import { courseGlyph } from "../src/atlas/figures.js";
import { COURSE_META, levelLabel } from "../src/atlas/meta.js";
import { labCount, publicationLabel } from "../src/learn/front.js";

const root = new URL("../", import.meta.url);

for (const course of ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16"].map((id) => courseById(id))) {
  const url = new URL(`courses/${course.folder}/index.html`, root);
  let html = readFileSync(url, "utf8");
  if (html.includes("overview-grid")) {
    console.log(`skip ${course.id}`);
    continue;
  }
  if (!html.includes("atlas.css")) {
    html = html.replace(
      '<link rel="stylesheet" href="css/course.css">',
      '<link rel="stylesheet" href="css/course.css">\n  <link rel="stylesheet" href="../../src/atlas/tokens.css">\n  <link rel="stylesheet" href="../../src/atlas/atlas.css">',
    );
  }
  html = html.replace('<body class="course wide"', '<body class="course wide" data-atlas="index"');
  html = html.replace('<body class="course"', '<body class="course" data-atlas="index"');
  const bar = `<nav class="crumbs" aria-label="Breadcrumb"><a href="../../index.html">Home</a> / <a href="../../courses.html">Courses</a> / <span aria-current="page">Course ${course.id}</span></nav>`;
  html = html.replace(/<main id="main">/, `${bar}\n  <main id="main">`);
  const meta = COURSE_META[course.id];
  const path = PATHWAYS.find((item) => item.courses.includes(course.id));
  const prereq = course.recommends.length
    ? course.recommends.map((id) => `<a href="${courseHref(courseById(id)).replace("courses/", "../")}">${courseById(id).short}</a>`).join(", ")
    : "None named. This is the opening course.";
  const outcomes = outcomesFrom(html);
  const facts = `<dl class="atlas-facts">
        <dt>Why it matters</dt><dd>${escapeText(course.lead)}</dd>
        <dt>You will be able to</dt><dd>${outcomes}</dd>
        <dt>Prerequisites</dt><dd>${prereq}</dd>
        <dt>Tools</dt><dd>${meta.tools.join(", ")}. The page states which of these run in the browser.</dd>
        <dt>Level</dt><dd>${levelLabel(meta.level)}</dd>
        <dt>Lessons</dt><dd>${course.lessons.length}</dd>
        <dt>Laboratories</dt><dd>${labCount(course.id)}</dd>
        <dt>Pathway</dt><dd>${path.id}. ${escapeText(path.title)}. ${publicationLabel(path.publication)}</dd>
      </dl>`;
  const figure = `<figure class="course-figure">${courseGlyph(course.id)}<figcaption>${escapeText(meta.subject)}. A mark for this course, not a result.</figcaption></figure>`;
  const pattern = /(<article class="sheet">\s*)(<p class="kicker">[\s\S]*?<\/p>\s*<h1>[\s\S]*?<\/h1>\s*<p class="stand">[\s\S]*?<\/p>(?:\s*<p class="status"[\s\S]*?<\/p>)?)/;
  if (!pattern.test(html)) {
    console.log(`no match ${course.id}`);
    writeFileSync(url, html);
    continue;
  }
  html = html.replace(pattern, `$1<div class="overview-grid"><div class="overview-copy">$2${facts}</div>${figure}</div>`);
  writeFileSync(url, html);
  console.log(`overview ${course.id}`);
}

function outcomesFrom(html) {
  const match = html.match(/<h2>[^<]*able to do[^<]*<\/h2>\s*<ul>([\s\S]*?)<\/ul>/i);
  if (!match) return "The lesson list on this page is the sequence. This overview does not add outcomes the course page does not state.";
  const items = [...match[1].matchAll(/<li>([\s\S]*?)<\/li>/g)].slice(0, 3).map((item) => item[1].replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim());
  return items.join(" ");
}

function escapeText(value) {
  return String(value).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}
