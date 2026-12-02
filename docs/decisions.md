# Decisions

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.

## 2026-12-02 — The site root is the Academy

The root page is the Academy home. The forty-room lesson stays at `studio.html`, with the same scripts, the same progress key, and the same hash routes. A room hash on the root, such as `#/push`, redirects to `studio.html` with that hash and the same query string. The lesson engine was not rewritten.

The home states the purpose of the programme and the boundary of what is open. Programming, mechanics beyond the pictures, finite elements, and the portfolio studies are named as not open. They are not links. The home uses the existing colour tokens. Its title is the one size larger than a room title.

## 2026-12-02 — Course 01 is a taught course beside Studio

Studio stays the forty-room laboratory at `studio.html`. The lesson engine was not changed. Course 01 lives under `courses/01-engineering-foundations/` and is linked from pathway 01. The other eleven pathways stay planned.

The shared calculation is `js/foundations.js`, with a Python twin in `python/foundations.py`. The same cable formulas are used by the tests, the vector laboratory, and the downloadable programs. The site calculates in JavaScript. Python runs on the learner's machine. The page does not claim that Python runs in the browser.

Angles are measured from the positive x axis, anticlockwise, in degrees. Positive x is to the right and positive y is up, matching Studio. A rise above the negative horizontal is 180 degrees minus that rise. The worked joint is 10 kN down, 30 degrees above the negative horizontal, and 45 degrees above the positive horizontal. The mini project is 8 kN down, 40 degrees above the negative horizontal, and 60 degrees above the positive horizontal. Those numbers come from `twoCableJoint`. A zero residual checks the model. It is not a safety proof. The laboratory is a particle teaching model, not a building analysis.

Progress for the course is `academy-course-01` in this browser. It is not `studio-arrows-cleared`, and it is not a certificate.
