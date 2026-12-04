# Classroom beam: a reproducibility bundle

This report is the human-readable half of the Course 14 experiment. It is a teaching example. It is not a paper, and the beam is not a validated structure.

## 1. Engineering question

For a simply supported span of 8 m carrying 12000 N/m uniformly downward, what is the midspan bending moment, the extreme-fibre bending stress, and the midspan deflection, and how does a small seeded uncertainty in load and modulus move that deflection?

## 2. Mathematical model

Euler-Bernoulli beam theory. The load is constant. Vertical equilibrium gives two reactions of `w L / 2`. With the sagging moment taken positive, the midspan moment is `w L^2 / 8`. The extreme-fibre stress is `M c / I` with `c` equal to half the section depth. Deflection is positive downward, so `EI v'' = -M`. The closed form is `5 w L^4 / (384 EI)`.

An independent fraction calculation, in `solutions/hand_checks.py`, gives a reaction of 48000 N, a moment of 96000 N m, a stress of 72 MPa, and a deflection of `8/525` m. The files store the moment unit as `N_m`.

## 3. Assumptions and units

All inputs are SI, as required by the schema. Self-weight is omitted. Shear deformation is omitted. Slopes are small. The neutral axis is at mid-depth. The second moment is an input of 0.0002 m^4, not a rectangle formula. The modulus is 2.1e11 Pa. Entering 210 is refused, because that number is not in pascals. This is not a design-code check. It is not the Course 12 optimiser, which uses a different span, a different load, and a rectangular section.

## 4. Input configuration

`data/beam.json` holds the span, load, modulus, second moment, depth, seed 14, sample count 24, and the two log-sigmas 0.05 and 0.03. Field limits are in `data/DICTIONARY.md`. The experiment identifier is the SHA-256 of the canonical JSON of those fields. Whitespace in the file changes the file hash only.

## 5. Computational environment

Python 3.11 or later. No third-party library is imported by the experiment. pytest is used only by the test run. The command is `python -I python/run_cli.py --config data/beam.json --outdir project/run`. Details are in `ENVIRONMENT.md`.

## 6. Numerical verification

Equilibrium: the two reactions sum to the total load, and the residual in the classroom case is 0 N. End moments are 0. The closed-form deflection matches `Fraction(8, 525)` to a relative tolerance of 1e-12. A trapezoidal integration of `-M / EI` on 800 panels lies within 1e-6 m of that value and is not bitwise equal to it. Doubling the modulus halves the deflection. Doubling the load doubles the moment. These checks compare the program with statics. They do not compare the program with a measured beam.

## 7. Stochastic sampling

When a seed is set, factors are `exp(sigma * z)` with `z` from a Box-Muller pair driven by the linear congruential generator used in Course 12: multiplier 1664525, increment 1013904223, modulus 2^32. The name in the manifest is `lcg-1664525-box-muller`. The same seed repeats the samples. A different seed changes the first sampled load. A seed does not make the mean a measured property of steel or concrete. Twenty-four draws are a classroom sample, not a converged uncertainty study.

## 8. Provenance record

`MANIFEST.json` records the experiment identifier, the configuration hash, the input-file hash under the file name only, the source revision when Git can provide one, a dirty-worktree boolean with no file names, the Python version, the package version, the entry point, the seed, the sample count, the generator, and the hashes of the three scientific outputs. The clock sits under `run` and is not part of the identifier. The manifest does not store environment variables, tokens, the home directory, or a machine serial number.

A committed copy under `project/run/`, if present, is one execution. Its clock and its `worktree_dirty` flag describe that execution. A later commit does not rewrite them. Rebuild the directory with the command above when you need a fresh record.

## 9. What another researcher must do

Clone the repository. From this course directory, install pytest if the tests are required. Run the command in section 5. Compare `results.json` with a second run. Compare the manifest hashes. Run `python -m pytest -q` and `python -I solutions/hand_checks.py`. Read this report beside the manifest. If the scientific files differ, compare the configuration hash and the source revision before debating the beam theory.

## 10. What is not demonstrated

Physical validation is not demonstrated. No laboratory measurement is in the course. Nonlinear geometry, shear deformation, support settlement, and a finite-element mesh are not demonstrated. A container is discussed in lesson 18 and is not shipped. The example workflow under `ci/example-test.yml` is not the workflow GitHub runs. A passing test suite does not make this a professional software product, and it does not make a later research repository reproducible.

## Citation and licence

Code in this course is MIT. The lesson prose is CC BY 4.0, Syed Nafiz Reja Hasib. This course has no DOI. Do not invent one. A software citation can use the repository address and the commit recorded in the manifest. Archiving options such as Zenodo or Software Heritage are named in lesson 19. This bundle is not a deposit there.

## Licence of the claims

Reproducibility here means that the stated command, configuration, seed, and environment produce the stated files. Numerical verification means the checks in section 6. Validation would require a physical comparison that this course does not contain. A matching hash proves byte identity under SHA-256. It does not prove that the model is the right model.
