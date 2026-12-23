# NiTi structural mechanics test report

Baseline: `1ff6a5a588d1e957a3179f70a672817c413f56b1`, tree `8f7e46c63b5b850be3a47d7ee64e8afed95e4d89`.

## Constitutive conformance

`niti_conformance state` printed `state_ok 1`. Course 11 pytest passed 29 tests, including C++/Python agreement on elastic, forward, partial unload, cyclic, saturation, and signed paths.

## Python truss

Course 11 `test_brace_truss.py` covers the original diagonal axis, assembled outer products, repeated trials from the committed fraction, a finite-difference free tangent, rollback of a failed step, a 37-station cycle, separate energy ledgers, the stored browser reference, and a wider bay.

Classroom first peak at 120 mm: base shear 31277.761458488865 N, brace strain 0.01917888751101552, brace stress 390.9720182311108 MPa, signed fraction 0.15674311758729587, tangent 1133.6032388663969 MPa. Closed-cycle brace work 3807.172164875569 J. First-peak elastic storage 2.0635981070362033 J.

## OpenSees Tcl

Interpreter: `E:\opensees-niti-src\build\Release\OpenSees.exe`, banner `Version 3.8.0 64-Bit (6e55293513192aa05c7e1205e66a5a1a1ed088c4)`. This is not an OpenSeesPy run.

Classroom worst absolute differences: roof 2.273737e-13 mm, base shear 4.888643e-07 N, stress 1.477929e-12 MPa, strain 4.510281e-17, fraction 6.938894e-16, tangent 0 MPa, force 1.491571e-10 N. The 5000 mm by 3000 mm bay with a 150 mm squared brace also passed.

## Export

Course 12 pytest passed 29 tests. The identified synthetic thresholds remain 379.9999999999356 MPa and 109.99999999999741 MPa. Raising sigma_Ms by 40 MPa raises the peak base shear to 34386.88287583367 N.

## Regression

Python: Course 08 19, Course 09 26, Course 10 18, Course 11 29, Course 12 29, all passed.

`node --test` with Python 3.12.15 passed 263 and failed 0. The previous published count was 259. The four added tests lock the new lesson sentences.

`git diff --check` passed after the generated sample files were restored.

Lesson HTML count remains 264. Laboratory HTML count remains 175.

## Browser

Headless Edge 159.0.4402.72 opened the six edited lessons at 360, 390, 414, 768, 1024, 1280, 1440, and 1920 px. No horizontal overflow and no page error. On lesson 07 the step slider, Next, Reset, and ArrowRight updated the stored reference. A screen reader was not run.

## Limits

No fatigue life, no experimental validation, no three-dimensional law, no geometric nonlinearity, and no claim that the OpenSeesPy wheel loads `NiTiSuperelastic`.
