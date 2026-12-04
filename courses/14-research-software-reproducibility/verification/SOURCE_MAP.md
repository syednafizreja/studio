# Source register

Checked on 4 December 2026 by resolving the DOI. No quotation and no page number is copied here, because the PDF pages were not transcribed into this file. A claim below is the course's reading of the cited work, not a sentence from it.

## Reproducibility

National Academies of Sciences, Engineering, and Medicine. *Reproducibility and Replicability in Science*. 2019. DOI `10.17226/25303`. The DOI resolves to `nationalacademies.org/publications/25303`. This course uses the report's split: reproducibility is obtaining the same result from the same data and the same analysis; replicability is obtaining a consistent result from a new study aimed at the same question. Generalizability is a further claim. The course does not treat those three words as synonyms.

Wilson, G., Aruliah, D. A., Brown, C. T., Chue Hong, N. P., Davis, M., Guy, R. T., Haddock, S. H. D., Huff, K. D., Mitchell, I. M., Plumbley, M. D., Waugh, B., White, E. P., and Wilson, P. Best Practices for Scientific Computing. *PLOS Biology*, 2014. DOI `10.1371/journal.pbio.1001745`. The DOI resolves to the PLOS host. The course takes the practical habits: version control, tests, and a separation between code and parameters. It does not claim that following the paper makes a study valid.

Sandve, G. K., Nekrutenko, A., Taylor, J., and Hovig, E. Ten Simple Rules for Reproducible Computational Research. *PLOS Computational Biology*, 2013. DOI `10.1371/journal.pcbi.1003285`. The DOI resolves to the PLOS host. The course uses the rules as a checklist of habits, including version control, recording seeds, and storing raw data separately from results. A rule in that paper is not a proof about this beam.

Wilkinson, M. D., and others. The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 2016. DOI `10.1038/sdata.2016.18`. The DOI resolves to `nature.com/articles/sdata201618`. FAIR describes findability, accessibility, interoperability, and reuse. A FAIR record can still be the wrong physical model.

The Turing Way. Reproducible research. `https://book.the-turing-way.org/reproducible-research/reproducible-research`. The handbook is a living document. This course cites the chapter by that URL and does not cite a page number. Read the definition section on that site before you quote it.

## Tools

Git. `https://git-scm.com/docs`. The shorter address `https://git-scm.com/doc` redirects there. The laboratory does not run Git.

Python packaging. `https://packaging.python.org/`. A specification such as `pytest>=8.3` is not a lock.

pytest. `https://docs.pytest.org/`. The course uses pytest for the package tests.

Jupyter. `https://docs.jupyter.org/`. A notebook in this course is a narrative over the package. The Academy page does not execute it.

GitHub Actions. `https://docs.github.com/en/actions`. The live workflow is `.github/workflows/test.yml`. `ci/example-test.yml` is a short teaching copy and is not selected by GitHub.

Python venv. `https://docs.python.org/3/library/venv.html`.

SHA-256. FIPS 180-4, the Secure Hash Standard, from NIST. The hash laboratory checks the published digest of the three characters abc when `crypto.subtle` is available. It does not run a separate empty-string vector. A match checks the browser hash function. It does not check the beam.

Citation File Format. `https://citation-file-format.github.io/`. Lesson 19 names `CITATION.cff` as a format. This course does not add a DOI to the Academy citation file.

Docker. `https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/`. Lesson 18 uses that introduction. This course does not ship a Dockerfile. A container image is not a validation.

Hypothesis. `https://hypothesis.readthedocs.io/`. Named as further reading for property-based tests. It is not installed and it is not imported.

## Ideas used without a page citation

Metamorphic testing follows the idea associated with T. Y. Chen and later surveys: a relation between inputs should imply a relation between outputs. This course does not cite a page, because a specific edition was not opened. The relation used here is elementary statics: double the load, double the moment; double the modulus, halve the deflection.

## What this register does not cover

ShellBench, ShellForm, the diaphragm study, the ribs study, the diagrid study, and ShellLab are named on `applications.html` so a learner can see what this course does not rerun. Their results are not inputs to `academy_repro`.
