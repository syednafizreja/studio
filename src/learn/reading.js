/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Reading chrome for course indexes, lessons, and supplementary pages.
   It does not write progress and it does not change lesson text. */

import { labCount, pathwayOf, publicationLabel } from "./front.js";
import { siteRootFromPath } from "./map.js";
import { progressSentence } from "./progress.js";

export { progressSentence };

const SECTION = {
  objectives: "objectives",
  worked: "worked",
  viva: "viva",
  mistakes: "limit",
  limitations: "limit",
  previous: "prior",
};

export function readingKind(pathname, lessonAttr, className = "") {
  const path = String(pathname || "").replace(/\\/g, "/");
  const classes = String(className || "");
  const lesson = String(lessonAttr || "");
  if (path.includes("/labs/") || classes.split(/\s+/).includes("lab") || lesson === "lab") return "laboratory";
  const indexFile = /\/index\.html$/.test(path) || /\/courses\/[^/]+\/?$/.test(path);
  if (indexFile && lesson === "index") return "index";
  if (path.includes("/lessons/")) return "lesson";
  return "page";
}

export function lessonNeighbours(course, lessonId) {
  const lessons = course?.lessons || [];
  const index = lessons.findIndex((item) => item.id === lessonId);
  if (index < 0) return { previous: null, next: null, index: -1 };
  return {
    previous: index > 0 ? lessons[index - 1] : null,
    next: index < lessons.length - 1 ? lessons[index + 1] : null,
    index,
  };
}

export function codeLanguage(source) {
  const sample = String(source || "").trim().slice(0, 280);
  if (/^(def |class |import |from |@pytest|matplotlib\.)/.test(sample)) return "Python";
  if (/^(const |let |function |import \{)/.test(sample)) return "JavaScript";
  if (/^(git |python |pip |npm )/.test(sample)) return "Shell";
  return "Code";
}

export function outlineEntries(headings) {
  return (headings || [])
    .filter((item) => item && item.id && String(item.text || "").trim())
    .map((item) => ({ id: item.id, text: String(item.text).trim().replace(/\s+/g, " ") }));
}

function el(doc, tag, attrs, children) {
  const node = doc.createElement(tag);
  for (const [key, value] of Object.entries(attrs || {})) {
    if (value != null) node.setAttribute(key, value);
  }
  for (const child of children || []) node.append(child);
  return node;
}

function text(doc, tag, value, attrs) {
  const node = el(doc, tag, attrs);
  node.textContent = value;
  return node;
}

async function copyText(doc, value) {
  const view = doc.defaultView;
  try {
    if (view?.navigator?.clipboard?.writeText) {
      await view.navigator.clipboard.writeText(value);
      return true;
    }
  } catch {
    /* The selection fallback below still copies the source. */
  }
  const area = doc.createElement("textarea");
  area.value = value;
  area.setAttribute("aria-hidden", "true");
  doc.body.append(area);
  area.select();
  let ok = false;
  try {
    ok = doc.execCommand("copy");
  } catch {
    ok = false;
  }
  area.remove();
  return ok;
}

function addBreadcrumb(doc, article, course, kind) {
  if (article.querySelector(".crumb") || doc.querySelector(".crumbs")) return;
  const header = doc.querySelector("header.course-head");
  const marks = [...(header?.querySelectorAll("a.mark") || [])];
  const academy = marks[0];
  const courseLink = marks[1];
  const root = siteRootFromPath(doc.location?.pathname || "");
  const items = [];
  items.push(el(doc, "li", {}, [
    el(doc, "a", { href: academy?.getAttribute("href") || `${root}index.html` }, [doc.createTextNode("Home")]),
  ]));
  const here = kind === "index"
    ? (course?.short || courseLink?.textContent?.trim() || "Course")
    : (article.querySelector("h1")?.textContent?.trim() || doc.title);
  if (kind === "index") {
    items.push(text(doc, "li", here, { "aria-current": "page" }));
  } else {
    items.push(el(doc, "li", {}, [
      el(doc, "a", { href: courseLink?.getAttribute("href") || "index.html" }, [doc.createTextNode(courseLink?.textContent?.trim() || course?.short || "Course")]),
    ]));
    items.push(text(doc, "li", here, { "aria-current": "page" }));
  }
  const nav = el(doc, "nav", { class: "crumb", "aria-label": "Breadcrumb" }, [el(doc, "ol", {}, items)]);
  const kicker = article.querySelector(".kicker");
  (kicker || article).before(nav);
}

export function courseFactRows(course) {
  return [
    ["Lessons", String(course.lessons.length)],
    ["Laboratories", String(labCount(course.id))],
  ];
}

function addFacts(doc, article, course, totals) {
  if (!course || article.querySelector(".course-facts")) return;
  const sentence = progressSentence(totals);
  const path = pathwayOf(course.id);
  const rows = courseFactRows(course);
  const dl = el(doc, "dl", {});
  for (const [name, value] of rows) {
    dl.append(el(doc, "div", {}, [text(doc, "dt", name), text(doc, "dd", value)]));
  }
  if (path) {
    const pathwayText = `${path.id}. ${path.title} (${publicationLabel(path.publication)})`;
    const dd = el(doc, "dd", {});
    if (path.href) {
      const root = siteRootFromPath(doc.location?.pathname || "");
      dd.append(el(doc, "a", { href: `${root}${path.href}` }, [doc.createTextNode(pathwayText)]));
    } else {
      dd.textContent = pathwayText;
    }
    dl.append(el(doc, "div", {}, [text(doc, "dt", "Pathway"), dd]));
  }
  dl.append(el(doc, "div", {}, [text(doc, "dt", "Progress"), text(doc, "dd", sentence.text, { class: "progress-text" })]));
  const fraction = sentence.total > 0 ? Math.round((sentence.done / sentence.total) * 1000) / 10 : 0;
  const meter = el(doc, "p", {
    class: "course-meter",
    role: "progressbar",
    "aria-valuemin": "0",
    "aria-valuemax": String(sentence.total),
    "aria-valuenow": String(sentence.done),
    "aria-valuetext": sentence.text,
  });
  const fill = el(doc, "span", { class: "course-meter-fill" });
  fill.style.width = `${fraction}%`;
  meter.append(fill);
  const note = text(doc, "p", "The bar counts lessons marked or mastered. A visit is not a mark.", { class: "course-facts-note" });
  const section = el(doc, "section", { class: "course-facts", "aria-label": "Course facts" }, [dl, meter, note]);
  const stand = article.querySelector(".stand") || article.querySelector("h1");
  (stand || article).after(section);
}

function tagSections(article) {
  for (const head of article.querySelectorAll("h2[id]")) {
    const kind = SECTION[head.id];
    if (!kind) continue;
    head.dataset.section = kind;
    let node = head.nextElementSibling;
    while (node && node.tagName !== "H2") {
      if (node.dataset) node.dataset.section = kind;
      node = node.nextElementSibling;
    }
  }
}

function addOutline(doc, article) {
  if (article.querySelector(".lesson-outline")) return;
  const headings = outlineEntries([...article.querySelectorAll("h2[id]")].map((head) => ({
    id: head.id,
    text: head.textContent,
  })));
  if (headings.length < 3 || headings.length > 16) return;
  const list = el(doc, "ol", { id: "lesson-outline-list" });
  for (const item of headings) {
    list.append(el(doc, "li", {}, [
      el(doc, "a", { href: `#${item.id}` }, [doc.createTextNode(item.text)]),
    ]));
  }
  const button = el(doc, "button", {
    type: "button",
    "aria-expanded": "false",
    "aria-controls": "lesson-outline-list",
  });
  button.textContent = "On this page";
  button.addEventListener("click", () => {
    const open = button.getAttribute("aria-expanded") !== "true";
    button.setAttribute("aria-expanded", open ? "true" : "false");
    nav.classList.toggle("is-open", open);
  });
  const nav = el(doc, "nav", { class: "lesson-outline", "aria-label": "On this page" }, [button, list]);
  const main = article.closest("main");
  if (main) main.append(nav);
  else article.after(nav);
  const links = [...list.querySelectorAll("a")];
  const heads = links.map((link) => doc.getElementById(link.getAttribute("href").slice(1))).filter(Boolean);
  if (!heads.length || !doc.defaultView) return;
  const mark = () => {
    const line = doc.defaultView.innerHeight * 0.28;
    let current = heads[0];
    for (const head of heads) {
      if (head.getBoundingClientRect().top <= line) current = head;
    }
    for (const link of links) {
      const on = link.getAttribute("href") === `#${current.id}`;
      if (on) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    }
  };
  doc.defaultView.addEventListener("scroll", mark, { passive: true });
  mark();
}

export function relocateCourseBar(doc) {
  const header = doc.querySelector("header.course-head");
  const main = doc.getElementById("main");
  if (!header || !main || header.dataset.moved === "1") return;
  const bar = el(doc, "div", { class: "lesson-bar" });
  const progress = header.querySelector("#progress");
  const path = header.querySelector("ol.path");
  if (progress) bar.append(progress);
  if (path) bar.append(path);
  if (!bar.childElementCount) return;
  const article = main.querySelector("article") || main;
  const lessonId = doc.body?.dataset?.lesson || "";
  const title = article.querySelector("h1");
  const onLesson = lessonId && lessonId !== "index" && lessonId !== "lab";
  const laboratory = doc.body.classList.contains("lab") || doc.body.dataset.lab || lessonId === "lab";
  if (onLesson && title) title.insertAdjacentElement("afterend", bar);
  else if (laboratory) article.before(bar);
  else article.prepend(bar);
  header.dataset.moved = "1";
  header.classList.add("is-retired");
}

function labelPager(doc, article, course, lessonId) {
  const neighbours = lessonNeighbours(course, lessonId);
  let pager = article.querySelector(".pager");
  if (!pager && neighbours.index >= 0) {
    pager = el(doc, "p", { class: "pager" });
    article.append(pager);
  }
  if (!pager || pager.dataset.bound === "1") return;
  pager.dataset.bound = "1";
  const indexHref = "../index.html";
  const wanted = [];
  if (neighbours.previous) wanted.push(["previous", neighbours.previous.file, `Previous lesson: ${neighbours.previous.title}`]);
  wanted.push(["index", indexHref, "Course index"]);
  if (neighbours.next) wanted.push(["next", neighbours.next.file, `Next lesson: ${neighbours.next.title}`]);
  const links = [...pager.querySelectorAll("a")];
  for (const link of links) {
    const href = link.getAttribute("href") || "";
    if (neighbours.previous && href.endsWith(neighbours.previous.file)) {
      link.dataset.dir = "previous";
      link.setAttribute("aria-label", `Previous lesson: ${neighbours.previous.title}`);
    } else if (neighbours.next && href.endsWith(neighbours.next.file)) {
      link.dataset.dir = "next";
      link.textContent = `Next: ${neighbours.next.title}`;
      link.setAttribute("aria-label", `Next lesson: ${neighbours.next.title}`);
    } else if (href.endsWith("index.html")) {
      link.dataset.dir = "index";
      link.setAttribute("aria-label", "Course index");
    }
  }
  for (const [dir, href, label] of wanted) {
    if ([...pager.querySelectorAll("a")].some((link) => (link.getAttribute("href") || "").endsWith(href.replace("../", "")))) continue;
    if (dir === "index" && [...pager.querySelectorAll("a")].some((link) => (link.getAttribute("href") || "").endsWith("index.html"))) continue;
    const link = el(doc, "a", { href, "data-dir": dir, "aria-label": label });
    link.textContent = dir === "previous" ? "Previous lesson" : dir === "next" ? `Next: ${neighbours.next.title}` : "Course index";
    if (dir === "previous") pager.prepend(link);
    else pager.append(link);
  }
}

function enhanceCode(doc, article) {
  for (const pre of [...article.querySelectorAll("pre")]) {
    if (pre.classList.contains("eq") || pre.closest(".code-block")) continue;
    const code = pre.querySelector("code");
    if (!code) continue;
    const block = el(doc, "div", { class: "code-block" });
    const status = el(doc, "span", { class: "copy-status", "aria-live": "polite" });
    const button = el(doc, "button", { type: "button", class: "copy-code" });
    button.textContent = "Copy";
    const bar = el(doc, "div", { class: "code-bar" }, [
      text(doc, "span", codeLanguage(code.textContent), { class: "code-lang" }),
      status,
      button,
    ]);
    button.addEventListener("click", async () => {
      const ok = await copyText(doc, code.textContent.replace(/\n$/, ""));
      button.textContent = ok ? "Copied" : "Copy failed";
      status.textContent = ok ? "Copied to the clipboard." : "The copy did not succeed.";
      doc.defaultView?.setTimeout(() => {
        button.textContent = "Copy";
        status.textContent = "";
      }, 2000);
    });
    pre.replaceWith(block);
    block.append(bar, pre);
  }
}

function enhanceTables(doc, article) {
  for (const table of [...article.querySelectorAll("table")]) {
    if (table.parentElement?.classList.contains("table-scroll")) continue;
    const caption = table.querySelector("caption")?.textContent?.trim();
    const wrap = el(doc, "div", {
      class: "table-scroll",
      tabindex: "0",
      role: "region",
      "aria-label": caption || "Table",
    });
    table.replaceWith(wrap);
    wrap.append(table);
  }
}

function enhanceFigures(article) {
  for (const figure of article.querySelectorAll("figure")) {
    const caption = figure.querySelector("figcaption")?.textContent?.trim();
    const image = figure.querySelector("img");
    if (image && caption && !image.hasAttribute("alt")) image.setAttribute("alt", caption);
  }
}

export function refreshProgress(doc, totals) {
  if (!doc) return;
  const sentence = progressSentence(totals);
  const line = doc.querySelector(".course-facts .progress-text");
  if (line) line.textContent = sentence.text;
  const meter = doc.querySelector(".course-facts .course-meter");
  if (meter) {
    const fraction = sentence.total > 0 ? Math.round((sentence.done / sentence.total) * 1000) / 10 : 0;
    meter.setAttribute("aria-valuemax", String(sentence.total));
    meter.setAttribute("aria-valuenow", String(sentence.done));
    meter.setAttribute("aria-valuetext", sentence.text);
    const fill = meter.querySelector(".course-meter-fill");
    if (fill) fill.style.width = `${fraction}%`;
  }
  const node = doc.querySelector("#progress");
  if (node) {
    const lessonId = doc.body?.dataset?.lesson || "";
    const onLesson = lessonId && lessonId !== "index" && lessonId !== "lab";
    if (onLesson && sentence.total) {
      const current = doc.querySelector(`ol.path a[data-id="${lessonId}"]`);
      const marked = current?.dataset?.state === "done" || current?.dataset?.state === "mastery";
      node.textContent = `Lesson ${lessonId} of ${sentence.total}. ${marked ? "Marked." : "Not marked."}`;
    } else node.textContent = "";
  }
}

export function applyReading(doc, options = {}) {
  if (!doc?.body) return;
  const course = options.course || null;
  const path = options.pathname || doc.location?.pathname || "";
  const kind = options.kind || readingKind(path, doc.body.dataset.lesson || "", doc.body.className);
  doc.body.dataset.reading = kind;
  if (kind === "laboratory") return;
  const meta = doc.querySelector('meta[name="color-scheme"]');
  if (meta) meta.setAttribute("content", "light");
  const article = doc.querySelector("main article") || doc.querySelector("main");
  if (!article) return;
  addBreadcrumb(doc, article, course, kind);
  tagSections(article);
  enhanceTables(doc, article);
  enhanceFigures(article);
  enhanceCode(doc, article);
  if (kind === "index") addFacts(doc, article, course, options.totals);
  if (kind === "lesson" || kind === "page") {
    addOutline(doc, article);
  }
  if (kind === "lesson" && course) labelPager(doc, article, course, doc.body.dataset.lesson || "");
}
