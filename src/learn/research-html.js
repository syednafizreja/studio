/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Writes the public research pages from src/learn/research.js. */

import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import {
  METHODS,
  PROJECTS,
  RESEARCH_SCOPE,
  STANDARDS,
  THEMES,
  projectById,
} from "./research.js";

const root = join(dirname(fileURLToPath(import.meta.url)), "../..");

function esc(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function hrefFor(href, depth) {
  if (/^https?:/.test(href)) return href;
  if (depth === 2 && href.startsWith("research/")) return `../${href.slice("research/".length)}`;
  return `${"../".repeat(depth)}${href}`;
}

function asset(path, depth) {
  return `${"../".repeat(depth)}${path}`;
}

function chrome(depth, current) {
  const home = hrefFor("index.html", depth);
  const courses = hrefFor("courses.html", depth);
  const research = hrefFor("research.html", depth);
  const studio = hrefFor("studio.html#/push", depth);
  const here = (id) => (current === id ? ' aria-current="page"' : "");
  return { home, courses, research, studio, here };
}

function header(depth, current) {
  const { home, courses, research, studio, here } = chrome(depth, current);
  const pathways = hrefFor("pathways.html", depth);
  const learning = hrefFor("learning.html", depth);
  const labs = hrefFor("studio.html", depth);
  const about = `${home}#about`;
  return `<a class="skip" href="#main">Skip to content</a>
  <header>
    <a class="mark" href="${home}">
      <span class="mark-full">Computational Engineering Academy</span>
      <span class="mark-short">Academy</span>
    </a>
    <button type="button" class="menu" id="menu" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <a class="go header-start" data-continue="primary" href="${courses}">Continue</a>
    <nav id="site-nav" aria-label="Academy">
      <a class="nav-link" href="${home}">Home</a>
      <a class="nav-link" href="${courses}">Courses</a>
      <a class="nav-link" href="${pathways}">Learning paths</a>
      <a class="nav-link" href="${labs}">Laboratories</a>
      <a class="nav-link" href="${learning}">Your learning</a>
      <a class="nav-link" href="${studio}">Studio</a>
      <a class="nav-link" href="${research}"${here("research")}>Research</a>
      <a class="nav-link" href="${about}">About</a>
    </nav>
  </header>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="${home}">Home</a> / <a href="${research}">Research</a></nav>`;
}

function footer(depth) {
  const { home, courses, research, studio } = chrome(depth, "");
  return `<footer class="site-footer">
    <div class="sheet footer-grid">
      <div>
        <p class="footer-name">Computational Engineering Academy</p>
        <p>Syed Nafiz Reja Hasib. Research summaries on this site are readings of public repositories. They are not a degree and not a certificate.</p>
      </div>
      <nav aria-label="Footer">
        <a href="${home}">Home</a>
        <a href="${home}#projects">Projects</a>
        <a href="${home}#research">Research sequence</a>
        <a href="${research}">Research hub</a>
        <a href="${courses}">Courses</a>
        <a href="${studio}">Studio</a>
      </nav>
      <div class="footer-links">
        <a href="https://github.com/syednafizreja/studio">GitHub</a>
        <a href="${hrefFor("LICENSE", depth)}">MIT</a>
        <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>
        <a href="https://orcid.org/0009-0002-7162-7890">ORCID</a>
      </div>
    </div>
  </footer>
  <script>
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

function documentPage({ depth, title, description, url, main }) {
  const css = asset("src/style.css", depth);
  const homeCss = asset("src/home.css", depth);
  const researchCss = asset("src/research.css", depth);
  const tokens = asset("src/atlas/tokens.css", depth);
  const atlas = asset("src/atlas/atlas.css", depth);
  const font = asset("vendor/fonts/geist.woff2", depth);
  const image = "https://syednafizreja.github.io/studio/assets/og.png";
  return `<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<!-- Generated from src/learn/research.js by src/learn/research-html.js. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(title)}</title>
  <meta name="description" content="${esc(description)}">
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="canonical" href="${esc(url)}">
  <meta name="theme-color" content="#F6F1E7">
  <meta property="og:title" content="${esc(title)}">
  <meta property="og:description" content="${esc(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="${esc(url)}">
  <meta property="og:image" content="${image}">
  <meta property="og:image:alt" content="${esc(title)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="${esc(title)}">
  <meta name="twitter:description" content="${esc(description)}">
  <meta name="twitter:image" content="${image}">
  <link rel="preload" href="${font}" as="font" type="font/woff2" crossorigin>
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%230056D2' stroke-width='2'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="${css}">
  <link rel="stylesheet" href="${homeCss}">
  <link rel="stylesheet" href="${researchCss}">
  <link rel="stylesheet" href="${tokens}">
  <link rel="stylesheet" href="${atlas}">
</head>
<body class="home research atlas" id="top" data-surface="editorial">
  ${header(depth, "research")}
  <main id="main" tabindex="-1">
${main}
  </main>
  ${footer(depth)}
</body>
</html>
`;
}

function repoLinks(project, depth) {
  const repos = [project.repo, ...(project.extraRepos || [])];
  return repos.map((repo) => `<a href="${esc(repo.url)}">${esc(repo.name)}</a>`).join(" ");
}

function hubMain() {
  const themes = THEMES.map((theme) => {
    const names = theme.projectIds.map((id) => projectById(id).title).join(". ");
    return `<li>
            <h3>${esc(theme.title)}</h3>
            <p>${esc(theme.text)}</p>
            <p class="meta">${esc(names)}</p>
          </li>`;
  }).join("\n");

  const index = PROJECTS.map((project) => {
    const theme = THEMES.find((item) => item.id === project.themeId);
    return `<li id="${esc(project.id)}">
            <p class="kicker">${esc(project.number)}. ${esc(theme.title)}</p>
            <h3><a href="research/${esc(project.slug)}/index.html">${esc(project.title)}</a></h3>
            <p>${esc(project.question)}</p>
            <p class="meta">${esc(project.domain)}. ${esc(project.classification)}.</p>
            <div class="actions-row">
              ${repoLinks(project, 0)}
              <a href="research/${esc(project.slug)}/index.html">Inspect the project</a>
            </div>
          </li>`;
  }).join("\n");

  const methods = METHODS.map((method) => `<tr>
              <th scope="row">${esc(method.name)}</th>
              <td>${esc(method.applied)}</td>
              <td>${esc(method.taught)}</td>
            </tr>`).join("\n");

  const standards = STANDARDS.map((item) => `<li>
            <h3>${esc(item.term)}</h3>
            <p>${esc(item.text)}</p>
          </li>`).join("\n");

  return `    <section class="hero">
      <div class="sheet">
        <p class="kicker">Computational Engineering Research</p>
        <h1>Evidence, method, and limit.</h1>
        <p class="lead research-lead">Seven public computational studies, each tied to a source repository and an audited revision. A stored number is not a laboratory measurement. A repository is not a journal paper. This Academy is not a university and not a degree.</p>
        <div class="actions">
          <a class="go" href="#index">Project index</a>
          <a class="go quiet" href="index.html#projects">Homepage studies</a>
        </div>
      </div>
    </section>
    <section class="band">
      <div class="sheet">
        <h2>Research introduction</h2>
        <p class="prose">The studies cover shell floors and form-finding, structural stability, seismic structural models, a shape-memory alloy return map, surrogate-assisted search, uncertainty checks on stored samples, and material carbon. Listing a domain means at least one of these records uses it. It does not mean a finished research programme.</p>
        <p class="prose">${esc(RESEARCH_SCOPE)}</p>
        <p class="prose limit-note">Teaching laboratories illustrate a method a learner can run in the browser or in a short script. They are not the research implementations, and they do not update the stored results.</p>
      </div>
    </section>
    <section class="band" aria-labelledby="themes">
      <div class="sheet">
        <h2 id="themes">Research themes</h2>
        <ol class="theme-list">
          ${themes}
        </ol>
      </div>
    </section>
    <section class="band" aria-labelledby="index">
      <div class="sheet">
        <h2 id="index">Project index</h2>
        <p class="prose">The question under each title is the question the study records. The classification is the strongest label the opened evidence supports.</p>
        <ol class="research-index">
          ${index}
        </ol>
      </div>
    </section>
    <section class="band" aria-labelledby="methods">
      <div class="sheet">
        <h2 id="methods">Research methods</h2>
        <p class="prose">The left column is what these repositories actually contain. The right column is the classroom work that teaches the same word. The two are not the same calculation.</p>
        <div class="table-scroll method-wrap">
          <table class="method-table">
            <caption>Methods in the seven studies, kept apart from the courses that teach the words.</caption>
            <thead>
              <tr>
                <th scope="col">Method</th>
                <th scope="col">What the studies apply</th>
                <th scope="col">What a course teaches instead</th>
              </tr>
            </thead>
            <tbody>
            ${methods}
            </tbody>
          </table>
        </div>
      </div>
    </section>
    <section class="band" aria-labelledby="standards">
      <div class="sheet">
        <h2 id="standards">Research standards and limitations</h2>
        <p class="prose">These words are not interchangeable. A page that uses one of them means only the sentence beside it.</p>
        <ol class="standard-list">
          ${standards}
        </ol>
        <p class="prose">No peer-review decision, funder, or institutional partnership is recorded on this hub. A manuscript status is quoted only when a repository says it, and only as that repository's statement.</p>
      </div>
    </section>`;
}

function detailMain(project) {
  const theme = THEMES.find((item) => item.id === project.themeId);
  const depth = 2;
  const model = project.model.map((item) => `<li>${esc(item)}</li>`).join("\n");
  const method = project.method.map((item) => `<li>${esc(item)}</li>`).join("\n");
  const limits = project.limitations.map((item) => `<li>${esc(item)}</li>`).join("\n");
  const repro = project.reproducibility.map((item) => `<li>${esc(item)}</li>`).join("\n");
  const rows = project.results.map((result) => `<tr>
              <th scope="row">${esc(result.label)}</th>
              <td>${esc(result.value)}</td>
              <td>${esc(result.context)}</td>
              <td>${esc(result.source)}</td>
              <td>${esc(result.kind)}</td>
            </tr>`).join("\n");
  const courses = project.courses.map((course) => {
    const href = hrefFor(course.href, depth);
    return `<li><a href="${esc(href)}">${esc(course.label)}</a></li>`;
  }).join("\n");
  const repos = repoLinks(project, depth);
  return `    <article class="sheet">
      <p class="kicker">Research project ${esc(project.number)}. ${esc(theme.title)}</p>
      <h1>${esc(project.title)}</h1>
      <p class="lead research-lead">${esc(project.question)}</p>
      <p class="meta">${esc(project.domain)}. ${esc(project.classification)}.</p>
      <p class="revision">${esc(project.revisionNote)}</p>
      <p class="revision">Audited revision <code>${esc(project.revision)}</code>${project.extraRevision ? `. ShellLab <code>${esc(project.extraRevision)}</code>` : ""}.</p>
      <div class="actions-row">
        ${repos}
        <a href="${hrefFor("research.html", depth)}#${esc(project.id)}">Back to the index</a>
      </div>

      <h2>Research question</h2>
      <p class="prose">${esc(project.question)}</p>

      <h2>Engineering motivation</h2>
      <p class="prose">${esc(project.motivation)}</p>

      <h2>Model and assumptions</h2>
      <ul class="prose">
        ${model}
      </ul>

      <h2>Methodology</h2>
      <ul class="prose">
        ${method}
      </ul>
      <p class="prose">A step that was only planned is not a result. This page reports steps that were executed and files that were read.</p>

      <h2>Evidence and results</h2>
      <div class="tech">
        <div class="table-scroll">
          <table>
            <caption>Stored results for ${esc(project.title)}. Each value keeps its sample and its source. None of these values was recomputed for this page.</caption>
            <thead>
              <tr>
                <th scope="col">Quantity</th>
                <th scope="col">Value</th>
                <th scope="col">Context</th>
                <th scope="col">Source</th>
                <th scope="col">Kind</th>
              </tr>
            </thead>
            <tbody>
            ${rows}
            </tbody>
          </table>
        </div>
      </div>

      <h2>Verification and limitations</h2>
      <ul class="limits">
        ${limits}
      </ul>

      <h2>Reproducibility</h2>
      <ul class="prose">
        ${repro}
      </ul>

      <h2>Research status</h2>
      <p class="prose">${esc(project.status)}</p>
      <p class="prose">Related courses are classroom work. They are not this study.</p>
      <ul class="related">
        ${courses}
      </ul>
    </article>`;
}

export function documents() {
  const pages = {
    "research.html": documentPage({
      depth: 0,
      title: "Research. Computational Engineering Academy",
      description: "Seven computational engineering studies, with the audited revision, the stored results, and the limits of each record.",
      url: "https://syednafizreja.github.io/studio/research.html",
      main: hubMain(),
    }),
  };
  for (const project of PROJECTS) {
    pages[`research/${project.slug}/index.html`] = documentPage({
      depth: 2,
      title: `${project.title}. Research`,
      description: project.question,
      url: `https://syednafizreja.github.io/studio/research/${project.slug}/`,
      main: detailMain(project),
    });
  }
  return pages;
}

export function writeResearchPages() {
  const pages = documents();
  for (const [relative, html] of Object.entries(pages)) {
    const target = join(root, relative);
    mkdirSync(dirname(target), { recursive: true });
    writeFileSync(target, html);
  }
  return Object.keys(pages);
}

const calledDirectly = process.argv[1] && fileURLToPath(import.meta.url) === resolve(process.argv[1]);
if (calledDirectly) {
  const written = writeResearchPages();
  process.stdout.write(`${written.length} research pages\n`);
}
