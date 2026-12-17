# Foundation practice and feedback standard

Courses 01 and 02 keep one mastery pair per lesson in `src/learn/bank-01.js` and `src/learn/bank-02.js`. Retrieval and transfer are further items in those same files. They are not a second mastery system and they do not add a storage key.

The learner is assumed to know arithmetic and a right angle. A correct browser entry is one response. It is not professional competence, research independence, or an oral defence.

## Sequence

Use the parts the item actually needs.

1. Understand. The lesson reading names the object in ordinary language.
2. See. The guided panel shows the same object. It is a JavaScript twin. It does not run Python.
3. Follow. The lesson's worked example, and the mastery primary item, use that example.
4. Predict. The learner commits a value before the worked number is shown.
5. Attempt. The follow item uses new inputs. Retrieval on the last lesson mixes earlier ideas. Transfer uses a configuration the lessons do not print.
6. Feedback. A miss names the kind of mistake when the entry matches a known confusion. It does not print the target.
7. Retry. Another entry is always accepted. There is no lockout.
8. Retrieve. Lesson 08 of Course 01 and lesson 13 of Course 02 repeat earlier relations with new numbers. The scheduled review in `academy-learn-v1` remains the persistent reminder.
9. Transfer. One challenge per course asks for the relation on a new physical case, plus a written rubric.
10. Explain. The written box is kept in the page until the learner leaves. It is not marked and it is not an oral defence. On Course 02 the same lines point at a Python file the learner runs locally. The page does not execute that file.

## Item fields

`pair(lessonId, primary, follow)` sets `id` to `<lessonId>:primary` or `<lessonId>:follow`, and `level` to `worked` or `independent`. The course id in front of that lesson id is the full name, for example `01:04:follow`.

A numeric item carries `prompt`, `hint`, `step`, `near`, `because`, `expect`, `tolerance`, `digits`, `unit`, and an optional `fault`. `expect` is a function, so a JSON dump of the item does not contain the calculated digits. `hint` names the relation. `step` names the next move. `near` shows the shape of the working without the final number. `because` is the sentence used only after a correct independent entry or an explicit reveal. `fault` replaces a plain miss when the entry matches a known confusion, and it is discarded if its text contains the formatted target.

A choice item carries options with a `why` for the selected option. The correct label is not copied into the miss. Programming items in Course 02 use this choice form when the objective is a decision about code, data, or a test, rather than a single magnitude.

Retrieval and transfer add `title`, `level` (`retrieve` or `transfer`), `tags`, and, on the transfer item, `rubric`, `method`, and `assumptions`.

## What a miss may say

| Confusion | What the note names | What it leaves out |
| --- | --- | --- |
| Unit | The entry is still in the original unit, or it is a factor of 1000 away | The converted target |
| Sign | The magnitude matches and the direction is reversed | The signed target |
| Trigonometry | Sine and cosine were swapped, or degrees were used as radians | The component |
| Equilibrium | The entry matches the other cable, or it repeats the load | The asked tension |
| Numerical | The absolute difference is outside the stated tolerance | The expected digits |
| Python | A short loop, a page that does not run, or a copied T1 result | The hidden output |
| Data | A blank was treated as zero, or a printed mean was reused | The new row's result |

## Reveal

The first miss opens the hint. The second opens the next step. The third opens the near-worked structure and stays on the same item. The worked number appears only when the learner uses Show the worked solution, or when an independent correct entry is accepted. A correct entry after that reveal advances the pair and does not count as mastery.

## Storage

Mastery state stays inside `academy-learn-v1`, in the lesson's `check` (`stage`, `misses`, `revealed`). A stored miss count of 3 is kept. Retrieval and transfer answers, and the written reasoning, live in the page only. Leaving the page drops them. The lesson mark is unchanged by those items.

## Limits

The pages do not run Python, NumPy, SciPy, pandas, pytest, or git. A residual near zero verifies the written equations. It does not measure a built joint and it does not show that a member is safe. A passing numeric check does not score the written rubric.
