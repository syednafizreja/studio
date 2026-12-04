# Verification matrix

| Claim | Check |
| --- | --- |
| Both reference members pass the classroom checks | snapshot steel_feasible and rc_feasible are 1 |
| The light section fails and is not preferred | light_feasible is 0 and chosen_is_steel is 1 |
| Module D is outside the reported sum | steel_a_to_c is not steel_if_d_folded |
| Per-kilogram order disagrees with the member order | ranking_reversed is 1 |
| 800 km does not reverse the member order | steel_a_to_c_800km is below rc_a_to_c_800km |
| JavaScript matches Python | node test compares snapshot keys |
| Seeds repeat | test_lca.py calls the correlated draw twice |
| Research factors stay out | used_in_capstone is false on every quote |

Tolerances for the browser checks are the data-tol values on each lesson form. The Python tests use pytest.approx.

A killed or interrupted process is not a pass. Record the command that actually finished.
