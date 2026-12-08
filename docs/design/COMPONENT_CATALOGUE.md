# Component catalogue

The site is static HTML, CSS, and ES modules. These are the Phase 1 pieces. Names in the brief are matched to the class or module that implements them.

| Brief name | In the repo |
| --- | --- |
| AcademyHeader | `header` in `scripts/assemble_atlas.mjs` and `header()` in `src/learn/research-html.js` |
| Navigation | `#site-nav`. Current page uses `aria-current="page"`. |
| ResponsiveDrawer | Below 860 px the Menu button toggles `.is-open` on `#site-nav`. Escape closes it. |
| Breadcrumbs | `nav.crumbs` |
| PageIntro | `.kicker`, `h1.atlas-display`, `.lead` |
| CourseIdentity | `src/atlas/figures.js` `courseGlyph`, plus `.course-figure` |
| CoursePathMap | `ol.course-map` on `courses.html` and `ol.pathways` on `pathways.html` |
| LessonNavigator | Existing `ol.path` on a course index. Not redrawn. |
| VisualCanvas | `#beam-figure`, drawn by `src/atlas/beam-model.js` |
| EquationPanel | `.eq-panel` |
| EngineeringFigure | `.beam-svg` and `.course-figure` |
| DataReadout | `dl.readout` |
| StatusLabel | Existing `p.status` with `data-state` |
| ProgressIndicator | Existing dashboard from `src/learn/view.js`, mounted on `learning.html` |
| SectionDivider | `border-top` on `.band`, `.pathways li`, and `.catalogue-list li` |
| ResearchMetric | Research tables already emitted by `src/learn/research-html.js` |
| AssumptionNote | `.assumption` |
| Footnote | Figcaptions and the teaching-model paragraph |
| Catalogue filters | `#course-search`, `#pathway-filter`, `#subject-filter`, `#level-filter`, `#prereq-filter`, `#status-filter`, `#tool-filter` in `src/learn/catalogue.js` |

`src/atlas/meta.js` holds subject, level, and tool labels taken from the course pages. "Opening course" is Course 01. Every other course is "Continues from earlier courses" because `recommends` names earlier courses. Beginner, undergraduate, and graduate remain the viva words on the homepage. They are not course levels.

Shared behaviour for the beam is `src/atlas/beam-stage.js`. It only updates the figure and the readout. It does not write `academy-learn-v1` or `studio-arrows-cleared`.
