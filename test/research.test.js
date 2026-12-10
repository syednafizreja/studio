import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { RESEARCH } from "../src/learn/map.js";
import { documents } from "../src/learn/research-html.js";
import { PROJECTS } from "../src/learn/research.js";

const root = new URL("../", import.meta.url);

function read(relative) {
  return readFileSync(new URL(relative, root), "utf8").replace(/\r\n/g, "\n");
}

const pages = documents();

test("the public research pages match the registry", () => {
  assert.equal(PROJECTS.length, 7);
  assert.deepEqual(RESEARCH.map((item) => item.title), PROJECTS.map((item) => item.title));
  assert.deepEqual(RESEARCH.map((item) => item.publication), PROJECTS.map(() => "planned"));
  for (const [relative, html] of Object.entries(pages)) {
    assert.equal(read(relative), html, relative);
    assert.equal(html.includes("\u2014"), false, relative);
    assert.equal(html.includes("\u2013"), false, relative);
    assert.equal(html.includes("docs/"), false, relative);
    assert.equal(html.includes("state-of-the-art"), false, relative);
    assert.equal(html.includes("novel"), false, relative);
    assert.equal(html.includes("proven"), false, relative);
    assert.equal(html.includes("peer-reviewed"), false, relative);
    assert.equal(html.includes("accredited"), false, relative);
  }
});

test("every study keeps its question, revision, limits, and repository", () => {
  const hub = pages["research.html"];
  const home = read("index.html");
  assert.match(home, /id="projects"/);
  assert.match(home, /id="research"/);
  assert.match(home, /href="research\.html"/);
  assert.match(home, /id="research-entry"[^>]*href="research\.html"/);
  for (const project of PROJECTS) {
    assert.equal(home.includes(project.title), true, project.title);
    assert.equal(hub.includes(project.title), true, project.title);
    assert.equal(hub.includes(project.question), true, project.question);
    assert.equal(hub.includes(project.classification), true, project.classification);
    assert.match(hub, new RegExp(project.repo.url.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(project.repo.url, /^https:\/\/github\.com\/syednafizreja\/[A-Za-z0-9_.-]+$/);
    const page = pages[`research/${project.slug}/index.html`];
    assert.equal(page.includes(project.revision), true, project.revision);
    assert.equal(page.includes(project.question), true, project.question);
    for (const limit of project.limitations) {
      assert.equal(page.includes(limit), true, `${project.id}: ${limit}`);
    }
    for (const result of project.results) {
      assert.equal(page.includes(result.value), true, `${project.id}: ${result.value}`);
      assert.equal(page.includes(result.kind), true, result.kind);
    }
    assert.match(page, /<table>/);
    assert.match(page, /<caption>/);
    assert.match(page, /Verification and limitations/);
    assert.match(page, /Related courses are classroom work/);
  }
});

test("the audited numerical limits stay in the project pages", () => {
  const diaphragm = pages["research/diaphragm-rom-seismic/index.html"];
  assert.match(diaphragm, /588 of 605/);
  assert.match(diaphragm, /0\.71535230005656/);
  assert.match(diaphragm, /44 medians/);
  assert.match(diaphragm, /not an externally validated predictive model/);
  assert.match(diaphragm, /No laboratory diaphragm test/);
  const shell = pages["research/shellbench/index.html"];
  assert.match(shell, /0\.0566346/);
  assert.match(shell, /0\.143377/);
  assert.match(shell, /not a life-cycle total/);
  assert.match(shell, /not a seismic-safety claim/);
  const ribs = pages["research/ribs-versus-thickness/index.html"];
  assert.match(ribs, /\+16\.05 percent/);
  assert.match(ribs, /\+25\.74 percent/);
  assert.match(ribs, /-31\.10 percent/);
  assert.match(ribs, /not support/);
  const diagrid = pages["research/diagrid-seismic-opt/index.html"];
  assert.match(diagrid, />80</);
  assert.match(diagrid, />160</);
  assert.match(diagrid, /620\.9 kgCO2e/);
  assert.match(diagrid, /142 of 160/);
  assert.match(diagrid, /-0\.154299/);
  assert.match(diagrid, /does not call niti_update/);
  assert.match(diagrid, /No physical shake-table validation/);
  const niti = pages["research/niti-constitutive/index.html"];
  assert.match(niti, /1\.8504164817172542e-10/);
  assert.match(niti, /-1\.700029006457271e-15 MJ\/m³/);
  assert.match(niti, /minimum_cyclic_dissipation_MPa/);
  assert.match(niti, /did not rerun the check/);
  assert.match(niti, /7\.28 percent on eps_L/);
  assert.match(niti, /not validation against an alloy/);
  assert.match(niti, /does not integrate this map/);
  const pavement = pages["research/pavement-carbon/index.html"];
  assert.match(pavement, /4\.414 t to 3\.246 t/);
  assert.match(pavement, /n = 1500, seed 2026/);
  assert.match(pavement, /No field measurement was opened/);
  assert.match(pavement, /does not confirm a journal decision/);
});
