# Reproducibility checklist

Use this list on the classroom bundle. A tick is a statement about evidence you can point at. It is not a certificate, and it is not physical validation.

## Another person can find the question

- The report states the engineering question in one paragraph.
- Units are named on every input.
- Assumptions that were left out are listed, including self-weight and shear deformation.

## Another person can run it

- The command is `python -I python/run_cli.py --config data/beam.json --outdir project/run`.
- The configuration file is separate from the model functions.
- The Python version and the dependency statement are in `ENVIRONMENT.md`.
- The random seed and the generator name are in the configuration and in the manifest.

## Another person can check the bytes

- `results.json`, `samples.csv`, and `REPORT.md` do not contain the clock.
- `MANIFEST.json` records SHA-256 for the input file and for those three outputs.
- The experiment identifier changes when a scientific input changes.
- A timestamp difference alone does not change the experiment identifier.

## Another person can check the engineering

- Vertical equilibrium residual is tested.
- The closed-form midspan deflection is compared with `Fraction(8, 525)` derived outside the model module.
- The numerical integral of curvature is close to that value and is not bitwise identical to it.
- Doubling the modulus halves the deflection. Doubling the load doubles the moment.
- A passing test is not a claim that a site beam will deflect by 8/525 m.

## Another person can see the limits

- The report says the beam is not a validated structure.
- The manifest says what a hash does not prove.
- Failed configurations exit with status 2 and do not write a fake result.
- Pathway 10 is partly open. Course 14 is published. The path is partly open.
