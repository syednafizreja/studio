# Courses 03 to 07 test report

Baseline before this branch: 253 passed, 0 failed, Python 3.12.15, pymoo 0.6.2, on the pull request 8 merge.

This branch: `node --test` with the same interpreter, **255 passed, 0 failed, 78.2 s**. The two added tests are in `test/bench-beam.test.js`.

The analytical checks:

- each reaction is 12000 N, and the moment at each simple end is zero;
- midspan moment is 18000 N m;
- midspan deflection matches 5 w L^4 / (384 EI), and the same value from the x-formula;
- elimination of the 2 by 2 reaction system returns those reactions, with a residual norm under 1e-6;
- 8 beam elements are closer to the analytical midspan than 1 element, and the 8-element error is under 1 percent of the analytical value. In the browser the analytical midspan reads 10.125 mm. One element reads 8.100 mm, error 2.025 mm. Two, four, and eight elements read 10.125 mm at that displayed precision;
- deflection at 2.5 kN/m is the 4 kN/m value times 2.5 / 4;
- `python -I courses/07-finite-element-methods/python/bench_beam.py` prints the same reaction, moment, and midspan millimetres, and says it is not a finite-element run.

A screen reader was not installed. Keyboard and the slider endpoints were checked in Edge on the shared panel. That is not a screen-reader pass.

The 253-pass result above is the previous release. This count is only the Courses 03 to 07 branch.
