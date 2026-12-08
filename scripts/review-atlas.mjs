import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join, normalize } from "node:path";
import { mkdirSync } from "node:fs";
import playwright from "file:///C:/Users/ASUS/syednafizreja.github.io/node_modules/playwright/index.js";

const { chromium } = playwright;

const root = new URL("..", import.meta.url);
const rootPath = filePath(root);
const out = join(rootPath, "docs", "design", "review");
mkdirSync(out, { recursive: true });

const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".png": "image/png", ".json": "application/json" };

function filePath(url) {
  return decodeURIComponent(url.pathname.replace(/^\//, "")).replace(/\//g, "\\");
}

const server = createServer(async (req, res) => {
  const url = new URL(req.url, "http://127.0.0.1");
  let rel = decodeURIComponent(url.pathname).replace(/^\/+/, "");
  if (rel.endsWith("/") || rel === "") rel += "index.html";
  const target = normalize(join(rootPath, rel));
  if (!target.startsWith(rootPath)) {
    res.writeHead(403);
    res.end();
    return;
  }
  try {
    const body = await readFile(target);
    res.writeHead(200, { "content-type": types[extname(target)] || "application/octet-stream" });
    res.end(body);
  } catch {
    res.writeHead(404);
    res.end("missing");
  }
});

await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
const port = server.address().port;
const base = `http://127.0.0.1:${port}`;
const browser = await chromium.launch({
  executablePath: "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  headless: true,
});
const pages = [
  ["home", "/"],
  ["courses", "/courses.html"],
  ["pathways", "/pathways.html"],
  ["learning", "/learning.html"],
  ["research", "/research.html"],
  ["course-01", "/courses/01-engineering-foundations/index.html"],
  ["course-05", "/courses/05-statics-structural-mechanics/index.html"],
];
const widths = [390, 768, 1024, 1280, 1440];
const problems = [];

for (const width of widths) {
  const page = await browser.newPage({ viewport: { width, height: width < 800 ? 844 : 900 } });
  const errors = [];
  page.on("pageerror", (error) => errors.push(error.message));
  for (const [name, href] of pages) {
    await page.goto(base + href, { waitUntil: "networkidle" });
    const box = await page.evaluate(() => ({
      scroll: document.documentElement.scrollWidth,
      client: document.documentElement.clientWidth,
    }));
    if (box.scroll > box.client + 1) problems.push(`${name} ${width} overflow ${box.scroll}>${box.client}`);
    await page.screenshot({ path: join(out, `${name}-${width}.png`) });
  }
  if (errors.length) problems.push(`${width} errors ${errors.join(" | ")}`);
  await page.close();
}

const beam = await browser.newPage({ viewport: { width: 1280, height: 900 } });
await beam.goto(base + "/", { waitUntil: "networkidle" });
const before = await beam.locator("#beam-readout").innerText();
await beam.locator("#beam-load").evaluate((input) => {
  input.value = "18000";
  input.dispatchEvent(new Event("input", { bubbles: true }));
});
const after = await beam.locator("#beam-readout").innerText();
await beam.screenshot({ path: join(out, "home-beam-18000.png") });
await beam.setViewportSize({ width: 390, height: 844 });
await beam.locator("#menu").click();
await beam.screenshot({ path: join(out, "home-menu-390.png") });
await beam.close();
await browser.close();
server.close();
console.log(JSON.stringify({ port, before, after, problems }, null, 2));
