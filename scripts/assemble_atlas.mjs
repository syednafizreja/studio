/* Builds the Phase 1 Atlas pages from the current Academy HTML and the registry. */

import { readFileSync, writeFileSync } from "node:fs";
import { courseById, courseHref, COURSES, PATHWAYS } from "../src/learn/map.js";
import { beamSvg, readoutList } from "../src/atlas/beam-model.js";
import { courseGlyph } from "../src/atlas/figures.js";
import { COURSE_META, levelLabel } from "../src/atlas/meta.js";
import { labCount, labCountLabel, lessonCountLabel, publicationLabel, publicationState } from "../src/learn/front.js";

const indexPath = new URL("../index.html", import.meta.url);
let home = readFileSync(indexPath, "utf8");
if (home.includes('id="beam-stage"')) {
  console.log("index already assembled");
} else {
  home = home.replace('class="home"', 'class="home atlas"');
  home = home.replace(
    /<link rel="stylesheet" href="src\/learn\/learn\.css">\r?\n/,
    '<link rel="stylesheet" href="src/learn/learn.css">\n  <link rel="stylesheet" href="src/atlas/tokens.css">\n  <link rel="stylesheet" href="src/atlas/atlas.css">\n',
  );
  home = home.replace(/<header>[\s\S]*?<\/header>/, header("home"));
  home = home.replace(/<section class="hero">[\s\S]*?<\/section>/, hero());
  const paths = extract(home, "paths");
  home = home.slice(0, paths.sectionStart) + teaser() + home.slice(paths.end);
  const learning = extract(home, "your-learning");
  const learningHtml = page({
    title: "Your learning. Computational Engineering Academy",
    description: "Progress stored in this browser. Not a grade and not a certificate.",
    current: "learning",
    main: `<main id="main">\n${crumbs("Your learning")}\n${learning.html}\n</main>`,
    extra: '<script type="module" src="src/learn/home.js"></script>',
  });
  writeFileSync(new URL("../learning.html", import.meta.url), learningHtml);
  home = home.slice(0, learning.sectionStart) + shortLearning() + home.slice(learning.end);
  home = home.replace('href="#paths"', 'href="pathways.html"');
  home = home.replace(
    '<h2 id="catalogue-heading">Sixteen taught courses</h2>',
    `<h2 id="catalogue-heading">Sixteen taught courses</h2>\n${selectedCourses()}`,
  );
  if (!home.includes('src/atlas/beam-stage.js')) {
    home = home.replace(
      '<script type="module" src="src/learn/home.js"></script>',
      '<script type="module" src="src/atlas/beam-stage.js"></script>\n  <script type="module" src="src/learn/home.js"></script>',
    );
  }
  writeFileSync(indexPath, home);
  console.log("wrote index.html and learning.html");
}

writeFileSync(new URL("../pathways.html", import.meta.url), pathwayPage());
writeCourses();
console.log("wrote pathways.html and courses.html");

function extract(html, id) {
  const start = html.indexOf(`id="${id}"`);
  if (start < 0) throw new Error(`missing ${id}`);
  const sectionStart = html.lastIndexOf("<section", start);
  const close = html.indexOf("</section>", start);
  if (sectionStart < 0 || close < 0) throw new Error(`section ${id}`);
  const end = close + "</section>".length;
  return { html: html.slice(sectionStart, end), sectionStart, end };
}

function header(current) {
  const item = (id, href, label) => {
    const here = current === id ? ' aria-current="page"' : "";
    return `<a class="nav-link" href="${href}"${here}>${label}</a>`;
  };
  const home = current === "home" ? "#top" : "index.html";
  const labs = current === "home" ? "#laboratories" : "index.html#laboratories";
  const about = current === "home" ? "#about" : "index.html#about";
  return `<header>
    <a class="mark" href="${home}">
      <span class="mark-full">Computational Engineering Academy</span>
      <span class="mark-short">Academy</span>
    </a>
    <button type="button" class="menu" id="menu" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <a class="go header-start" data-continue="primary" href="courses.html">Continue</a>
    <nav id="site-nav" aria-label="Academy">
      ${item("home", home, "Home")}
      ${item("courses", "courses.html", "Courses")}
      ${item("paths", "pathways.html", "Learning paths")}
      ${item("labs", labs, "Laboratories")}
      ${item("learning", "learning.html", "Your learning")}
      ${item("studio", "studio.html#/push", "Studio")}
      ${item("research", "research.html", "Research")}
      ${item("about", about, "About")}
    </nav>
  </header>`;
}

function menuScript() {
  return `<script>
    (function () {
      var menu = document.getElementById("menu");
      var nav = document.getElementById("site-nav");
      function closeMenu() {
        if (!menu || !nav) return;
        nav.classList.remove("is-open");
        menu.setAttribute("aria-expanded", "false");
        menu.textContent = "Menu";
      }
      if (menu && nav) {
        menu.addEventListener("click", function () {
          var open = nav.classList.toggle("is-open");
          menu.setAttribute("aria-expanded", open ? "true" : "false");
          menu.textContent = open ? "Close" : "Menu";
        });
        nav.addEventListener("click", function (event) {
          if (event.target.closest("a")) closeMenu();
        });
        document.addEventListener("keydown", function (event) {
          if (event.key === "Escape") closeMenu();
        });
      }
    })();
  </script>`;
}

function crumbs(current) {
  return `<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span aria-current="page">${current}</span></nav>`;
}

function page({ title, description, current, main, extra = "" }) {
  return `<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${title}</title>
  <meta name="description" content="${description}">
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%231e3a8a' stroke-width='2'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="src/style.css">
  <link rel="stylesheet" href="src/home.css">
  <link rel="stylesheet" href="src/learn/learn.css">
  <link rel="stylesheet" href="src/atlas/tokens.css">
  <link rel="stylesheet" href="src/atlas/atlas.css">
</head>
<body class="home atlas" id="top" data-surface="editorial">
  <a class="skip" href="#main">Skip to content</a>
  ${header(current)}
  ${main}
  <footer class="site-footer">
    <div class="sheet footer-grid">
      <div>
        <p class="footer-name">Computational Engineering Academy</p>
        <p>Syed Nafiz Reja Hasib. Cite <a href="CITATION.cff">CITATION.cff</a>, Studio version 0.5.0.</p>
      </div>
      <nav aria-label="Footer">
        <a href="index.html">Home</a>
        <a href="courses.html">Courses</a>
        <a href="pathways.html">Learning paths</a>
        <a href="learning.html">Your learning</a>
        <a href="research.html">Research</a>
        <a href="studio.html#/push">Studio</a>
      </nav>
    </div>
  </footer>
  ${extra}
  ${menuScript()}
</body>
</html>
`;
}

function hero() {
  return `<section class="hero">
      <div class="atlas-hero">
        <div>
          <p class="kicker">Computational Engineering Academy</p>
          <h1 class="atlas-display">Understand the forces. Build the model. Discover the behaviour.</h1>
          <p class="lead">Learn the mathematics, mechanics and computational methods behind the courses and the research studies on this site. This is not a degree and not a certificate.</p>
          <p class="stand">The pages are free. Begin with <a href="courses/01-engineering-foundations/index.html">Course 01</a>. <a href="#your-learning">Continue</a> uses the record already in this browser. The catalogue is the full list. Studio is the picture of the first ideas. It does not replace the lessons.</p>
          <div class="actions">
            <a class="go" id="begin" href="courses/01-engineering-foundations/index.html">Start from the beginning</a>
            <a class="go" id="curriculum" href="courses.html">Explore the curriculum</a>
            <a class="go js-start" id="launch" href="studio.html#/push">Open the Studio</a>
          </div>
          <p class="quiet-row"><a id="research-entry" href="#projects">Explore research</a></p>
        </div>
        <div class="instrument" id="beam-instrument">
          <p class="kicker">Educational model</p>
          <div id="beam-figure">${beamSvg()}</div>
          <p class="eq-panel">M = w L<sup>2</sup> / 8</p>
          <div class="beam-controls">
            <label for="beam-load">Uniform load
              <input id="beam-load" type="range" min="1000" max="30000" step="500" value="12000">
            </label>
            <output id="beam-load-value" for="beam-load">12000 N/m</output>
            <button type="button" id="beam-load-down">Less</button>
            <button type="button" id="beam-load-up">More</button>
            <button type="button" id="beam-reset">Reset view</button>
          </div>
          <div id="beam-readout">${readoutList()}</div>
          <ol class="legend">
            <li><span class="swatch load"></span> Load, labelled</li>
            <li><span class="swatch reaction"></span> Reaction, labelled</li>
            <li><span class="swatch deflection"></span> Deflection, labelled</li>
            <li><span class="swatch moment"></span> Moment curve, labelled</li>
          </ol>
          <p class="assumption">The drawing is a physical system. The equation is the mathematical model. The readouts are the numerical result. They use the same closed form. Span 8 m. E = 210 GPa. I = 0.0002 m<sup>4</sup>. Depth 0.3 m. Uniform load. Self-weight is omitted. Displacement is positive downward and the sagging moment is positive. The shape is exaggerated so the movement can be seen. This is the Course 14 teaching beam. It is not a finite-element model, not Course 05, and not a measured structure. This is a teaching figure. It is not a result from a project. Changing the load uses the same functions as <a href="courses/14-research-software-reproducibility/index.html">Course 14</a>. Without JavaScript the figure stays at 12000 N/m.</p>
        </div>
      </div>
    </section>`;
}

function teaser() {
  const available = PATHWAYS.filter((path) => path.publication === "available").map((path) => path.id);
  const partial = PATHWAYS.filter((path) => path.publication === "partial").map((path) => path.id);
  const planned = PATHWAYS.filter((path) => path.publication === "planned").map((path) => path.id);
  const plannedSentence = planned.length ? `Pathways ${planned.join(", ")} are planned.` : "No path is planned.";
  return `<section class="band" id="paths" aria-labelledby="pathways">
      <div class="sheet">
        <p class="kicker">Learning paths</p>
        <h2 id="pathways">From a first force to a specialisation</h2>
        <p class="measure">Pathways ${available.join(" and ")} are available to begin. Pathways ${partial[0]} to ${partial[partial.length - 1]} are partly open. ${plannedSentence} The courses and the status of each path are on the pathway page, taken from the registry.</p>
        <p class="status" data-state="partial">Partly open</p>
        <p class="actions"><a class="go" href="pathways.html">Open the learning paths</a></p>
      </div>
    </section>`;
}

function shortLearning() {
  return `<section class="band" id="your-learning" aria-labelledby="your-learning-heading">
      <div class="sheet">
        <p class="kicker">In this browser</p>
        <h2 id="your-learning-heading">Your learning</h2>
        <p class="measure">Progress is stored in this browser only. It is not sent to an account. It is not a grade, not a certificate, and not a qualification. A visit is not a completed lesson. Clearing site data removes the record.</p>
        <p class="actions"><a class="go" href="learning.html">Open your learning</a></p>
      </div>
    </section>`;
}

function selectedCourses() {
  const picks = ["01", "05", "07", "14"];
  const items = picks.map((id) => {
    const course = courseById(id);
    return `<li><a href="${courseHref(course)}"><strong>${course.short}. ${course.title}</strong><span>${course.lead}</span></a></li>`;
  }).join("");
  return `<ol class="selected-courses">${items}</ol>`;
}

function pathwayPage() {
  const items = PATHWAYS.map((path) => {
    const state = publicationState(path.publication);
    const label = publicationLabel(path.publication);
    const links = path.publication === "planned"
      ? ""
      : `<p class="path-courses">${path.courses.map((id) => {
          const course = courseById(id);
          return `<a href="${courseHref(course)}">${course.short}</a>`;
        }).join(" ")}</p>`;
    const action = path.publication === "planned" || !path.href
      ? ""
      : `<p class="path-action"><a href="${path.href}">Open the course</a></p>`;
    return `<li data-pathway="${path.id}">
            <span class="idx">${path.id}</span>
            <h3>${path.title}</h3>
            <p class="status" data-state="${state}">${label}</p>
            <p class="purpose">${path.purpose}</p>
            ${links}
            ${action}
          </li>`;
  }).join("\n");
  const main = `<main id="main">
    ${crumbs("Learning paths")}
    <section class="hero">
      <div class="sheet">
        <p class="kicker">Learning paths</p>
        <h1 class="atlas-display">A map, not a locked corridor.</h1>
        <p class="lead">If you are new, begin with <a href="courses/01-engineering-foundations/index.html">Course 01</a>. An experienced learner can open any published course. Prerequisites are named on the course. A later path does not have to wait for every earlier course.</p>
        <p class="measure">The map runs from a first force to a research specialisation. An open course is a published module. Available now means a learner can begin that path today. Pathways 01 and 02 are available to begin. Partly open means a published course is on the path and the path is not finished. Pathways 03 to 12 are partly open. In development would mean a lesson exists and is not yet open. No pathway is in development. Planned means the path is named and no module is open. No path is planned. A research dossier is a named study, not a course.</p>
      </div>
    </section>
    <section class="band" aria-labelledby="pathway-list-heading">
      <div class="sheet">
        <h2 id="pathway-list-heading">Twelve paths</h2>
        <ol class="pathways" id="pathway-list">
          ${items}
        </ol>
      </div>
    </section>
  </main>`;
  return page({
    title: "Learning paths. Computational Engineering Academy",
    description: "Twelve learning paths from the course registry. Pathways 01 and 02 can be begun. Pathways 03 to 12 are partly open.",
    current: "paths",
    main,
  });
}

function writeCourses() {
  const coursePath = new URL("../courses.html", import.meta.url);
  let html = readFileSync(coursePath, "utf8");
  if (!html.includes("atlas.css")) {
    html = html.replace('class="home catalogue"', 'class="home catalogue atlas"');
    html = html.replace(
      '  <link rel="stylesheet" href="src/learn/learn.css">\n',
      '  <link rel="stylesheet" href="src/learn/learn.css">\n  <link rel="stylesheet" href="src/atlas/tokens.css">\n  <link rel="stylesheet" href="src/atlas/atlas.css">\n',
    );
  }
  html = html.replace(/<header>[\s\S]*?<\/header>/, header("courses"));
  if (!html.includes('id="subject-filter"')) {
    html = html.replace(
      '<button type="button" id="catalogue-reset">Reset</button>',
      `${filterSelect("subject-filter", "Subject", "All subjects", subjects())}
          ${filterSelect("level-filter", "Learning level", "All levels", [["opening", "Opening course"], ["continues", "Continues from earlier courses"]])}
          ${filterSelect("prereq-filter", "Prerequisite status", "Any prerequisite status", [["none", "No named prerequisite"], ["named", "Prerequisites named"]])}
          ${filterSelect("status-filter", "Published status", "Any published status", [["available", "Available now"], ["partial", "Partly open"], ["planned", "Planned"]])}
          ${filterSelect("tool-filter", "Tools or methods", "All tools", tools().map((tool) => [tool, tool]))}
          <button type="button" id="catalogue-reset">Reset</button>`,
    );
    html = html.replace(
      '<p id="catalogue-count" aria-live="polite">16 courses</p>',
      '<p id="catalogue-count" aria-live="polite">16 courses</p>\n          <p id="catalogue-active">No filters.</p>',
    );
  }
  if (!html.includes('class="course-map"')) {
    html = html.replace(
      '<div class="sheet catalogue-sheet" id="catalogue">',
      `${courseMap()}\n    <div class="sheet catalogue-sheet" id="catalogue">`,
    );
  }
  html = html.replace(/<li data-course="(\d+)" data-pathway="(\d+)">/g, (match, id, pathway) => {
    const meta = COURSE_META[id];
    const course = courseById(id);
    const prereq = course.recommends.length ? "named" : "none";
    return `<li data-course="${id}" data-pathway="${pathway}" data-subject="${meta.subject}" data-level="${meta.level}" data-prereq="${prereq}" data-publication="${course.publication}" data-tools="${meta.tools.join(" ")}">${courseGlyph(id)}`;
  });
  html = html.replace(/<li data-course="(\d+)"[\s\S]*?<\/li>/g, (block, id) => {
    if (block.includes("Prerequisites:")) return block;
    const meta = COURSE_META[id];
    const course = courseById(id);
    const names = course.recommends.length
      ? course.recommends.map((item) => `Course ${item}`).join(", ")
      : "none named";
    const extra = `<span>Subject: ${meta.subject}</span><span>Level: ${levelLabel(meta.level)}</span><span>Prerequisites: ${names}</span><span>Tools: ${meta.tools.join(", ")}</span>`;
    return block.replace('<p class="path-action">', `${extra}<p class="path-action">`);
  });
  writeFileSync(coursePath, html);
  void lessonCountLabel;
  void labCountLabel;
  void labCount;
}

function filterSelect(id, label, all, options) {
  const opts = options.map(([value, text]) => `<option value="${value}">${text}</option>`).join("");
  return `<div class="finder-field"><label for="${id}">${label}</label><select id="${id}" name="${id}">${`<option value="">${all}</option>`}${opts}</select></div>`;
}

function subjects() {
  return [...new Set(Object.values(COURSE_META).map((meta) => meta.subject))].map((subject) => [subject, subject]);
}

function tools() {
  return [...new Set(Object.values(COURSE_META).flatMap((meta) => meta.tools))].sort();
}

function courseMap() {
  const items = PATHWAYS.map((path) => {
    const links = path.courses.map((id) => {
      const course = COURSES.find((item) => item.id === id);
      return `<a href="${courseHref(course)}">${course.id}</a>`;
    }).join(" ");
    return `<li><span class="idx">${path.id}</span><a href="#pathway-group-${path.id}">${path.title}</a><span class="status" data-state="${publicationState(path.publication)}">${publicationLabel(path.publication)}</span><span class="map-courses">${links}</span></li>`;
  }).join("");
  return `<div class="sheet"><h2>Course map</h2><p class="measure">Each number opens the course. The list below is the same registry, with search.</p><ol class="course-map">${items}</ol></div>`;
}
