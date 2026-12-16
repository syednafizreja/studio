/* Shared academy header for pages that do not already carry it.
   The homepage (body.calm) and the catalogue pages (body.home) keep their own header markup. */

const LINKS = [
  ["index.html", "Home", "home"],
  ["courses.html", "Courses", "courses"],
  ["pathways.html", "Learning paths", "paths"],
  ["studio.html", "Laboratories", "labs"],
  ["learning.html", "Your learning", "learning"],
  ["studio.html#/push", "Studio", "studio"],
  ["research.html", "Research", "research"],
  ["index.html#about", "About", "about"],
];

function rootPrefix(pathname) {
  const path = String(pathname || "").replace(/\\/g, "/");
  if (path.includes("/lessons/") || path.includes("/labs/")) return "../../../";
  if (path.includes("/courses/") || path.includes("/research/")) return "../../";
  return "";
}

function currentKey(pathname) {
  const path = String(pathname || "").replace(/\\/g, "/");
  if (path.endsWith("/studio.html")) return "studio";
  if (path.includes("/courses/") || path.endsWith("/courses.html")) return "courses";
  if (path.endsWith("/pathways.html")) return "paths";
  if (path.endsWith("/learning.html")) return "learning";
  if (path.includes("/research")) return "research";
  return "";
}

function footerPair(doc, root) {
  const note = doc.createElement("span");
  note.textContent = "Free pages for learning computational engineering. Not a degree and not a certificate.";
  const links = doc.createElement("span");
  const github = doc.createElement("a");
  github.href = "https://github.com/syednafizreja/studio";
  github.textContent = "syednafizreja/studio";
  const mit = doc.createElement("a");
  mit.href = `${root}LICENSE`;
  mit.textContent = "MIT";
  const cc = doc.createElement("a");
  cc.href = "https://creativecommons.org/licenses/by/4.0/";
  cc.textContent = "CC BY 4.0";
  links.append(github, doc.createTextNode(" · "), mit, doc.createTextNode(" · "), cc);
  return [note, links];
}

function ensureFooter(doc, root) {
  let footer = doc.querySelector("footer");
  if (!footer) {
    footer = doc.createElement("footer");
    doc.body.append(footer);
  }
  footer.classList.add("site-footer");
  const sentence = "Free pages for learning computational engineering. Not a degree and not a certificate.";
  if ([...footer.querySelectorAll("span")].some((node) => node.textContent === sentence)) return footer;
  const courses = footer.querySelector("#footer-courses");
  footer.replaceChildren(...footerPair(doc, root));
  if (courses) footer.append(courses);
  return footer;
}

function parkTools(doc) {
  const tools = doc.getElementById("chrome-tools");
  const footer = doc.querySelector("footer");
  if (!tools || !footer || tools.closest("footer")) return;
  tools.classList.add("footer-tools");
  footer.append(tools);
}

function wireMenu(doc, header) {
  const menu = header.querySelector(".menu");
  const nav = header.querySelector("nav");
  if (!menu || !nav || menu.dataset.bound === "1") return;
  menu.dataset.bound = "1";
  const close = () => {
    nav.classList.remove("is-open");
    menu.setAttribute("aria-expanded", "false");
    menu.textContent = "Menu";
  };
  menu.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    menu.setAttribute("aria-expanded", open ? "true" : "false");
    menu.textContent = open ? "Close" : "Menu";
  });
  nav.addEventListener("click", (event) => {
    if (event.target.closest("a")) close();
  });
  doc.addEventListener("keydown", (event) => {
    if (event.key === "Escape") close();
  });
}

function insertHeader(doc) {
  if (doc.querySelector("header.site-head")) return;
  const root = rootPrefix(doc.location?.pathname || "");
  const current = currentKey(doc.location?.pathname || "");
  const header = doc.createElement("header");
  header.className = "site-head";
  const mark = doc.createElement("a");
  mark.className = "mark";
  mark.href = `${root}index.html`;
  mark.textContent = "Computational Engineering Academy";
  const menu = doc.createElement("button");
  menu.type = "button";
  menu.className = "menu";
  menu.id = "academy-menu";
  menu.setAttribute("aria-expanded", "false");
  menu.setAttribute("aria-controls", "academy-nav");
  menu.textContent = "Menu";
  const nav = doc.createElement("nav");
  nav.id = "academy-nav";
  nav.setAttribute("aria-label", "Academy");
  for (const [href, label, key] of LINKS) {
    const link = doc.createElement("a");
    link.className = "nav-link";
    link.href = `${root}${href}`;
    link.textContent = label;
    if (key === current) link.setAttribute("aria-current", "page");
    nav.append(link);
  }
  header.append(mark, menu, nav);
  const skip = doc.querySelector("a.skip");
  if (skip) skip.insertAdjacentElement("afterend", header);
  else doc.body.prepend(header);
  const existing = doc.querySelector("header.course-head, header:not(.site-head)");
  if (existing && existing.classList.contains("course-head")) {
    existing.classList.add("tool-bar");
  }
  parkStudioWork(doc, existing);
  wireMenu(doc, header);
}

function parkStudioWork(doc, oldHeader) {
  const chapters = doc.getElementById("chapters");
  const path = doc.getElementById("path");
  const work = doc.querySelector(".workbench");
  if (!chapters && !path) return;
  const bar = doc.createElement("div");
  bar.className = "studio-nav";
  if (chapters) bar.append(chapters);
  if (path) bar.append(path);
  if (work) work.before(bar);
  const check = doc.getElementById("diagnostic");
  const bench = doc.querySelector(".bench-panel");
  if (check && bench) {
    check.classList.remove("overlay");
    check.hidden = false;
    bench.append(check);
  }
  const opener = doc.getElementById("diagnostic-open");
  if (opener) opener.remove();
  if (oldHeader && !oldHeader.classList.contains("course-head")) oldHeader.classList.add("is-retired");
}

export function mountSiteChrome(doc = document) {
  if (!doc.body || doc.body.classList.contains("calm")) return;
  const root = rootPrefix(doc.location?.pathname || "");
  if (!doc.body.classList.contains("home")) insertHeader(doc);
  ensureFooter(doc, root);
  parkTools(doc);
}
