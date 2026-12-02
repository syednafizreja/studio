import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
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
  assert.equal(home.includes("\u2013"), false);
  assert.equal(homeCss.includes("\u2014"), false);
  assert.equal(homeCss.includes("\u2013"), false);
});

test("the hero states the promise and the live boundary", () => {
  assert.match(home, /From first principles to research-grade engineering/);
  assert.match(home, /Build the mathematical understanding, computational skills and research judgement/);
  assert.match(home, /id="start"[^>]*href="studio\.html#\/push"[^>]*>Start learning/);
  assert.match(home, /id="curriculum"[^>]*href="#paths"[^>]*>Explore the curriculum/);
  assert.match(home, /id="launch"[^>]*href="studio\.html#\/push"[^>]*>Open Studio/);
  assert.match(home, /It is not open/);
  assert.match(home, /Physical system/);
  assert.match(home, /Mathematical model/);
  assert.match(home, /Numerical result/);
  assert.match(home, /not a result from a project/);
});

test("the method, curriculum, tools, and laboratories are marked honestly", () => {
  for (const label of [
    "Physical understanding",
    "Mathematical formulation",
    "Computational implementation",
    "Engineering simulation",
    "Verification and validation",
    "Research and defence",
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
    "Available now",
    "In development",
    "No pathway is in development",
    "Planned",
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
