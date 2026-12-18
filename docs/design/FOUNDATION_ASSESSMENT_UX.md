# Foundation assessment UX

The mastery block, the review block, and the retrieval block use the existing learning panel. Paper, ink, and the accent are unchanged. No new font and no homepage change.

## Where the blocks sit

On a lesson, the chrome sits after the opening stand. The mastery check and the scheduled review sit at the end of the article. Retrieval and transfer render only on Course 01 lesson 08 and Course 02 lesson 13, after the review. Other lessons do not grow an empty practice section.

## Attempt

The answer field is labelled with the unit, for example "Answer, in kN". It is described by the prompt. A choice uses a radio group described by the same prompt. The check button submits the form. Enter in the numeric field submits. Enter in the written box inserts a new line.

After a miss, focus moves to the live status. The first miss opens Hint available. The second opens Intermediate step. The third opens Near-worked structure. Show the worked solution is a button, present only after at least one miss, and only while the worked number is still hidden. Activating it opens Worked solution and says that typing the value now is not an independent solution.

A later correct entry on that revealed item moves to the next item or back to the first. The status does not say the mastery check passed.

## Retrieval and transfer

Each item has a heading, a prompt, and a check. The transfer item adds the rubric as a list and a textarea labelled "Written reasoning. This box is not marked and it is not an oral defence." The note above the section says the problems use new numbers, that a pass is one response in this browser, and that the page does not run Python.

The status line for a match says the lesson mark is unchanged. A miss uses the same diagnostic note as a mastery item and does not add the target. The written text is put back into the box if the learner checks an answer, and it is dropped when the page is left. Nothing is written to `academy-learn-v1` for these items.

Lesson 13 also links `project/transfer/`. That Python project runs on the learner's computer. The panel on the page is the JavaScript check and does not execute the file.

## Keyboard and the accessibility tree

Buttons, the numeric field, radios, the textarea, and the reveal control are in tab order. Status text uses a live region. The reveal control and the practice status can take focus after the action that created them. Slider controls on the guided panels keep their minimum and maximum in the element, so the accessibility tree exposes the endpoints.

A screen reader was not available for this pass. Keyboard focus and the accessibility tree were checked in the browser. That is not a screen-reader pass.

## What the layout must not do

The blocks must not cover the lesson, force a horizontal scroll at the checked widths, or show the worked tension of lesson 04 before its own reveal. The guided panels stay in place. Their colours are the tokens already on the page.
