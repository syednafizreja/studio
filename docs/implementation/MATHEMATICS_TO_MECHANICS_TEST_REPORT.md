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

A screen reader was not installed for that first pass. Keyboard and the slider endpoints were checked in Edge on the shared panel. That is not a screen-reader pass.

The 253-pass result above is the previous release. The 255-pass result is the first commit on this branch. Neither count was rewritten.

## Quality pass

`node --test` again, Python 3.12.15, pymoo 0.6.2: **259 passed, 0 failed, 77.0 s**. The four added tests check the section and the quartic without the element solver, the Hermite matrix and the support residuals, the full-field L2 and curvature errors, and the transfer targets including a revealed answer that does not become mastery.

The relative L2 errors from the solved field are 17.960530%, 1.122533%, 0.070158%, and 0.004385% for 1, 2, 4, and 8 elements. They match 1/(n^4 sqrt(31)). The curvature errors match 1/(n^2 sqrt(6)). A screen reader was still not run.

Edge 159.0.4402.55 loaded all five host lessons at 360, 390, 414, 768, 1024, 1280, 1440, and 1920 px. Each page was driven, not only opened: the station moved with the right arrow from 3.0 m to 3.1 m, the ends read 0.0 m and 6.0 m, Tab landed on Reset position with a solid focus outline, and Enter restored 3.0 m. No page error and no horizontal overflow. The Course 07 picture has two curves. One element shows field error 17.9605% and a recovered moment of 12.000 kN m. Eight elements show nodal error 0.0000 mm, field error 0.004385%, and a recovered moment of 18.188 kN m. At 360 px the element buttons wrap and the curves remain visible. Screenshots from that run are outside the repository, under `C:\Users\ASUS\Research\studio-computational-mechanics\screenshots\`.
