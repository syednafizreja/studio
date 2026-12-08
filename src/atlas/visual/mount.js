/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Adds the visual studio to a lesson without removing the lesson text. */

import { courseFromPath } from "../../learn/map.js";
import { visualPlan } from "./plan.js";
import { mountScene } from "./scenes.js";

function boot() {
  const lesson = document.body?.dataset?.lesson;
  if (!lesson || lesson === "index" || lesson === "lab") return;
  if (!location.pathname.replace(/\\/g, "/").includes("/lessons/")) return;
  const course = courseFromPath(location.pathname);
  if (!course) return;
  const article = document.querySelector("main article");
  if (!article || article.querySelector(".visual-studio")) return;
  const stand = article.querySelector(".stand");
  const host = document.createElement("section");
  host.className = "visual-studio";
  host.setAttribute("aria-label", "Visual model for this lesson");
  const plan = visualPlan(course.id, lesson);
  if (stand) stand.after(host);
  else article.prepend(host);
  mountScene(host, {
    plan,
    stand: stand ? stand.textContent.trim() : "",
    title: article.querySelector("h1")?.textContent?.trim() || "",
  });
}

if (typeof document !== "undefined") boot();
