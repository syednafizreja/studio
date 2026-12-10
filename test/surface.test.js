import assert from "node:assert/strict";
import { readdirSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (name === ".git" || name === "node_modules" || name === ".venv" || name === "vendor" || name === "studio") continue;
    const full = path.join(dir, name);
    if (statSync(full).isDirectory()) walk(full, out);
    else if (name.endsWith(".html")) out.push(full);
  }
  return out;
}

export function expectedScheme(rel, html) {
  const norm = rel.replace(/\\/g, "/");
  if (norm === "studio.html") return "dark";
  const body = (html.match(/<body\b[^>]*>/i) || [""])[0];
  const lesson = (body.match(/data-lesson="([^"]*)"/) || [])[1] || "";
  const classes = (body.match(/class="([^"]*)"/) || [])[1] || "";
  if (norm.includes("/labs/") || classes.split(/\s+/).includes("lab") || /data-lab=/.test(body) || lesson === "lab") {
    return "dark";
  }
  return "light";
}

test("the colour scheme matches the page surface", () => {
  const mismatches = [];
  for (const full of walk(root)) {
    const rel = path.relative(root, full);
    const html = readFileSync(full, "utf8");
    const meta = html.match(/<meta name="color-scheme" content="(light|dark)">/);
    assert.ok(meta, `${rel} has no colour scheme`);
    const expected = expectedScheme(rel, html);
    if (meta[1] !== expected) mismatches.push(`${rel} is ${meta[1]}, expected ${expected}`);
  }
  assert.deepEqual(mismatches, []);
});
