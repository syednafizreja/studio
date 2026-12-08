# Change manifest

Workspace: `C:\Users\ASUS\AppData\Local\Temp\studio-living-atlas-01`

Original checkout `C:\Users\ASUS\studio` was not modified.

## Added

- `src/atlas/tokens.css`
- `src/atlas/atlas.css`
- `src/atlas/beam-model.js`
- `src/atlas/beam-stage.js`
- `src/atlas/figures.js`
- `src/atlas/meta.js`
- `pathways.html`
- `learning.html`
- `scripts/assemble_atlas.mjs`
- `scripts/atlas_courses.mjs`
- `scripts/review-atlas.mjs`
- `test/atlas.test.js`
- `docs/design/DESIGN_DIRECTION.md`
- `docs/design/DESIGN_SYSTEM.md`
- `docs/design/COMPONENT_CATALOGUE.md`
- `docs/design/INFORMATION_ARCHITECTURE.md`
- `docs/design/PHASE_1_REPORT.md`
- `docs/design/CHANGE_MANIFEST.md`
- `docs/design/review/*.png`

## Edited

- `index.html` homepage, shell, and Course 14 beam
- `courses.html` filters, course map, subject marks, prerequisite lines
- `src/learn/catalogue.js` filter behaviour
- `src/learn/home.js` pathway and review links point at the new pages
- `src/learn/research-html.js` shell links, breadcrumbs, Atlas CSS
- `research.html` and `research/*/index.html` regenerated from that script
- `courses/*/index.html` overview grid and breadcrumbs only
- `test/home.test.js`, `test/catalogue.test.js`, `test/course11.test.js`, `test/course12.test.js`, `test/course13.test.js`, `test/course14.test.js` so pathway sentences are required on `pathways.html`
- `docs/decisions.md` one new entry

## Not edited

- `src/app.js`, `src/stage.js`, `src/rooms.js`, `src/balance.js`
- `studio.html`
- Lesson HTML, laboratory HTML, and scientific Python
- Progress key names
