# Information architecture

The shell destinations are Home, Courses, Learning paths, Laboratories, Your learning, Studio, Research, and About.

| Destination | Page |
| --- | --- |
| Home | `index.html` |
| Courses | `courses.html` |
| Learning paths | `pathways.html` |
| Laboratories | `index.html#laboratories` |
| Your learning | `learning.html` |
| Studio | `studio.html#/push` |
| Research | `research.html` |
| About | `index.html#about` |

A room hash on the homepage still redirects to `studio.html`. An empty Studio hash still opens `#/push`.

## Where a fact lives

Pathway status is generated from `PATHWAYS` in `src/learn/map.js` onto `pathways.html`. The homepage states the count: pathways 01 and 02 are available to begin, and pathways 03 to 12 are partly open. It does not repeat each purpose.

The catalogue lists all sixteen courses from the same registry. Search matches the title and the lead. Filters add subject, learning level, prerequisite status, published status, and tool. The course map above the list is the same twelve paths.

Course indexes keep their existing lesson text. An overview grid adds the registry counts, the named prerequisites, the pathway, and a subject mark.

Your learning reads `academy-learn-v1`, the legacy `academy-course-01` through `academy-course-16` keys, and `studio-arrows-cleared`. A visit is not a completed lesson. Nothing on that page is a grade or a certificate.

Research pages are still written by `src/learn/research-html.js` from `src/learn/research.js`. The seven studies, their revisions, and their limits stay in that generator. The homepage keeps the study names and the sentences the public page already used, including the ShellBench figures and the statement that an interactive campaign model is not a page on this site.

## What a new learner sees

Course 01 is the start. The catalogue says so. The pathway page says an experienced learner can open any published course, and that prerequisites are named on the course.
