![The last room quotes a whole-building cut of 5.66 percent. The floor cut is 14.3 percent, and 32 of 33 buildings are lighter.](assets/readme_board.svg)

# Computational Engineering Academy

An open-source programme in computational design, mechanics, and sustainable engineering. The work runs from a first force to the judgement a research defence asks for.

Studio is the laboratory that is open. It is a lesson for someone starting from nothing. One force on a point, then what a member will carry, then the shape that carries a load, then where a span needs depth, then how to read one published result.

The figure above is only the last chapter. The school starts at the first room.

[The Academy homepage](https://syednafizreja.github.io/studio/) is the front door: the method, the twelve paths, the tool families, Studio, and the source studies. Only Studio is open. The other paths are planned. The lesson is at `studio.html`. A room address on the root, such as `#/push`, opens the same lesson.

These rooms are the foundation, plus a reading of the ShellBench count. They do not yet teach the diagrid study, the ribs study, or ShellForm.

[![test](https://github.com/syednafizreja/studio/actions/workflows/test.yml/badge.svg)](https://github.com/syednafizreja/studio/actions/workflows/test.yml)

[Academy](https://syednafizreja.github.io/studio/) | [Open Studio](https://syednafizreja.github.io/studio/studio.html#/push) | [The count](#the-count) | [Check](#check) | [ShellBench](https://github.com/syednafizreja/ShellBench) | [Portfolio](https://syednafizreja.github.io/)

## The question

What does a person have to understand, starting from a single push, before the shape of a shell and a published carbon count mean something?

## Five chapters

**Arrows.** Eight rooms. Hold a point by answering its pushes. At the end one arrow can hold a joint. Up is the upward arrow.

**Members.** Eight rooms. A rope, a stick, the ground, a roller, and a pin.

**Shape.** Eight rooms. A cable sags, the weight sits off centre, the curve turns over into an arch, and a grid does the same.

**Thickness.** Eight rooms. A flat span takes depth, the depth sits where the bend is, a pier stands on the line of the weight, and a pile of material covers a dent.

Drag the cyan tip. Drag empty space to look around. Try. A miss draws what is left, in sand, and keeps the lesson back. The next room stays shut until this one is done.

## The count

The last eight rooms quote the ShellBench base case. The marks live in `src/rooms.js` and are copied from `results/verdicts_summary.csv` in that study.

The median shell floor sits 14.3% below the slab floor. The whole building falls by a median of 5.66%. In 32 of 33 buildings the shell floor lowers whole-building carbon. 5.7% is that median to one decimal place.

A life-cycle total is not in these rooms. The count is A1-A3 material per square metre of floor, at screening level, on one code-checked slab per building. It is not a seismic-safety claim.

## Check

The pass and the picture share `src/balance.js`. Up is +y.

```bash
node --test
python scripts/make_readme_boards.py
```

`node --test` checks the rooms, the count marks, and that the board still quotes them. The tests run on every push.

## Run it

No build step. three.js and Geist are vendored in `vendor/`.

```bash
python -m http.server 8080
```

Open the printed address for the Academy. The lesson is `studio.html`. Any other static server works the same way.

## Citation

See [`CITATION.cff`](CITATION.cff). Syed Nafiz Reja Hasib, ORCID [0009-0002-7162-7890](https://orcid.org/0009-0002-7162-7890).

Code is MIT. The lesson text in `src/rooms.js` is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). three.js and Geist keep their own licences in `vendor/`.
