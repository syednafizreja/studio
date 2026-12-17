import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { workedJoint } from "../courses/01-engineering-foundations/js/foundations.js";
import { revealWorkedSolution, resetWorkedSolution } from "../courses/01-engineering-foundations/js/course.js";
import {
  CAMPAIGNS,
  COURSES,
  PATHWAYS,
  RESEARCH,
  courseById,
  externalRequiredIds,
  requiredCourseIds,
  reviewCourseIds,
} from "../src/learn/map.js";

const root = fileURLToPath(new URL("..", import.meta.url));

function read(relative) {
  return readFileSync(new URL(relative, import.meta.url), "utf8");
}

const BANNED = [
  "nonlinear seismic analysis of structural systems",
  "finite element shell analysis and buckling",
  "life-cycle assessment and low-carbon structural design",
];

test("course 09, 10, and 13 leads match the pages and drop the old claims", () => {
  const expected = {
    "09": "One mass on a spring, then modes, a response spectrum, a teaching hysteresis loop, and a small OpenSeesPy history.",
    "10": "Curvature, membrane and bending, force density, an educational shell, linear buckling, and a geometric nonlinear path.",
    "13": "A functional unit, a system boundary, and a synthetic member screen.",
  };
  const catalogue = read("../courses.html");
  for (const [id, phrase] of Object.entries(expected)) {
    const course = courseById(id);
    assert.match(course.lead, new RegExp(phrase.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    const index = read(`../courses/${course.folder}/index.html`);
    assert.match(index, new RegExp(course.lead.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(catalogue, new RegExp(course.lead.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    for (const banned of BANNED) assert.equal(index.includes(banned), false, `${id} ${banned}`);
  }
  const readme = read("../README.md");
  for (const banned of BANNED) assert.equal(readme.includes(banned), false, banned);
  assert.match(readme, /\[the public site\]\(https:\/\/syednafizreja\.github\.io\/studio\/\)/);
  assert.match(readme, /\[pathways\.html\]\(https:\/\/syednafizreja\.github\.io\/studio\/pathways\.html\)/);
  assert.match(readme, /\[research\.html\]\(https:\/\/syednafizreja\.github\.io\/studio\/research\.html\)/);
  assert.equal(readme.includes("The Academy is at."), false);
  assert.match(readme, /An explain box stores a short written response/);
  assert.match(readme, /16 courses|Sixteen taught courses/);
  assert.match(readme, /264 lessons/);
  assert.match(readme, /175 laboratories/);
});

test("required, review, and later connections do not collapse into one list", () => {
  const ids = new Set(COURSES.map((course) => course.id));
  assert.equal(COURSES.length, 16);
  for (const course of COURSES) {
    assert.ok(Array.isArray(course.requiredPrerequisites), course.id);
    assert.ok(Array.isArray(course.recommendedReview), course.id);
    assert.ok(Array.isArray(course.advancedContext), course.id);
    const required = new Set(requiredCourseIds(course));
    for (const item of course.recommendedReview) {
      assert.equal(required.has(item.course), false, `${course.id} reviews ${item.course}`);
    }
    for (const item of [...course.requiredPrerequisites, ...course.recommendedReview, ...course.advancedContext]) {
      if (item.course) assert.equal(ids.has(item.course), true, `${course.id} -> ${item.course}`);
      assert.match(item.competency, /\S/);
    }
    assert.deepEqual(course.recommends, requiredCourseIds(course), course.id);
    const index = read(`../courses/${course.folder}/index.html`);
    const lesson = read(`../courses/${course.folder}/lessons/${course.lessons[0].file}`);
    for (const item of course.requiredPrerequisites) {
      assert.equal(index.includes(item.competency), true, `${course.id} index ${item.competency}`);
      assert.equal(lesson.includes(item.competency), true, `${course.id} lesson ${item.competency}`);
      if (item.course) {
        const href = `../${courseById(item.course).folder}/index.html`;
        assert.equal(index.includes(href), true, `${course.id} link ${item.course}`);
        assert.equal(existsSync(new URL(`../courses/${course.folder}/${href}`, import.meta.url)), true);
      }
    }
    assert.equal(index.includes("<dt>Prerequisites</dt>"), false, course.id);
    assert.equal(index.includes("This course assumes"), false, course.id);
    assert.equal(lesson.includes("Courses 01 to 11"), false, course.id);
    assert.equal(lesson.includes("Courses 01 to 14"), false, course.id);
    assert.equal(lesson.includes("Courses 09 to 15"), false, course.id);
  }
  assert.deepEqual(requiredCourseIds(courseById("12")), ["01", "03", "05"]);
  assert.deepEqual(requiredCourseIds(courseById("15")), ["05", "14"]);
  assert.deepEqual(requiredCourseIds(courseById("16")), ["15"]);
  const visiting = new Set();
  function walk(id, stack) {
    if (stack.includes(id)) assert.fail(stack.concat(id).join(">"));
    if (visiting.has(id)) return;
    visiting.add(id);
    for (const next of requiredCourseIds(courseById(id))) walk(next, stack.concat(id));
  }
  for (const course of COURSES) walk(course.id, []);
});

test("pathways name external requirements and do not claim to be complete programmes", () => {
  assert.equal(PATHWAYS.length, 12);
  const page = read("../pathways.html");
  assert.match(page, /Available does not mean a path contains every course it depends on/);
  for (const path of PATHWAYS) {
    assert.equal(path.publication, "available", path.id);
    assert.equal(existsSync(new URL(`../${path.href}`, import.meta.url)), true, path.href);
    assert.equal(existsSync(new URL(`../${path.entryLesson}`, import.meta.url)), true, path.entryLesson);
    assert.match(page, new RegExp(path.outsideScope.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(page, new RegExp(path.entryLesson.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(page, /Open this path's first lesson/);
    assert.equal(page.includes("Begin at the first lesson"), false);
    assert.match(path.outsideScope, /Available does not mean the path contains every course it depends on/);
    const external = externalRequiredIds(path);
    for (const id of external) assert.equal(path.courses.includes(id), false, `${path.id} lists ${id}`);
    const row = page.slice(page.indexOf(`data-pathway="${path.id}"`), page.indexOf(`data-pathway="${path.id}"`) + 2500);
    assert.equal(row.includes("self-contained"), false, path.id);
    assert.equal(row.includes("complete programme"), false, path.id);
  }
  assert.deepEqual(externalRequiredIds(PATHWAYS.find((path) => path.id === "01")), ["02"]);
  assert.ok(externalRequiredIds(PATHWAYS.find((path) => path.id === "04")).includes("07"));
});

test("published dossiers link, and interactive campaigns stay planned", () => {
  assert.equal(RESEARCH.length, 7);
  assert.equal(CAMPAIGNS.length, 7);
  for (const dossier of RESEARCH) {
    assert.equal(dossier.publication, "available");
    assert.equal(dossier.kind, "dossier");
    assert.equal(existsSync(new URL(`../${dossier.href}`, import.meta.url)), true, dossier.href);
  }
  for (const campaign of CAMPAIGNS) {
    assert.equal(campaign.publication, "planned");
    assert.equal(campaign.kind, "campaign");
    assert.equal(campaign.href, undefined);
  }
});

test("lesson 04 hides the cable tensions until a pass or an explicit reveal", () => {
  const html = read("../courses/01-engineering-foundations/lessons/04-equilibrium.html");
  const courseJs = read("../courses/01-engineering-foundations/js/course.js");
  const open = html.indexOf('<div id="worked-solution" hidden>');
  const close = html.indexOf("</div>", open);
  const hidden = html.slice(open, close);
  const visible = html.slice(0, open) + html.slice(close);
  assert.ok(open > html.indexOf('data-source="workedB"'));
  for (const token of ["7.321", "8.966", "3.536"]) {
    assert.equal(hidden.includes(token), true, token);
    assert.equal(visible.includes(token), false, token);
  }
  assert.equal(courseJs.includes("Yours differs by"), false);
  assert.match(courseJs, /missWithoutAnswer\(form\)/);
  assert.match(courseJs, /form\.dataset\.source === "workedB"/);
  assert.equal(Number(workedJoint().tensionB.toFixed(3)), 8.966);
  assert.equal(Number(workedJoint().tensionA.toFixed(3)), 7.321);

  const block = { hidden: true };
  const forms = [];
  const documentStub = {
    getElementById(id) {
      return id === "worked-solution" ? block : { addEventListener() {} };
    },
    querySelectorAll(selector) {
      if (selector === "form[data-check]") return forms;
      return [];
    },
  };
  const previous = globalThis.document;
  globalThis.document = documentStub;
  try {
    revealWorkedSolution();
    assert.equal(block.hidden, false);
    resetWorkedSolution();
    assert.equal(block.hidden, true);
  } finally {
    globalThis.document = previous;
  }
  assert.equal(root.includes("studio"), true);
});
