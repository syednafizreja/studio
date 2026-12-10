import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";
import { rooms } from "../src/rooms.js";

const home = readFileSync(new URL("../index.html", import.meta.url), "utf8");
const pathways = readFileSync(new URL("../pathways.html", import.meta.url), "utf8");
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
  assert.equal(home.includes("\u2013"), false);
  assert.equal(homeCss.includes("\u2014"), false);
  assert.equal(homeCss.includes("\u2013"), false);
});

test("the hero states the promise and the live boundary", () => {
  assert.match(home, /Understand the forces\. Build the model\. Discover the behaviour\./);
  assert.match(home, /Learn the mathematics, mechanics and computational methods/);
  assert.match(home, /not a degree and not a certificate/);
  assert.match(home, /The pages are free/);
  assert.match(home, /Change the load on a beam and watch the bending moment update/);
  assert.match(home, /href="#your-learning"/);
  assert.match(home, /Start with Course 01/);
  assert.match(home, /Continue learning/);
  assert.match(home, /Explore the curriculum/);
  assert.match(home, /id="begin"[^>]*data-continue="primary"[^>]*href="courses\.html"[^>]*>Start learning/);
  assert.match(home, /class="go header-start" data-continue="primary" href="courses\.html">Start learning/);
  assert.match(home, /id="curriculum"[^>]*href="courses\.html"[^>]*>Explore the curriculum/);
  assert.match(home, /id="research-entry"[^>]*href="research\.html"[^>]*>Research dossiers/);
  assert.match(home, /id="launch"[^>]*href="studio\.html#\/push"[^>]*>Open the Studio/);
  assert.match(home, /id="opening-check"/);
  assert.match(home, /id="beam-note"/);
  assert.match(home, /does not clear a room, and it is not a certificate/);
  assert.match(home, /Change the load/);
  assert.equal(home.includes("Move the load"), false);
  assert.equal(home.includes("Start from the beginning"), false);
  assert.match(home, /src\/atlas\/beam-model\.js|src\/atlas\/beam-stage\.js/);
  assert.match(home, /It is not open/);
  assert.match(home, /Physical system/);
  assert.match(home, /Mathematical model/);
  assert.match(home, /Numerical result/);
  assert.match(home, /not a result from a project/);
  assert.equal(home.includes("Four paths stay planned"), false);
  assert.equal(home.includes("Pathways 06, 07, and 08 are only partly open"), false);
  const hero = home.slice(home.indexOf('<section class="hero">'), home.indexOf('id="method"'));
  assert.equal(hero.includes("Engineering Mathematics and Computational Foundations"), false);
});

test("the method, curriculum, tools, and laboratories are marked honestly", () => {
  for (const label of [
    "Physical understanding",
    "Mathematical formulation",
    "Computational implementation",
    "Engineering simulation",
    "Verification and validation",
    "Research and defence",
    "Available now",
    "A force, and a point that stays when the forces cancel",
    "ShellForm are not lessons here yet",
    "Beam and frame mechanics",
    "Computational geometry",
    "Mesh generation",
    "Finite element analysis",
    "Shell stability and buckling",
    "Seismic response",
    "Constitutive behaviour",
    "Optimisation",
    "OpenSeesPy",
    "CalculiX",
    "Gmsh",
    "not a course, and it is not a claim that a learner has mastered the tool",
  ]) {
    assert.equal(home.includes(label), true, label);
  }
  assert.equal(home.includes('data-state="development"'), false);
  for (const label of [
    "Engineering and mathematical foundations",
    "Programming and scientific computing",
    "Computational geometry and parametric design",
    "Structural mechanics and numerical methods",
    "Finite element methods",
    "Computational materials",
    "Seismic engineering",
    "Optimisation and uncertainty",
    "Sustainable engineering and carbon assessment",
    "Research software and reproducibility",
    "Scientific research and publication",
    "Advanced research specialisations",
    "In development",
    "No pathway is in development",
    "Planned",
  ]) {
    assert.equal(pathways.includes(label), true, label);
  }
  assert.equal(pathways.includes('data-state="development"'), false);
  assert.match(home, /href="studio\.html#\/rope"/);
  assert.match(home, /href="studio\.html#\/sag"/);
  assert.match(home, /href="studio\.html#\/depth"/);
  assert.match(home, /href="studio\.html#\/cut"/);
});

test("projects, publication, and the viva stay inside the evidence", () => {
  for (const label of [
    "Diaphragm nonlinear seismic verification",
    "ShellBench whole-building embodied carbon",
    "ShellForm form-finding and shell stability",
    "Ribs versus optimised thickness",
    "Diagrid seismic optimisation",
    "NiTi constitutive modelling",
    "Pavement mechanics and carbon assessment",
    "Engineering question",
    "Main methods",
    "Tools involved",
    "Learning outcome",
    "Educational status",
    "Source research",
    "Academy dossier",
    "not a page on this site",
    "Interactive module",
    "https://github.com/syednafizreja/diaphragm-rom-seismic",
    "https://github.com/syednafizreja/ShellBench",
    "https://github.com/syednafizreja/ShellForm",
    "https://github.com/syednafizreja/ShellLab",
    "https://github.com/syednafizreja/stress-line-ribs-shell-buckling",
    "https://github.com/syednafizreja/diagrid-seismic-opt",
    "https://github.com/syednafizreja/nano-wma-pavement-carbon",
    "5.66%",
    "14.3%",
    "one decimal place",
    "5.7%",
    "32 of 33",
    "A1-A3",
    "not a life-cycle total",
    "not a seismic-safety claim",
    "not the one-dimensional NiTi return map",
    "not the structural fuse",
    "Research question",
    "Literature review",
    "Hypothesis",
    "Model construction",
    "Verification",
    "Validation",
    "Parametric investigation",
    "Interpretation",
    "Manuscript",
    "Peer review",
    "Defence",
    "novelty, evidence, and methodological rigour",
    "Why did you select this method?",
    "What assumptions does your model make?",
    "How did you verify the numerical result?",
    "What could make the result wrong?",
    "What alternatives did you consider?",
    "How would you improve or extend the research?",
    "Beginner",
    "Undergraduate",
    "Graduate",
    "not a certificate",
    "not a proficiency",
  ]) {
    assert.equal(home.includes(label), true, label);
  }
  assert.equal(home.includes("Erasmus"), false);
  assert.equal(home.includes("docs/"), false);
  assert.equal(home.includes("laboratories.html"), false);
  assert.equal(home.includes("projects.html"), false);
});

test("academy navigation, contribution, and files resolve", () => {
  for (const label of [
    "Home",
    "Learning paths",
    "Laboratories",
    "Projects",
    "Research",
    "About",
    "https://github.com/syednafizreja/studio",
    "https://orcid.org/0009-0002-7162-7890",
    "CC BY 4.0",
    ">MIT<",
    "version 0.5.0",
    "aria-controls=\"site-nav\"",
    "prefers-reduced-motion",
  ]) {
    const haystack = label === "prefers-reduced-motion" ? homeCss : home;
    assert.equal(haystack.includes(label), true, label);
  }
  const ids = new Set([...home.matchAll(/\sid="([^"]+)"/g)].map((match) => match[1]));
  for (const href of home.matchAll(/href="#([^"]+)"/g)) {
    assert.equal(ids.has(href[1]), true, href[1]);
  }
  for (const file of ["LICENSE", "CITATION.cff", "studio.html", "vendor/three/LICENSE", "vendor/fonts/LICENSE-OFL.txt"]) {
    assert.equal(existsSync(new URL(`../${file}`, import.meta.url)), true, file);
  }
  assert.match(homeCss, /button:focus-visible/);
  assert.match(homeCss, /@media \(max-width: 860px\)/);
});

test("the footer lists every taught course", () => {
  const block = home.match(/id="footer-courses"[\s\S]*?<\/nav>/);
  assert.ok(block, "footer course nav is present");
  for (const n of ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16"]) {
    assert.match(block[0], new RegExp(`>Course ${n}<`));
  }
  assert.match(block[0], /courses\/14-research-software-reproducibility\/index\.html/);
  const homeJs = readFileSync(new URL("../src/learn/home.js", import.meta.url), "utf8");
  assert.match(homeJs, /paintFooterCourses/);
  assert.match(homeJs, /COURSES\.filter/);
});

test("skip-link colours are locked above the course link rule", () => {
  const css = readFileSync(new URL("../src/style.css", import.meta.url), "utf8");
  const courseCss = readFileSync(new URL("../courses/01-engineering-foundations/css/course.css", import.meta.url), "utf8");
  assert.match(css, /--skip-bg: #1c1915;/);
  assert.match(css, /--skip-ink: #f4f1ea;/);
  assert.match(css, /--faint: #84837f;/);
  assert.match(css, /body\.course a\.skip/);
  assert.match(css, /\[data-surface="editorial"\]/);
  assert.match(css, /\[data-surface="laboratory"\]/);
  assert.equal(css.includes("#6b6a66"), false);
  assert.match(courseCss, /body\.course a\.skip/);
  assert.match(courseCss, /var\(--skip-ink\)/);
});
