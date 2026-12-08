# Limitations

The classroom beam is linear, elastic, and simply supported. Self-weight and shear deformation are omitted. The second moment is typed in. Nothing in the repository measures a physical beam, so the course cannot claim validation.

The sample of 24 draws is deterministic given the seed. It is not a statement about the distribution of real loads.

The browser laboratories reimplement the arithmetic in JavaScript. They do not execute the package, pytest, Git, Docker, or GitHub Actions. `crypto.subtle` may be missing in an old browser. The hash laboratory then says so, and the Python tests remain the hash check.

`ci/example-test.yml` is not registered as a GitHub workflow. Only `.github/workflows/test.yml` runs on a push.

The dirty flag is the Git status of the source tree before the output files are written. Writing `project/run` does not, by itself, set the flag. A later `git status` can still list that directory, because the generated files are not part of the source revision. A manifest written while the source tree was already dirty records `worktree_dirty: true` and the revision that was current at that moment. Committing afterwards does not edit that manifest. Rebuild `project/run` after the commit if you need a manifest of the committed tree.

The integrator uses 800 panels. Agreement within 1e-6 m is the check. Bitwise equality with `8/525` is not expected and would be a suspicious result.

Pathway 10 is partly open. Pathways 11 and 12 are partly open as Courses 15 and 16 and are not finished. Completing the lessons does not certify a later study and does not make the learner a professional software engineer.
