/* Inventory of registry laboratories and the forty Studio rooms. */

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { LABS } from "../src/learn/map.js";
import { chapters, rooms } from "../src/rooms.js";

const root = fileURLToPath(new URL("..", import.meta.url));
const rows = LABS.map((lab) => {
  const html = readFileSync(new URL(`../${lab.href}`, import.meta.url), "utf8");
  const scheme = html.match(/name="color-scheme" content="(light|dark)"/)?.[1] || "missing";
  const count = (pattern) => (html.match(pattern) || []).length;
  return {
    ...lab,
    scheme,
    inputs: count(/<input\b/g),
    ranges: count(/type="range"/g),
    buttons: count(/<button\b/g),
    svg: /<svg\b/.test(html),
    canvas: /<canvas\b/.test(html),
    webgl: /three\.module\.js|canvas class="gl"|id="gl"/.test(html),
    deniesSolver: /does not run CalculiX|does not run OpenSees|does not run Python|not CalculiX|not OpenSees/i.test(html),
  };
});

const lines = [];
lines.push("# Laboratory inventory and tests");
lines.push("");
lines.push(`The registry lists ${rows.length} laboratories. An earlier note of 167 is not this tree. Each row is the file named by \`LABS\` in \`src/learn/map.js\`.`);
lines.push("");
lines.push("The shared instrument moves the existing picture, controls, and readout. It does not replace the calculation. A typed number was added beside a range that did not already have one. A value outside the range is refused and the previous value stays.");
lines.push("");
lines.push("Automated checks in \`test/laboratory.test.js\` require the same 175 files as the registry, and \`acceptTypedValue\` refuses a non-finite value and a value outside the stated range.");
lines.push("");
lines.push("Browser checks in this phase opened the Course 05 shear and moment laboratory and the first Studio room. The other laboratories were read as files and were not each clicked. That limit is stated on every unopened row.");
lines.push("");
lines.push("| Lab | Medium | Inputs | Ranges | Colour | Opened |");
lines.push("| --- | --- | --- | --- | --- | --- |");
const opened = new Set(["courses/05-statics-structural-mechanics/labs/shear-moment.html"]);
for (const row of rows) {
  const medium = [row.svg ? "SVG" : "", row.canvas ? "Canvas" : "", row.webgl ? "WebGL" : ""].filter(Boolean).join(", ") || "markup";
  lines.push(`| ${row.courseId} ${row.title} | ${medium} | ${row.inputs} | ${row.ranges} | ${row.scheme} | ${opened.has(row.href) ? "opened" : "file only"} |`);
}
lines.push("");
lines.push(`Dark colour scheme: ${rows.filter((row) => row.scheme === "dark").length} of ${rows.length}.`);
lines.push(`Pages whose text already says a solver or Python is not run in the browser: ${rows.filter((row) => row.deniesSolver).length}.`);
lines.push("");
lines.push("Reset is added by the instrument when the page has fields and does not already have a reset button. Keyboard use of a range is the native input. The typed number is the precise alternative. Drag is not required.");
lines.push("");
const labPath = fileURLToPath(new URL("../docs/laboratories/LABORATORY_INVENTORY_AND_TESTS.md", import.meta.url));
mkdirSync(dirname(labPath), { recursive: true });
writeFileSync(labPath, lines.join("\n"));

const studio = [];
studio.push("# Studio interaction audit");
studio.push("");
studio.push(`Studio has ${rooms.length} rooms in ${chapters.length} chapters. The order below is \`src/rooms.js\`. The first room is \`${rooms[0].id}\`. The progress key remains \`studio-arrows-cleared\`.`);
studio.push("");
studio.push("The picture and the pass test share \`src/balance.js\`. This pass did not change a goal, a start vector, or the room order. A miss in the earlier chapters still uses the existing flight. Count rooms still do not fly.");
studio.push("");
studio.push("The hint now says the pointer and the arrow keys are the same move. Dragging empty space still looks around. Try still judges the room.");
studio.push("");
studio.push("Browser check: \`studio.html#/push\` was opened. The other 39 rooms were not each played in this phase. Their prompts and goals are listed from the source.");
studio.push("");
studio.push("| # | Room | Chapter | Goal | Prompt |");
studio.push("| --- | --- | --- | --- | --- |");
rooms.forEach((room, index) => {
  const prompt = String(room.prompt).replace(/\|/g, "/");
  studio.push(`| ${index + 1} | ${room.id} | ${room.chapter} | ${room.goal?.type || ""} | ${prompt} |`);
});
studio.push("");
const studioPath = fileURLToPath(new URL("../docs/studio/STUDIO_INTERACTION_AUDIT.md", import.meta.url));
mkdirSync(dirname(studioPath), { recursive: true });
writeFileSync(studioPath, studio.join("\n"));
console.log(`labs ${rows.length} dark ${rows.filter((row) => row.scheme === "dark").length} rooms ${rooms.length}`);
