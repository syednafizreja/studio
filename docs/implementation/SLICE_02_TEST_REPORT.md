# Slice 02 test report

Recorded 18 December 2026 (UTC+8). Python 3.12.15 and pymoo 0.6.2, from the existing virtual environment at `C:\Users\ASUS\Research\studio-implementation-2026-12-17\py312-test`. That environment is not in the repository. `node --test` saw `python` as that 3.12.15 interpreter.

## Full suite

`node --test` in the Slice 02 worktree: 245 passed, 0 failed, test-runner duration 51.8 seconds.

The Slice 01 baseline on this repository was 239 passed and 0 failed. The six added tests are in `test/beginner.test.js`. No test was removed or loosened.

`test/learn.test.js` now walks folders under `src/learn/`. The em dash and en dash checks are the same. The old loop called `readFileSync` on the new `beginner` folder and threw `EISDIR`. The first full run after the panels were added was 244 passed and that one throw. The walk was fixed, and the suite above is the run after the fix.

Course 02's Python files and both notebooks ran inside that suite, through the existing course tests. They passed.

## What the new tests check

- 1 m = 1000 mm, 1 kN = 1000 N, and weight = mass times 9.81.
- An empty conversion box is not treated as zero metres.
- Vector magnitude, component signs, and the prediction from 0 degrees to 90 degrees.
- A joint at 6 kN, 20 degrees, and 50 degrees has a residual under 1e-9 and is not the worked joint. The worked joint is still 7.321 kN and 8.966 kN.
- Degrees passed to cosine do not reproduce the worked joint. Raising the load raises both tensions for the worked angles.
- A blank CSV force is rejected and left out of the mean. A zero area is not reported as zero stress.
- Bisection of x squared minus 2 lands within 1e-4 of the square root of 2.
- Every Course 01 and Course 02 lesson, and every laboratory in those courses, has its panel hook.

## Browser

Microsoft Edge, headless, through Playwright, against a local static server of this worktree. 32 pages (9 Course 01 lessons, 1 vector laboratory, 14 Course 02 lessons, 8 Course 02 laboratories). Widths 360, 390, 414, 768, 1024, 1280, 1440, and 1920 px. Reduced motion on. 256 page loads. Document scroll width did not exceed the viewport.

On lesson 04 at 1280 px the worked solution started hidden, Show the worked solution revealed 7.321 and 8.966 inside that block, and Try again hid it again.

An empty conversion on lesson 01 received "Enter a number of metres. An empty box is not zero metres."

Panel screenshots at 360 px showed one column: the washing-line sorter, the hidden component triangle until a prediction, and the 6 kN joint with residual 0.0000 kN and both arrows. The page colours stayed paper and ink.

## Performance

The full Node suite finished in about 52 seconds of test-runner time, with the Python course files as the long part. The browser pass took about 3 minutes. No new image, font, or 3D library was added. The vector laboratory still loads the existing Three.js module.

## Accessibility

Controls are native buttons, selects, sliders, and text fields. Tab order follows the panel source. Slider keys are the browser's arrow keys. Focus uses the existing accent outline. Status text is in an `aria-live` region. A checkbox is not stretched to the full row.

## Limitations

The browser pass did not click every slider at its minimum and maximum. Those bounds are covered by the calculation tests. It did not run a screen reader. The Show button was clicked on lesson 04 only, not on every lesson, because the other lessons do not use that reveal.

The panels do not execute Python. Notebook execution in the suite is the local run, not a run inside the page.

Reaching the last lesson is not recorded as mastery.

## Closeout, 18 December 2026

The section above is the result recorded when the panels were first committed. This closeout does not replace it.

### Lesson 03 rounding

`components2d(10, 30)` has horizontal part `10 cos 30°`, printed by `formatForce` as 8.660 kN. The unrounded dot product with `(10, 0)` is `10` times that part, `86.602540...` kN², which `formatForce` prints as 86.603. Multiplying the already rounded 8.660 gives 86.600. The lesson now says both, and it says that `10 × 8.660` is not 86.603. One regression test locks that relationship and rejects the old sentence. The full suite is therefore 246 passed and 0 failed, one more than the 245 above.

`node --test` in the closeout worktree, with Python 3.12.15 and pymoo 0.6.2 on `PATH`: 246 passed, 0 failed, test-runner duration 52.1 seconds. `git diff --check` exited 0.

### Lesson 04 in Edge

Browser: Microsoft Edge 159.0.4402.55, headless, through the Playwright already installed for Slice 02. Fresh context, 1280 by 900, reduced motion. The page was `courses/01-engineering-foundations/lessons/04-equilibrium.html`. Visibility was taken from the `hidden` attribute, from `innerText` (which skips hidden text), and from leaf text nodes that are not inside a `[hidden]` ancestor. No screen reader was used.

| Step | What was done | What was observed |
| --- | --- | --- |
| Initial | Load the page | `#worked-solution` had the hidden attribute. No visible leaf contained 7.321, 8.966, or 3.536. |
| Wrong attempt | Focus the cable-B field, type `1.000`, press Enter | The solution stayed hidden. The status was "Not yet. Stay with TB × cos 45° × (sin 30° / cos 30° + 1) = 10. You already have cos 45°, sin 30°, and cos 30°." It did not contain either tension. No other visible leaf showed the hidden numbers. |
| Correct attempt | Select the field, type `8.966`, press Enter | The hidden attribute was removed. Visible text included 7.321 and 8.966. The status said "That matches. The calculation gives 8.966." |
| Retry | Tab from the field to Try again and press Enter | Focus outline on Try again was not `none`. The solution was hidden again. The cable-B field was empty. The check status was empty. The hidden numbers were not visible. |
| Explicit reveal | Shift+Tab to Show the worked solution and press Enter | Focus landed on that button. The solution became visible again. |

The same Edge session then loaded the 32 Course 01 and Course 02 lesson and laboratory pages at 360, 390, 414, 768, 1024, 1280, 1440, and 1920 px. No page was wider than its viewport, and each page mounted a panel. The browser console recorded no error.

A screen-reader pass is still outstanding. Slider endpoints were not clicked again in the browser. Those bounds remain in the calculation tests. The panels still do not execute Python.
