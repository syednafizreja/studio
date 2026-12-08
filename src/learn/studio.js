/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Read-only map. Room access stays in src/app.js. */

import { chapters, rooms } from "../rooms.js";
import { loadBundle, nextStudioRoom, studioFrontier, studioRoomOpen } from "./engine.js";
import { renderStudioMap } from "./view.js";

function browserStorage() {
  try {
    return window.localStorage;
  } catch {
    return {
      getItem() {
        throw new Error("unavailable");
      },
      setItem() {
        throw new Error("unavailable");
      },
    };
  }
}

function bootStudio() {
  document.body.dataset.surface = "laboratory";
  const section = document.getElementById("studio-map");
  if (!section) return;
  const ids = rooms.map((room) => room.id);
  const paint = () => {
    const bundle = loadBundle(browserStorage(), [], ids);
    const cleared = bundle.legacy.studio;
    let currentId = location.hash.replace(/^#\/?/, "");
    if (!studioRoomOpen(ids, cleared, currentId)) currentId = studioFrontier(ids, cleared) || ids[0];
    const current = rooms.find((room) => room.id === currentId) || rooms[0];
    const next = nextStudioRoom(ids, cleared, current.id);
    const nextRoom = next ? rooms.find((room) => room.id === next.id) : null;
    section.replaceChildren(renderStudioMap({
      cleared: cleared.length,
      total: ids.length,
      currentTitle: current.title,
      objective: current.learn,
      chapters: chapters.map((chapter) => {
        const group = rooms.filter((room) => room.chapter === chapter.id);
        return {
          title: chapter.title,
          place: chapter.place,
          cleared: group.filter((room) => cleared.includes(room.id)).length,
          total: group.length,
          rooms: group.map((room) => ({
            title: room.title,
            label: room.id,
            href: `#/${room.id}`,
            current: room.id === current.id,
            locked: !studioRoomOpen(ids, cleared, room.id),
          })),
        };
      }),
      next: nextRoom ? { title: nextRoom.title, href: `#/${nextRoom.id}`, open: next.open } : null,
    }));
  };
  paint();
  window.addEventListener("hashchange", paint);
  const path = document.getElementById("path");
  if (path) new MutationObserver(paint).observe(path, { subtree: true, attributes: true, childList: true });
}

if (typeof document !== "undefined") bootStudio();
