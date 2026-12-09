# Curriculum status audit

Checked 9 Dec 2026 against `src/learn/map.js` at `ad16bdf`, then edited on that tree.

## What the registry actually says

All 16 courses have `publication: "available"` and a real folder of lessons.

Pathways 01 and 02 are `available`. Pathways 03 to 12 are `partial`. Each of those twelve has an `href` and a `courses` list. None is `planned`. Pathways 11 and 12 point at Course 15 and Course 16. Those courses are published. The prompt table that called pathways 11 and 12 planned does not match this file, so the registry was not changed.

## What was confusing

The catalogue grouped courses under pathway headings whose badge said only "Available now". A learner could read that as the course being closed. The course row itself already said "Available now".

## What the pages say now

A course badge reads "Course status: Available now".

A pathway badge reads "Pathway status: Available now" or "Pathway status: Available now".

The homepage says a pathway status is not a course status, and that every taught course is available now. It still says pathways 03 to 12 are available and that no path is planned, because that is what the registry records.

The course publication filter no longer offers "Available now". That value is not a course publication state.

## Tests

`test/status.test.js` checks the registry split and the badge wording. `test/catalogue.test.js` still requires the exact phrases "Available now" and "Available now" inside the matching row, which the new badges contain.
