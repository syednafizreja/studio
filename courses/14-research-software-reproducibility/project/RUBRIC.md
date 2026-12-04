# Capstone rubric

Title: Build and Audit a Reproducible Computational Engineering Experiment.

The mark is a teaching record. It is not a certificate and it does not make a later project reproducible. Score each row 0, 1, or 2. A 2 requires the evidence named in the row. A 1 is partial. A 0 is missing or contradicted by the files.

| Criterion | 2 |
|---|---|
| Question | The report states what deflection is being estimated, for which span and load, and says the beam is not a real structure. |
| Model | Reactions, midspan moment, stress, and the downward deflection formula are written with units. The sign convention is stated. |
| Inputs | `data/beam.json` is the only place the classroom numbers live. The model module does not hide a second copy of the load. |
| Environment | Python version, the isolated command, and the statement that no third-party numerical library is on the execution path are written down. |
| Command | The documented command creates the four output files from a clean directory. |
| Tests | At least one test uses an expected value derived outside the implementation, and one test refuses an invalid unit or value. |
| Seed | Two runs with the same seed match. Two runs with different seeds do not match on the first sampled load. |
| Manifest | The manifest has the experiment identifier, input and output hashes, seed, generator, Python version, and a clock kept apart from the scientific files. |
| Privacy | The manifest has no environment variable, token, home directory, or machine identifier. |
| Failure | An invalid configuration is reported with the field name and does not write `results.json`. |
| Separation of claims | The report uses separate sentences for reproducibility, numerical verification, and physical validation, and it refuses the third. |
| Licence and citation | The report names the MIT code licence, the CC BY text, and states that this course has no DOI. |

A total of 24 is the full classroom bundle. A score of 18 or more, with a 2 on the separation of claims, is the intended pass. A green test run with a missing limitation statement does not pass that row.

The oral defence is separate. It is in `questions.html`. A written total does not replace an answer that distinguishes a hash from a proof.
