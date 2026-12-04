# Input dictionary

File: `data/beam.json`. Schema: `academy_repro.beam.v1`. Units must be the string `SI`.

| Field | Classroom value | Unit | Gate |
|---|---|---|---|
| span_m | 8 | m | greater than 0 and at most 200 |
| load_N_per_m | 12000 | N/m downward | at most 1e7 |
| elastic_modulus_Pa | 2.1e11 | Pa | 1e9 to 1e12. The number 210 is rejected. |
| second_moment_m4 | 0.0002 | m^4 | at most 10. This is an input, not b d^3 / 12. |
| section_depth_m | 0.3 | m | at most 10. Extreme fibre is half of this depth. |
| seed | 14 | 1 | integer, at least 0 |
| sample_count | 24 | 1 | 1 to 10000 |
| load_log_sigma | 0.05 | 1 | 0 to 1, on the natural log of the factor |
| modulus_log_sigma | 0.03 | 1 | 0 to 1, on the natural log of the factor |

Unknown keys are rejected. The experiment identifier is the SHA-256 of the canonical JSON of these scientific fields. Extra spaces in the file change the file hash and do not change that identifier.

The generator is the shared linear congruential generator `lcg-1664525-box-muller`. It is not `random.Random` and it is not NumPy. The same seed and count produce the same factors in Python and in `js/repro.js`.

Self-weight is omitted. Shear deformation is omitted. Slopes are assumed small. The neutral axis is at mid-depth. This is not a design-code check and not a validated structure. It is not the Course 12 rectangular beam.
