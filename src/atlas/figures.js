/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Small course marks. They identify a subject. They are not results. */

const ink = "#12202b";
const indigo = "#1e3a8a";
const coral = "#9a3412";
const teal = "#0f5f56";
const cyan = "#0f5f78";

function frame(body) {
  return `<svg class="course-glyph" viewBox="0 0 88 56" aria-hidden="true" focusable="false">${body}</svg>`;
}

const marks = {
  "01": frame(`<line x1="14" y1="28" x2="40" y2="28" stroke="${coral}" stroke-width="1.6"/><path d="M34 24 l8 4-8 4" fill="none" stroke="${coral}" stroke-width="1.6"/><line x1="74" y1="28" x2="48" y2="28" stroke="${cyan}" stroke-width="1.6"/><path d="M54 24 l-8 4 8 4" fill="none" stroke="${cyan}" stroke-width="1.6"/><circle cx="44" cy="28" r="2.4" fill="${ink}"/>`),
  "02": frame(`<path d="M18 16 h36 M18 28 h28 M18 40 h40" fill="none" stroke="${indigo}" stroke-width="1.6"/>`),
  "03": frame(`<path d="M14 40 C28 40 32 14 74 16" fill="none" stroke="${indigo}" stroke-width="1.6"/><line x1="30" y1="36" x2="58" y2="18" stroke="${coral}" stroke-width="1.4"/>`),
  "04": frame(`<path d="M22 14 h18 v18 h-18 z M48 14 h18 v18 h-18 z M22 32 h18 v12 M48 32 h18" fill="none" stroke="${indigo}" stroke-width="1.4"/>`),
  "05": frame(`<line x1="16" y1="24" x2="72" y2="24" stroke="${ink}" stroke-width="2"/><path d="M16 28 l-6 10 h12 z M72 28 l-6 10 h12 z" fill="none" stroke="${ink}" stroke-width="1.3"/><path d="M28 8 v12 M44 8 v12 M60 8 v12" fill="none" stroke="${coral}" stroke-width="1.3"/>`),
  "06": frame(`<path d="M12 40 Q44 8 76 40" fill="none" stroke="${teal}" stroke-width="1.6"/><path d="M20 40 l8-6 8 6 8-6 8 6 8-6" fill="none" stroke="${indigo}" stroke-width="1.2"/>`),
  "07": frame(`<path d="M16 40 l20-26 20 26 z M36 14 l20 26 M56 40 l-20-10" fill="none" stroke="${indigo}" stroke-width="1.3"/>`),
  "08": frame(`<path d="M18 40 V16 h28 l10 8 v16 z" fill="none" stroke="${ink}" stroke-width="1.4"/><path d="M46 16 v8 h10" fill="none" stroke="${ink}" stroke-width="1.4"/>`),
  "09": frame(`<path d="M12 28 C22 8 30 8 40 28 S58 48 68 28 78 12 80 20" fill="none" stroke="${cyan}" stroke-width="1.6"/>`),
  "10": frame(`<path d="M14 36 Q44 10 74 36" fill="none" stroke="${teal}" stroke-width="1.8"/><line x1="14" y1="42" x2="74" y2="42" stroke="${ink}" stroke-width="1"/>`),
  "11": frame(`<path d="M22 40 C22 18 66 18 66 30 C66 44 22 44 22 24" fill="none" stroke="${coral}" stroke-width="1.5"/>`),
  "12": frame(`<line x1="18" y1="44" x2="18" y2="12" stroke="${ink}" stroke-width="1.2"/><line x1="18" y1="44" x2="74" y2="44" stroke="${ink}" stroke-width="1.2"/><circle cx="32" cy="34" r="2" fill="${indigo}"/><circle cx="46" cy="26" r="2" fill="${teal}"/><circle cx="60" cy="22" r="2" fill="${coral}"/>`),
  "13": frame(`<rect x="20" y="14" width="48" height="30" fill="none" stroke="${teal}" stroke-width="1.4"/><path d="M20 24 h48 M34 14 v30" fill="none" stroke="${sandOr(ink)}" stroke-width="1"/>`),
  "14": frame(`<path d="M24 14 h34 v28 H24 z M24 22 h34 M30 30 h16" fill="none" stroke="${indigo}" stroke-width="1.4"/>`),
  "15": frame(`<path d="M26 12 h28 l10 10 v24 H26 z M54 12 v10 h10" fill="none" stroke="${ink}" stroke-width="1.4"/>`),
  "16": frame(`<path d="M18 16 h52 M18 28 h40 M18 40 h46" fill="none" stroke="${indigo}" stroke-width="1.4"/><circle cx="70" cy="40" r="2" fill="${teal}"/>`),
};

function sandOr(fallback) {
  return fallback;
}

export function courseGlyph(id) {
  return marks[id] || marks["01"];
}
