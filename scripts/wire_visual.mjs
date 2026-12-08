/* Adds the visual studio to every registry lesson. Laboratories stay as they are. */

import { readFileSync, writeFileSync } from "node:fs";
import { COURSES } from "../src/learn/map.js";
import { lessonHref } from "../src/learn/map.js";

const root = new URL("../", import.meta.url);
let wired = 0;
for (const course of COURSES) {
  for (const lesson of course.lessons) {
    const url = new URL(lessonHref(course, lesson), root);
    let html = readFileSync(url, "utf8");
    if (!html.includes("src/atlas/visual/mount.js")) {
      html = html.replace(
        "</body>",
        '  <script type="module" src="../../../src/atlas/visual/mount.js"></script>\n</body>',
      );
      wired += 1;
    }
    if (!html.includes("src/atlas/visual.css")) {
      html = html.replace(
        "</head>",
        '  <link rel="stylesheet" href="../../../src/atlas/tokens.css">\n  <link rel="stylesheet" href="../../../src/atlas/visual.css">\n</head>',
      );
    }
    writeFileSync(url, html);
  }
}
console.log(`wired ${wired} lessons, registry ${COURSES.reduce((sum, course) => sum + course.lessons.length, 0)}`);
