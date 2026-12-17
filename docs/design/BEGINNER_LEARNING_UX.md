# Beginner learning UX

The panels sit in the existing lesson page. Paper, ink, and accent stay the tokens already on the page (`--bg`, `--ink`, `--accent`, `--rule`). Geist and the serif headings are untouched. No new palette, no points, and no mastery badge.

## What the learner can see

- A line under the title says which lesson this is and that the check already on the page is the record.
- The panel title says what to do.
- A status line says what was wrong, or that the step matched.
- Hints add one further clue. The third hint on the millimetre conversion states the converted value.
- Reset clears the panel. It does not clear a passed lesson check. Reset on lesson 04 does hide the worked solution again, as it did before this slice.

## Layout

Below 900 px the panel is one column: words, controls, then the figure. From 900 px the controls and the figure sit side by side. There is no third column.

Controls use the native tab order. A slider moves with the arrow keys. Buttons and fields are at least 2.75 rem tall, except a checkbox. Focus uses the accent outline. Reduced motion removes panel transitions.

If the script does not run, the sentence above the empty panel still tells the learner what to do on paper.

## What a control is allowed to claim

A panel may say that its numbers come from `foundations.js` or `barbench.js`. It may point at the Python file to download. It may not say that the browser executed Python, NumPy, SciPy, pandas, pytest, or git.

The lesson mark stays behind the existing numeric and choice checks. Panel writing, sorting, and ticks do not mark the lesson and do not count as an oral defence.

## Answer reveal

Lesson 04 still hides 7.321 kN, 8.966 kN, and 3.536 kN until the cable-B check passes or the learner presses Show the worked solution. The joint panel starts at 6 kN with different angles, so opening the page does not print the hidden pair. Setting the panel back to the worked angles will compute them, because that panel is an explorer of the same function. The check itself still withholds its expected value.
