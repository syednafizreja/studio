![The last room quotes a whole-building cut of 5.66 percent. The floor cut is 14.3 percent, and 32 of 33 buildings are lighter.](assets/readme_board.svg)

# Computational Engineering Academy

An open-source programme in computational design, mechanics, and sustainable engineering. The work runs from a first force to the judgement a research defence asks for.

[The Academy homepage](https://syednafizreja.github.io/studio/) is the front door. It states the method, the twelve paths, the tool families, Studio, the source studies, and the defence. Studio is open, and so is the first taught course, [Engineering Mathematics and Computational Foundations](https://syednafizreja.github.io/studio/courses/01-engineering-foundations/). The other eleven paths are planned. The Studio lesson is at [`studio.html`](https://syednafizreja.github.io/studio/studio.html#/push). A room address on the root, such as `#/push`, opens the same lesson.

The figure above is only the last chapter. The school starts at the first room.

[![test](https://github.com/syednafizreja/studio/actions/workflows/test.yml/badge.svg)](https://github.com/syednafizreja/studio/actions/workflows/test.yml)

[Academy](https://syednafizreja.github.io/studio/) | [Open Studio](https://syednafizreja.github.io/studio/studio.html#/push) | [Paths](#the-twelve-paths) | [The count](#the-count) | [Check](#check) | [ShellBench](https://github.com/syednafizreja/ShellBench) | [Portfolio](https://syednafizreja.github.io/)

## Studio

Studio is the laboratory that is open. It is a lesson for someone starting from nothing. Five chapters, eight rooms each.

Drag the cyan tip. Drag empty space to look around. Try. A miss draws what is left, in sand, and keeps the lesson back. The next room stays shut until this one is done. Progress stays in this browser. It is not a grade.

**Arrows.** Eight rooms. Hold a point by answering its pushes. At the end one arrow can hold a joint. Up is the upward arrow.

**Members.** Eight rooms. A rope, a stick, the ground, a roller, and a pin.

**Shape.** Eight rooms. A cable sags, the weight sits off centre, the curve turns over into an arch, and a grid does the same.

**Thickness.** Eight rooms. A flat span takes depth, the depth sits where the bend is, a pier stands on the line of the weight, and a pile of material covers a dent.

**Count.** Eight rooms. How to read one published result. These rooms do not yet teach the diagrid study, the ribs study, or ShellForm.

## The method

Understand the physics. Derive the mathematics. Implement the model. Use the engineering tools. Verify the results. Interpret the research. Defend the decisions.

Studio is the first step, as a picture you can move. The later steps are planned. They are not courses on this site. Clearing a room is a record in this browser. It is not a grade, a certificate, or research-grade practice. The Academy does not offer admission to a degree, and it does not offer publication.

## The twelve paths

Available now means a learner can begin that path today. No pathway is in development. Planned means the path is named and no module is open.

1. Engineering and mathematical foundations. Available now. Studio is the foundation laboratory. The taught course is Engineering Mathematics and Computational Foundations: units, vectors, a cable joint, and a first Python program. The other eleven paths stay planned.
2. Programming and scientific computing. Planned.
3. Computational geometry and parametric design. Planned.
4. Structural mechanics and numerical methods. Planned. Studio already shows shape and depth as pictures. A beam, a frame, and a numerical method are not open as a course.
5. Finite element methods. Planned.
6. Computational materials. Planned.
7. Seismic engineering. Planned.
8. Optimisation and uncertainty. Planned.
9. Sustainable engineering and carbon assessment. Planned. Studio's last chapter reads one stored count. That reading is not this course.
10. Research software and reproducibility. Planned. This site is an example of that habit. It is not a course.
11. Scientific research and publication. Planned. Publication is not offered here.
12. Advanced research specialisations. Planned. None of these specialisations is open.

The homepage names the tool families of the wider programme and of the source studies. JavaScript and three.js are what Studio uses today. This repository also uses Git, GitHub, and GitHub Actions. A name in that list is not a course, and it is not a claim that a learner has mastered the tool.

Further laboratories are named on the homepage: beams and frames, geometry, meshes, finite elements, shell stability, seismic response, constitutive behaviour, and optimisation. No room is open for any of them.

## The count

The last eight rooms quote the ShellBench base case. The marks live in `src/rooms.js` and are copied from `results/verdicts_summary.csv` in that study.

The median shell floor sits 14.3% below the slab floor. The whole building falls by a median of 5.66%. In 32 of 33 buildings the shell floor lowers whole-building carbon. 5.7% is that median to one decimal place.

A life-cycle total is not in these rooms. The count is A1-A3 material per square metre of floor, at screening level, on one code-checked slab per building. It is not a seismic-safety claim.

The homepage names the other source studies and links their repositories. It does not restate a result this lesson does not already quote. A drafted Academy dossier is teaching notes. It is not a page on the site.

## Check

The pass and the picture share `src/balance.js`. Up is +y.

```bash
node --test
python scripts/make_readme_boards.py
```

`node --test` checks the rooms, the homepage, the count marks, and that the board still quotes them. The tests run on every push.

## Run it

No build step. three.js and Geist are vendored in `vendor/`.

```bash
python -m http.server 8080
```

Open the printed address for the Academy. The lesson is `studio.html`. Any other static server works the same way.

## Citation

See [`CITATION.cff`](CITATION.cff), version 0.5.0. Syed Nafiz Reja Hasib, ORCID [0009-0002-7162-7890](https://orcid.org/0009-0002-7162-7890). The citation names the laboratory software, Studio.

Code is [MIT](LICENSE). The lesson text in `src/rooms.js`, and the educational prose on the homepage, are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). three.js and Geist keep their own licences in `vendor/`.

A correction is an issue or a pull request that names the file and the sentence. Research repositories stay in their own licences. Teaching a study does not copy its history into Studio.
