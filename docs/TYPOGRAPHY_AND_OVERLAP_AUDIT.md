# Typography and overlap audit

Checked 9 Dec 2026 in `src/atlas/atlas.css`.

## Root cause that was fixed

The display heading used `line-height: 0.98` and `letter-spacing: -0.03em`. On Palatino Linotype that packs two lines of a large heading into each other's space. The heading now uses line-height 1.12 and letter-spacing -0.015em.

The course and pathway rows used an `auto` third column. A long status could sit on top of a long title. The column is now `minmax(9rem, max-content)`, the row aligns to the start, and titles and statuses may wrap with `overflow-wrap: anywhere` and `min-width: 0`.

Text was not hidden with `overflow: hidden`.

## What was not a full eight-width pass of every route

This pass did not open all 264 lessons and 175 laboratories in a browser at eight widths. The shared course and atlas rules above apply to those pages. A later screenshot pass is still the way to claim zero overlaps on every route.

## Fonts

Geist remains the vendored interface face. Palatino Linotype, Consolas, and Cambria stay local. No new hosted font was added.
