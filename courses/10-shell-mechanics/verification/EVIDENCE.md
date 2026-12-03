# Evidence

## Analytical

`python -I python/check_course.py` prints the teaching set. `js/shell.js` computes the same keys. The node test compares them.

The vessel radial displacement 0.0002 m is membrane theory at nu = 0. A short-cylinder CalculiX probe did not recover a clean membrane displacement. It is not evidence.

## CalculiX 2.23 on this machine

Executable banner: CalculiX Version 2.23, built Mon Sep 28 09:17:36 2026. Command: `ccx` plus the job stem. The decks are written by `academy_shell.decks`.

Cantilever S8R, four elements, nu = 0, tip load -10 N: the beam formula is -0.001 m. A preparatory run gave node 18 uz = -1.000057e-03 m. The pytest band is 1 percent. Root vertical reactions sum to +10 N.

The same tip with `*STATIC, NLGEOM` stayed on that linear value. It is recorded so nobody can claim it as a nonlinear shell path.

Scordelis-Lo whole roof, translational supports only, target 0.3024:

- n = 2, free-edge midpoint uz = -0.298019, vertical displacement 0.298019, ratio 0.9855.
- n = 4, uz = -0.303253, vertical displacement 0.303253, ratio 1.0028.

These are one Windows 2.23 record. The test recomputes them when ccx is present and accepts 5 percent. They are verification against a published numerical target. The journal PDF was not opened. 0.3086 is not the target.

## Not evidence

Flat-plate and flat-strip `*BUCKLE` decks, and a Scordelis buckling add-on, did not recover classical loads. The add-on ended with status 3221226356 and printed factors of order 1e9. Those decks are not in `calculix/`. The factors are not capacities.

Ubuntu calculix-ccx in CI may be 2.21. A difference inside the stated band is not a new physical result. A missing executable is a skip.

## Research pins

ShellForm 063352b, ShellBench e3a724f, ribs d2f850e. Not rerun. See SOURCES.md.
