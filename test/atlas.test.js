import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import {
  beamNote,
  beamState,
  downwardDeflectionM,
  formatDeflection,
  saggingMomentNm,
  teachingConfig,
} from "../src/atlas/beam-model.js";
import { midspanDeflectionClosedM, midspanMomentNm } from "../courses/14-research-software-reproducibility/js/repro.js";

test("the homepage beam is the Course 14 closed form", () => {
  const published = beamState(12000);
  assert.equal(published.left, 48000);
  assert.equal(published.right, 48000);
  assert.equal(published.moment, 96000);
  assert.equal(published.stress, 72e6);
  assert.ok(Math.abs(published.deflection - 8 / 525) < 1e-12);
  assert.match(formatDeflection(published.deflection), /8\/525 m/);
  const raised = beamState(18000);
  assert.equal(raised.left, 72000);
  assert.equal(raised.moment, 144000);
  assert.equal(raised.stress, 108e6);
  const config = teachingConfig(12000);
  const mid = config.span_m / 2;
  assert.ok(Math.abs(downwardDeflectionM(config, mid) - midspanDeflectionClosedM(config)) < 1e-9);
  assert.ok(Math.abs(saggingMomentNm(config, mid) - midspanMomentNm(config.span_m, config.load_N_per_m)) < 1e-9);
  assert.match(beamNote(12000), /Load 12 kN\/m\. Midspan moment 96 kN m\./);
  assert.match(beamNote(18000), /Midspan moment 144 kN m\./);
  assert.equal(beamNote(12000).includes("\u2014"), false);
});

test("atlas pages keep the registry and avoid a dash that the house style rejects", () => {
  for (const file of ["index.html", "courses.html", "pathways.html", "learning.html", "research.html"]) {
    const html = readFileSync(new URL(`../${file}`, import.meta.url), "utf8");
    assert.equal(html.includes("\u2014"), false, file);
    assert.equal(html.includes("\u2013"), false, file);
    assert.match(html, /color-scheme" content="light"/);
  }
  const home = readFileSync(new URL("../index.html", import.meta.url), "utf8");
  const ids = new Set([...home.matchAll(/\sid="([^"]+)"/g)].map((match) => match[1]));
  for (const href of home.matchAll(/href="#([^"]+)"/g)) {
    assert.equal(ids.has(href[1]), true, href[1]);
  }
});
