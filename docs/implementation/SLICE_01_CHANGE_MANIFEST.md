# Slice 01 change manifest

Workspace: `C:\Users\ASUS\Research\studio-implementation-2026-12-17\workspace`

Base commit: `e9c2e58c97f16a8236a95af8429126d0ce0477d6`

The original checkout `C:\Users\ASUS\studio` was not edited. After this slice its porcelain count was still 140 and `requiredPrerequisites` does not occur in its `src/learn/map.js`.

## Inherited state, not part of Slice 01

Captured before any slice edit:

- `deliverables/inherited-tracked.patch` is `git diff --binary HEAD` from the original checkout.
- `deliverables/original-status.porcelain.txt` and `original-untracked.txt`.
- `deliverables/baseline-manifest.sha256` and `workspace-inherited-manifest.sha256`.

`git apply --binary` reproduced every tracked change except three files. `courses/01-engineering-foundations/js/course.js` differed by line endings (git blob hash `a54ca10b988d7ef66e2318b6d1d551541f3f9f82` on both sides, file sizes 10110 and 10113). The two Course 02 sample PDFs had the same length and different bytes. Those three files were copied byte for byte from the original checkout. After that copy, all 131 tracked paths and the seven untracked paths (six audit documents and `src/learn/check-gate.js`) had matching SHA-256 hashes. The snapshot ref `refs/backup/pre-audit-2026-12-17` was left in place.

## Slice 01 source changes

The pre-review checkpoint is `C:\Users\ASUS\Research\studio-implementation-2026-12-17\deliverables\SLICE-01.patch` (56 files, SHA-256 `7b79e7c7c70e6ed4a193db2c2efa614ab6fc1aa5d7da3092998c24e553d8d3f7`). That file was not overwritten.

The reviewed patch is `deliverables/SLICE-01-reviewed.patch`. It adds the pathway link wording, the verification notes in these three reports, and:

- `docs/implementation/ACADEMY_ARCHITECTURE_AND_UX_REVIEW.md`
- `docs/design/EDUCATIONAL_UX_ACCEPTANCE_STANDARD.md`
- `docs/DEVELOPMENT_WORKFLOW.md`
- `docs/implementation/NEXT_IMPLEMENTATION_SEQUENCE.md`

These are the files whose bytes differ from the inherited workspace for a curriculum reason. Test caches and sample binaries that the suite rewrote were restored or removed and are not in this list.

| Area | Files |
| --- | --- |
| Registry and learning UI | `src/learn/map.js`, `src/learn/home.js`, `src/learn/view.js`, `src/learn/course-boot.js` |
| Catalogue and paths | `courses.html`, `pathways.html`, `README.md` |
| Course indexes | `courses/*/index.html` for all 16 courses |
| First lessons | `courses/*/lessons/00-*.html` for all 16 courses |
| Cable joint | `courses/01-engineering-foundations/lessons/04-equilibrium.html`, `courses/01-engineering-foundations/js/course.js` |
| Prerequisite notes | `courses/09` through `courses/12` `prerequisites.html` |
| Assessment wording | `courses/15-scientific-research-publication/assessment.html`, `courses/16-research-specialisations/assessment.html` |
| Tests | `test/slice01.test.js` (new), `test/learn.test.js`, `test/research.test.js` |
| Living visual map leads | `docs/visual-learning/LESSON_VISUAL_MAP.md` (three lead lines only) |
| This slice's notes | `docs/implementation/*.md` |

The six audit documents were inherited and were not rewritten, so the quotations of the old headlines remain as the record of what the audit found.

## Not in the slice

- No colour, type, or CSS change.
- No commit, push, or deploy.
- Open pull requests 2 and 4 were not merged. Pull request 2 edits `DESIGN.md` and `src/calm.css`. Pull request 4 edits the Studio room card. Both are interface branches.
- `__pycache__` directories created by the test run were deleted from the workspace.
- `tie_response.pdf`, `tie_stress.pdf`, and `courses/06` `shell.svg` were restored to the inherited bytes after the suite rewrote them.
