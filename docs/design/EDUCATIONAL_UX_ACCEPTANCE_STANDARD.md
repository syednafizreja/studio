# Educational UX acceptance standard

This standard applies to every later implementation slice. A slice that changes what a learner can see or do must answer the questions below in its implementation report. A slice that cannot answer one of them is not ready to review.

The visual identity stays. Homepage tokens on `body.calm` in `src/calm.css` remain paper `#f6f1e7`, ink `#1c1917`, and accent `#0056d2`. Display type stays the existing serif stack. Interface type stays Geist. Editorial pages stay light. Laboratories and `studio.html` stay dark. A change to those tokens requires a separate approval. Pull requests that only restyle them are out of scope for a curriculum slice.

## What every slice must state

1. Learner problem. Name the confusion, the missing step, or the false impression. "Make it look newer" is not a learner problem.
2. Surface. Name the course, lesson, laboratory, pathway, or journey. If more than one page shares the data, name the registry field as well.
3. Understanding. Say what the learner can do after the change that they could not do before, in one sentence a new student could check.
4. Navigation and interaction. Say what is added, removed, or relabelled. A new link must not send a beginner past a required course without saying so.
5. Representation. If a picture, plot, or readout changes, name the physical or mathematical object and the scene id. One scene must not stand for a different object.
6. Keyboard and touch. The action must work with a keyboard and with a finger. The control needs a visible name.
7. Reduced motion. Do not add motion that ignores `prefers-reduced-motion: reduce`. Existing motion in `src/style.css`, `src/site.css`, `src/ui/ui.css`, and `src/learn/learn.css` is the pattern.
8. Identity. State that the palette, type, and light-versus-dark split are unchanged, or stop and ask.
9. Test. Name the command or the browser steps. A page that opens is not a test of a calculation. A hidden answer must be checked in the accessibility tree or by asserting it sits in a `hidden` element until the intended event.

## Learning rules that travel with the interface

- Show the system, the known values, and the convention before asking for a number.
- Do not print the target of a check in the normal page, in a live region, or in a collapsed disclosure the learner can open before the attempt.
- A wrong attempt explains the relation or the unit and does not give the full answer.
- An explicit reveal is a control the learner chooses. Reset returns the page to the hidden state and clears the attempt.
- A browser picture is not a solver result. The page says which machine produced the number.
- A lesson mark, a short written response, a Studio room, and an oral defence are different events. The interface must not use one word for all of them.
- Pathway status "available" means the pages can be opened. It does not mean the path contains every prerequisite or that the learner is qualified.

## What does not pass

- A new colour, font, or theme with no change in what is taught.
- A second copy of a course list, a progress key, or a research number.
- A control that claims to run CalculiX, OpenSeesPy, Gmsh, or pymoo inside the browser.
- A decorative scene reused for an unrelated lesson objective.
- A test deleted or loosened so that a missing interpreter counts as a pass.

## Where this is checked

The slice report answers the nine questions. `node --test` covers registry agreement, hidden answers, and links. A change to a readout or a multi-step page also needs the interaction named in the report, either by a browser pass or by a documented limit if no browser was available.
