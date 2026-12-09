# Final design review

Reviewed on 9 Dec 2026 in the integration tree, then checked again after the repairs. Screenshots were taken in headless Chrome 158.0.8127.108. Widths were 390, 768, 1024, 1280, 1440, and 1920 px. This is a review of the pages that were opened, not a claim that every lesson was art-directed by eye.

## What was opened

Homepage, course catalogue, pathways, Course 01 overview, lesson 04 of Course 01, the Course 05 shear and moment laboratory, Studio at `#/push` and the studio map, the learning dashboard, the research hub, the ShellBench dossier, the about region of the homepage, and Course 15 lesson 00.

## What holds

The homepage at 1440 and 1920 px puts the headline beside the teaching beam. The beam is the Course 14 closed form. At 12000 N/m the figure reads 48 kN, 96 kN m, 72 MPa, and 15.238 mm, with the fraction 8/525 m. The night panel, the labelled load, and the assumption paragraph are one instrument, not a row of cards.

The catalogue is a list with filters, not a grid of identical cards. Pathway status on that page matches the registry: pathways 01 and 02 available, all 12 pathways available.

The research hub leads with the limit: a stored number is not a measurement, and the Academy is not a degree. The seven dossier titles are the seven studies.

Studio at 390 and 1440 px keeps the cyan handle, the ring, Try, and Reset. The chapter strip shows eight rooms, which is the open chapter.

## What was weak, and what changed

The lesson figure sat under a repeated progress block, including a second Continue control. The figure now follows the stand. Continue stays in the header.

The laboratory stage reserved 68vh and drew the words "Engineering instrument" over the picture. The heading is the name. An SVG uses its viewBox. A canvas keeps a real height.

Studio map names were broken across two lines inside a 2.4rem cell. They are now one line: push, still, match, slant, two, weight, shove, joint, and the same treatment for the other chapters.

A lesson number field inherited the light input background. It is now rgb(16, 22, 28) with rgb(231, 238, 243) text.

Below 1180 px the lesson outline made the page 6 px wider than the window. The outline now clips that overflow. At 768 px the document scroll width matches the client width.

## What is still plain

The homepage below the hero is a long editorial page. The tests require those sections to stay. It is not a one-screen product, and it was not cut to look shorter.

Lesson pages use the course header (Academy, the course, progress, lesson numbers) rather than the eight-link shell. Root-absolute links would break at the lesson depth. The shell is on the home, catalogue, pathways, learning, and research pages.

The shear diagram is the laboratory's own SVG. It is readable at 1440 px and at 390 px. It was not redrawn.

Not every screen was compared at all six widths by eye. Overflow was measured at all six. Screenshots were kept for 390 and 1440, and for 1920 on the home, the lesson, the laboratory, and Studio. Extra shots were kept where a page overflowed.
