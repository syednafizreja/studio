# Assessment and competence framework

This document records what the Academy measures today, and the framework to adopt before any new certificate language is written. It does not add a grader. Completion remains a local mark in the browser.

The standard to protect: a student can explain the system, write the relation, compute it, check it another way, say what the number does not mean, and do that again on a problem whose numbers were not on the page. Finishing the pages is not that standard. The Academy does not certify a professional engineer or an independent researcher.

## What is measured now

| Act | Where it lives | What a pass actually is |
| --- | --- | --- |
| Numeric check | `form[data-check=numeric]` graded in each course’s `course.js`, with `judgeNumeric` available in `src/learn/judge.js` | The typed number lies inside an absolute tolerance, optionally plus a relative tolerance. A reversed sign and a factor of 1000 can be marked partial. On a miss, the working tree’s `missWithoutAnswer` does not print the expected value. A pass confirms the value. |
| Choice check | `data-check=choice` | The selected option matches `data-correct`. The miss text is the option’s `data-why`. |
| Explain box | `data-check=explain`, twelve lessons, `data-min` 80 to 120 | The trimmed string is at least that many characters. The model paragraph is then shown. The status line says there is no automatic mark for prose. |
| Lesson mark | `#mark-complete`, gated by `checksPassed` in `src/learn/check-gate.js` | Every numeric form and every choice form on the page has a passing `.check-result`. Explain forms are ignored by this gate. A page with no numeric or choice form can still be marked. |
| Mastery check | Bank pair per lesson, `judgeSide` in `src/learn/judge.js`, injected from the learning record | A second item, numeric or choice, judged like the lesson check. Passing it sets mastery separately from the lesson mark. |
| Studio room | `judge` in `src/balance.js` | The room’s force condition. Clearing a room does not mark a lesson. Course 01 lesson 00 says so, and the room guide links out to lessons. |
| Pathway or catalogue visit | `pathways.html`, course indexes | No progress is written. “Available” is a publication flag. |

A student can therefore hold a completed Course 01 lesson while the explain box contains any 80 characters, and can hold a mastery flag for a second item that still sits on the same relation. Neither state is an oral defence.

## Why the current gates are not enough

Retrieval practice improves later test performance when the practice requires recall rather than restudy (Adesope, Trevisan, and Sundararajan, Review of Educational Research, 2017, g = 0.51 against restudy). Copying 3.536 kN from the sentence above the box, which the published lesson 04 allows, is restudy with a submit button.

Formative feedback helps when it tells the student about the task and the next move. The working-tree miss text for cable B does that: it points back at the equation and does not give the tension. The published lesson gives the tension before the question. Feedback that includes the answer removes the retrieval.

Engineering problem-based courses are assessed with reports, portfolios, and oral presentations because a unit test misses the professional act (systematic review of PBL in engineering, NSF PAR). Mathematical-modelling research treats competence as several sub-competencies, not as one correct numeral (Educational Studies in Mathematics, 2021). A review of modelling in undergraduate engineering reaches the same conclusion about judging process and result together. Those sources do not supply a validated rubric for this Academy. The rubric below is a local instrument, to be tried on the courses that already have `questions.html` and `oral.html`, and to be changed if it does not separate weak work from strong work.

## Levels of support

Use these in order. Do not skip to an unguided problem for a student who has only the entry knowledge of Course 01.

| Level | What the student receives | What is scored |
| --- | --- | --- |
| 0. Worked example | Full derivation and the number, after an attempt when the lesson is the first meeting | Nothing, or a self-explanation prompt that is not called a mark |
| 1. Completion | The diagram and all but one line | The missing line, with units |
| 2. Independent exercise | The diagram, the conventions, no target value | The number, the residual, and the units |
| 3. Transfer | A new geometry or a new load using the same relation | The number and a sentence naming what was kept from the original model |
| 4. Integrated project | A file the student can run, plus a hand check | Agreement of the file with the hand check, and a list of checks that were not run |
| 5. Defence | Questions a person asks, without the model answer on screen | The rubric rows below |

Course 01 lesson 04, published, is level 0 and level 2 on the same screen: the worked number and the question are both visible. The local edit moves one question toward level 2 and leaves the worked numbers later on the scroll. Course 15’s explain box is labelled like level 5 and scored like a character count.

## Rubric

Score each row 0, 1, or 2. A foundation pass on a course project needs no zero on rows A–E, and a 1 or 2 on F. A first-exposure pass may leave D–F for later. The numbers are the Academy’s own cut, not a published standard.

| Row | 0 | 1 | 2 |
| --- | --- | --- | --- |
| A. System | The object, the load, or the support is misnamed | The object is named; a support or a load is missing | Object, loads, supports, and what was left out are named |
| B. Quantities | Units mixed, or a symbol used before it is defined | Units present on the final number only | Units carried through, and the sign convention stated |
| C. Relation | The equation is the wrong physical statement | The equation matches the system, with a slip in a term | The equation matches the system, and the assumption that justifies it is stated |
| D. Execution | The arithmetic or the program does not implement C | The implementation matches C, with a slip the residual would catch | The implementation matches C, and the student can point to the line that does so |
| E. Check | No independent check | A residual or a second method was computed | The check is independent of the program, and the student says what a small residual does not prove |
| F. Transfer and limit | The same numbers are repeated on a new question, or a research claim is added | The method is applied to a new load or geometry, and one limit is named | The method is applied to a new case, and the student refuses a claim the model cannot support |

Rows A–C are conceptual. Row D is execution. Row E is verification. Row F is judgement. A numeric widget can score D and part of E. It cannot score A, C’s assumption, or F. Those stay in the written or spoken defence.

## How this maps onto the six capabilities

| Capability | Evidence that would count | Evidence that must not count |
| --- | --- | --- |
| Physical understanding | Row A on a figure the student did not label | A room cleared in Studio |
| Mathematical formulation | Rows B and C | A choice item whose correct sentence is the only precise sentence on the page |
| Computational implementation | Row D from a file the student ran | A JavaScript laboratory moving while the student watches |
| Engineering simulation | A deck or a script the student can point through, plus the sentence naming what did not run | A pipeline illustration, or a stored NSGA front |
| Verification and uncertainty | Row E, including a stated tolerance | A residual of the same bug in two programs |
| Research defence | Row F on a claim with a boundary | An explain box of 80 characters, or a dossier marked “planned” or “available” |

## Oral questions already in the repository

Courses such as 08 and 12 ship `questions.html` and, in Course 12, `oral.html`. Course 08’s buckling question already contains the distinction between the Euler load and the Windows CalculiX factor 732.8435. That page is a question bank for a person to ask. It is not wired to the lesson mark. Leave it unwired to automatic completion. Use the rubric on a sample of those questions before writing new ones.

Suggested first oral set, using objects the courses already compute:

1. Course 01. Given the two-cable figure and not the tensions, obtain cable B and substitute both tensions back into ΣFy.
2. Course 05. Move the 12 kN load and recompute the two reactions. Say why the sum of the vertical reactions matches the load.
3. Course 07. From E, L, A, and P, obtain the tip movement and say why that number is not a CalculiX run.
4. Course 09. From mass and stiffness, obtain the period and say what a response spectrum is not.
5. Course 13. Given the two synthetic members, state the boundary and refuse a ranking of real steel against real concrete.
6. Course 16. Pick one dossier and name one door that stays closed.

A pass is a rubric sheet, not a new badge in `localStorage`. If a local note is stored, store “defence recorded” only after the sheet exists, and never treat it as a professional qualification.

## Retrieval and spacing

The mastery bank is the right mechanism for a second attempt. Schedule it on a later day, not at the bottom of the same lesson, if the aim is the spacing effect reported in classroom studies. Interleave the return: a Course 05 reaction check on the day the student is in Course 07, because both use equilibrium. Do not interleave an entirely new theory into a first exposure.

Feedback on a miss should keep the working-tree pattern: name the relation and the unit, withhold the target, and mark a sign error as a sign error. Do not reveal `.model` for an explain box and call that feedback on the student’s reasoning. The model can sit on a second screen the student opens after they have written.

## What not to build yet

- A certificate, a cohort grade, or a server account.
- An automatic score for prose.
- A rule that a Studio room completes a lesson, or the reverse.
- A single “mastery” flag that collapses rows A–F.

## First assessment slice

On the published lesson 04, put the cable-B question above any printed tension, and keep the miss text free of 8.966. Confirm with a browser that a wrong entry does not show 8.966 and that the mark stays blocked until the numeric and choice checks pass. Leave the explain boxes as ungraded writing prompts, and change any surrounding sentence that calls them a defence. That slice does not require the full rubric to be implemented.
