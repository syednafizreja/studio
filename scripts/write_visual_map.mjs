/* Writes one map entry per registry lesson from the page and the visual plan. */

import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { COURSES } from "../src/learn/map.js";
import { lessonHref } from "../src/learn/map.js";
import { visualPlan } from "../src/atlas/visual/plan.js";

const root = new URL("../", import.meta.url);
const lines = [];
let count = 0;
lines.push("# Lesson visual map");
lines.push("");
lines.push("The registry in `src/learn/map.js` is the source of truth. The older expectation of 248 lessons in 14 courses is not this tree.");
lines.push("");
lines.push("The learning objective is the lesson's own stand paragraph, or its description when a stand is absent. The visual calls the course function named in the plan. It does not replace the lesson text.");
lines.push("");

for (const course of COURSES) {
  lines.push(`## Course ${course.id}. ${course.title}`);
  lines.push("");
  lines.push(`${course.lessons.length} lessons. ${course.lead}`);
  lines.push("");
  for (const lesson of course.lessons) {
    count += 1;
    const href = lessonHref(course, lesson);
    const html = readFileSync(new URL(href, root), "utf8");
    const stand = text(html.match(/<p class="stand">([\s\S]*?)<\/p>/)?.[1]) || text(html.match(/name="description" content="([^"]*)"/)?.[1]) || lesson.title;
    const plan = visualPlan(course.id, lesson.id);
    const has = {
      figure: /<figure|<svg/.test(html),
      table: /<table/.test(html),
      code: /<pre|<code/.test(html),
      equation: /<sup>|sum Fx|sigma|equation/i.test(html),
    };
    lines.push(`### ${course.id}-${lesson.id} ${lesson.file}`);
    lines.push("");
    lines.push(`- Lesson ID: ${course.id}-${lesson.id}`);
    lines.push(`- Title: ${lesson.title}`);
    lines.push(`- Actual learning objective: ${stand}`);
    lines.push(`- Main concept to visualise: ${plan.concept}`);
    lines.push(`- Best visual form: ${plan.form}`);
    lines.push(`- Whether interaction is useful: ${plan.interaction ? "Yes" : "No"}`);
    lines.push(`- Required inputs: ${plan.inputs}`);
    lines.push(`- Outputs: ${plan.outputs}`);
    lines.push(`- Equations connected to the visual: ${plan.equation}`);
    lines.push(`- Expected learner action: ${plan.action}`);
    lines.push(`- Verification check: ${plan.check}`);
    lines.push(`- Accessibility fallback: ${plan.fallback}`);
    lines.push(`- Implementation status: ${plan.status}`);
    lines.push(`- Already on the page: figure ${has.figure ? "yes" : "no"}, table ${has.table ? "yes" : "no"}, code ${has.code ? "yes" : "no"}, marked equation or superscript ${has.equation ? "yes" : "no"}.`);
    lines.push("");
  }
}

lines.splice(4, 0, `Count: ${count} lessons in ${COURSES.length} courses.`);
lines.splice(5, 0, "");
const target = fileURLToPath(new URL("../docs/visual-learning/LESSON_VISUAL_MAP.md", import.meta.url));
mkdirSync(dirname(target), { recursive: true });
writeFileSync(target, lines.join("\n"));
const coverage = coverageLines(count);
const coveragePath = fileURLToPath(new URL("../docs/visual-learning/COURSE_VISUAL_COVERAGE.md", import.meta.url));
writeFileSync(coveragePath, coverage);
console.log(`wrote ${count} lessons`);

function coverageLines(count) {
  const lines = [];
  lines.push("# Course visual coverage");
  lines.push("");
  lines.push(`Registry count: ${count} lessons in ${COURSES.length} courses. A course is not marked complete because a template exists. Each row names the scene that lesson actually mounts.`);
  lines.push("");
  lines.push("Browser checks in this phase opened one lesson in each of Courses 11, 12, 13, and 14, plus the Course 05 shear lesson from the previous pass. The other lessons are accounted for by the scene key and the static test that every lesson file loads the studio. They were not each clicked.");
  lines.push("");
  lines.push("| Lesson | Scene | Browser in this phase |");
  lines.push("| --- | --- | --- |");
  const opened = new Set(["05-06", "11-16", "12-12", "13-06", "14-11"]);
  for (const course of COURSES) {
    for (const lesson of course.lessons) {
      const id = `${course.id}-${lesson.id}`;
      const plan = visualPlan(course.id, lesson.id);
      lines.push(`| ${id} ${lesson.title} | ${plan.scene} | ${opened.has(id) ? "opened" : "not opened"} |`);
    }
  }
  lines.push("");
  return lines.join("\n");
}

function text(value) {
  if (!value) return "";
  return value.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim();
}

