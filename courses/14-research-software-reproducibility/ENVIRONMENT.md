# Environment

The classroom experiment needs Python 3.11 or later and no third-party numerical library. pytest 8.3 or later runs `tests/test_repro.py`. The GitHub workflow installs that file with the other course requirements and uses Python 3.12.

`requirements.txt` is a minimum specification for pytest. It is not a lockfile. The execution path of `academy_repro` imports none of pytest. The manifest records `third_party_on_execution_path` as `none` and records `academy_repro` as version 0.1.0.

`python -I python/run_cli.py` is the documented entry. Installing the package with `pip install -e python` also exposes the `academy-repro` script, but the lessons and the tests use the isolated entry so a learner can see the path insertion.

The manifest records `sys.version` split to the version token, the Git revision when `git rev-parse HEAD` returns 40 hexadecimal characters, and a boolean for a dirty worktree. It does not record environment variables, the home directory, or the names of dirty files.

A timestamp is stored only under `run.started_utc`, with microseconds. Two runs with the same configuration can share `results.json` and still differ in that field. Do not hash the manifest into the experiment identifier.

No Docker file is shipped. A container would still need the same configuration, seed, and tests. It would not prove the Euler-Bernoulli model.

See `exercises/RUN.md` for the commands and `data/DICTIONARY.md` for the input fields.
