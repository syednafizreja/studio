# Sources inspected for Course 10

These repositories were read and were not modified. Their campaigns were not rerun.

## ShellForm

Repository: https://github.com/syednafizreja/ShellForm
Local checkout: C:/Users/ASUS/ShellForm
Commit: 063352b3a0a092eb355f2bddf0a0a549a9ccf183 (063352b)
Working tree at inspection: clean.
Files inspected: src/shellform/formfind.py (educational comparison of the sign of q), src/shellform/fe.py (S8R and buckling step), paper/audit/FACTS.md (sphere check row).
Methods in those files: Schek force density with the project's sign, CalculiX S8R, a *BUCKLE path. The Academy solver does not import this package.
Limitations: strategies.py was not read, so this course does not quote the seismic load vector. Result tables were not recomputed.
Unread: most of tests/, result CSVs, and the sizing driver beyond the FACTS.md summary.

## ShellBench

Repository: https://github.com/syednafizreja/ShellBench
Commit: e3a724f6978201f3c1474574c90f6dd814898170 (e3a724f)
Working tree at inspection: untracked REPO_MAP.txt only.
Files inspected: README, src/shellbench/formfind.py, src/shellbench/shellfe.py, validation/benchmarks.csv.
Methods: plan coordinates fixed, vertical equilibrium, then a rise scale. Scordelis-Lo transcribed from MacNeal and Harder as radius 25, length 50, half-angle 40 degrees, thickness 0.25, E 4.32e8, nu 0, area load 90, target 0.3024. Deep-shell quote 0.3086 is not the target.
Limitations: the journal PDF was not opened. The carbon workflow is not taught here.
Unread: the rest of the carbon pipeline.

## Ribs versus thickness

Repository: https://github.com/syednafizreja/stress-line-ribs-shell-buckling
Local commit inspected: d2f850ea59ec9192327b754a081ee97ba751b9d8 (d2f850e), clean.
File inspected: src/ribshell/form.py. It imports shellbench.formfind. It does not import ShellForm.
This course does not copy the study's factors. report/report.md was not re-read for this page, so headline percentages are not repeated here.

## Not attributed

The diaphragm repository and the diagrid repository were not rev-parsed for this course. Diagrid stability is not described as shell buckling. The diaphragm continuum model is not this vault.
