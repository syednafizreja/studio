/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Public research record. Numbers are copied from the Academy evidence
   register and the project dossiers. This module does not recompute them. */

export const RESEARCH_SCOPE = "The public index is the seven studies on this research page. A hand-calculation frame readme and a plate height-map were inspected separately and are not listed here. Cyclic laboratory records for NiTi were not opened.";

export const THEMES = Object.freeze([
  {
    id: "shells",
    title: "Shells, form, and material carbon",
    text: "Three studies ask what a shell floor or a shell shape changes in a stated numerical model. The carbon figures are material inventories with a named boundary. They are not whole-life assessments.",
    projectIds: ["shellbench", "shellform", "ribs"],
  },
  {
    id: "seismic",
    title: "Seismic structural models",
    text: "Two studies run structural dynamics on building-scale models. One compares diaphragm idealisations in nonlinear time history. The other compares diagrid canopies on synthetic excitation. Neither record includes a shake-table test.",
    projectIds: ["diaphragm", "diagrid"],
  },
  {
    id: "materials",
    title: "Constitutive models and pavement carbon",
    text: "One record is a one-dimensional return map and a fit to synthetic noise. Another is an axisymmetric pavement model whose annual carbon follows a predicted life. The return map is not the diagrid fuse, and the pavement file is not a field measurement.",
    projectIds: ["niti", "pavement"],
  },
]);

export const METHODS = Object.freeze([
  {
    name: "Analytical comparison",
    applied: "The diaphragm study scores closed-form spectral estimates against stored drift errors.",
    taught: "Courses 03 to 05 teach the classroom algebra. They do not score that matrix.",
  },
  {
    name: "Nonlinear time history",
    applied: "OpenSeesPy time history is the diaphragm matrix and the diagrid fuse comparison.",
    taught: "Course 09 teaches a classroom oscillator and a teaching pulse. The page does not run OpenSees.",
  },
  {
    name: "Finite-element shells and frames",
    applied: "CalculiX shell models appear in ShellBench, ShellForm, and the ribs study. The diaphragm audit uses CalculiX S8R beside OpenSeesPy. The diagrid frame uses OpenSees beam-column and truss elements.",
    taught: "Courses 07 and 08 teach educational elements and elementary CalculiX and OpenSeesPy decks. Those decks are not these campaigns.",
  },
  {
    name: "Force density and form-finding",
    applied: "ShellForm and the ribs study both use force density. ShellLab checks a browser force-density step against ShellForm output. The ribs module does not import ShellForm.",
    taught: "Course 10 teaches shell mechanics and an educational network. It is not either repository.",
  },
  {
    name: "Linear buckling and a nonlinear path",
    applied: "The ribs report prints linear buckling factors. Geometric nonlinearity is implemented in that repository. This page does not add a nonlinear factor from an unopened result file. ShellForm sizes some shells by linear buckling, as the readme states.",
    taught: "Course 10 teaches the buckling statement. It does not copy the ribs factors.",
  },
  {
    name: "Parameter study, surrogate, and search",
    applied: "The diagrid study uses a Latin hypercube, a Gaussian-process surrogate, and an NSGA-II search, then re-analyses candidates. The ribs thickness search uses CMA-ES. Those are different searches.",
    taught: "Course 12 teaches a classroom design and a classroom search. The page does not run pymoo, and it does not rerun the diagrid campaign.",
  },
  {
    name: "Uncertainty checks on stored samples",
    applied: "The diagrid surrogate has a grouped cross-validation on stored predictions. The pavement study stores a Monte Carlo sample. The return-map identification stores intervals on synthetic noise.",
    taught: "Course 12 teaches the vocabulary on a classroom beam. A classroom interval is not one of these samples.",
  },
  {
    name: "Material carbon accounting",
    applied: "ShellBench, the diagrid comparison, and the pavement study report A1-A3 or an annualised A1-A3 figure. ShellForm's paired carbon sentence is the repository readme.",
    taught: "Course 13 teaches a synthetic member inventory. It does not rerun these counts.",
  },
  {
    name: "Constitutive return map",
    applied: "A one-dimensional isothermal update and a synthetic identification live in the diagrid repository. The frame does not call that update.",
    taught: "Course 11 teaches an educational reimplementation. It does not rerun the stored fit.",
  },
  {
    name: "Experimental materials testing",
    applied: "No physical coupon, diaphragm, canopy, or pavement measurement was opened for these seven records.",
    taught: "Course laboratories do not become that missing experiment.",
  },
]);

export const STANDARDS = Object.freeze([
  {
    term: "Executed computation",
    text: "A stored journal, table, or JSON file was read. The Academy audit did not rerun CalculiX, OpenSees, the surrogate fit, NSGA-II, or the pavement Monte Carlo.",
  },
  {
    term: "Software verification",
    text: "Several repositories name a test suite. This site did not execute those suites. A passing test, where one is recorded, checks the program against its own gates.",
  },
  {
    term: "Numerical verification",
    text: "A model can be compared with a closed form, a benchmark, or another idealisation. That comparison checks the numerical object that was actually run.",
  },
  {
    term: "Physical validation",
    text: "Agreement with a hand formula or with another mesh is not a laboratory test of a building, a shell, a fuse, or a pavement. None of the seven records establishes that test.",
  },
  {
    term: "Reproducibility",
    text: "The source repositories are public at the audited revisions below. A full campaign needs that project's environment, and some commands rewrite stored results. This site does not offer a one-click rerun.",
  },
  {
    term: "Research interpretation",
    text: "An in-sample score, a synthetic waveform, and a screening inventory answer the question that was computed. They do not, by themselves, answer a design-code or a field question.",
  },
]);

const diaphragmRevision = "32c8121eb29e03bcdcc2e54d5dc1acbf76381911";
const shellbenchRevision = "e3a724f6978201f3c1474574c90f6dd814898170";
const shellformRevision = "063352b3a0a092eb355f2bddf0a0a549a9ccf183";
const shelllabRevision = "1375fb3b4bcef5c38e7c2d82f7d1bb0638e903ca";
const ribsRevision = "d2f850ea59ec9192327b754a081ee97ba751b9d8";
const diagridRevision = "1f648409c1c8fdbcbcff52dff9a0b28097072113";
const pavementRevision = "86d2952cd8eaee9b2f02d19f0b51372ffee5d48c";

export const PROJECTS = Object.freeze([
  {
    id: "diaphragm",
    slug: "diaphragm-rom-seismic",
    number: "01",
    title: "Diaphragm nonlinear seismic verification",
    question: "When a floor acts as a diaphragm, what does a frame model miss, and what does a nonlinear time history still have to show?",
    domain: "Seismic engineering",
    themeId: "seismic",
    classification: "Audited computational study",
    featured: true,
    repo: {
      name: "diaphragm-rom-seismic",
      url: "https://github.com/syednafizreja/diaphragm-rom-seismic",
    },
    revision: diaphragmRevision,
    revisionNote: "Academy evidence register, commit 32c8121. On 4 December 2026 the local checkout HEAD was this commit. The remote was not fetched for this page.",
    motivation: "A rigid-floor assumption removes in-plane deformation from a building model. The study compares that assumption with continuum and reduced diaphragm models under the same records, and it keeps the runs that do not converge.",
    model: [
      "CalculiX S8R diaphragm idealisations set beside OpenSeesPy wall-frame models.",
      "Eleven ESM 3.0, Eurocode 8 site-class B records. Seven archetypes run at 0.25 g, and four of them also run at 0.35 g.",
      "Five model families in the journal: rigid, rom_wlock, rom_xstrut, s8r_uncracked, and s8r_cracked. Each family has 121 rows.",
      "The Timoshenko comparison in reduced.py uses k = 5/6. The module asks the author to confirm that shear factor for a shell diaphragm.",
    ],
    method: [
      "Nonlinear time history, with failures stored as well as successes.",
      "A closed-form error relation scored on stored medians. fit() was not called again for this page, because the dossier says that call overwrites the JSON.",
      "Coupling factors were read from the stored threshold file. They were not recomputed.",
    ],
    results: [
      {
        label: "Converged analyses",
        value: "588 of 605",
        context: "605 scheduled nonlinear time-history rows, 588 with converged true",
        source: "nltha_matrix_journal.csv at the audited commit",
        kind: "Computed and stored",
      },
      {
        label: "Analyses that did not converge",
        value: "17",
        context: "8 at NormDispIncr 1e-5, 7 at NormDispIncr 1e-6, and 2 at a 180 s timeout",
        source: "Same journal",
        kind: "Computed and stored",
      },
      {
        label: "In-sample ductility score",
        value: "0.71535230005656",
        context: "R2 on 44 medians. RMSE 11.423719738844271 percentage points. The readme rounds the score to 0.715.",
        source: "results/error_law_fit.json",
        kind: "Computed and stored",
      },
    ],
    limitations: [
      "The R2 of 0.71535230005656 is an in-sample score on 44 medians. There is no held-out set.",
      "It is not an externally validated predictive model.",
      "No laboratory diaphragm test is cited in the portions the audit read.",
      "An older journal of 577 of 605 is a previous stage of the same keys. It is not the current stored count.",
      "The project is not a reproduction package for the 605 runs.",
    ],
    reproducibility: [
      "Public repository at the audited revision above.",
      "The readme points to python partE_validation/check_suite.py for a check that does not call CalculiX or OpenSees. That command was not run for this page.",
      "Replaying the 605 analyses needs the project environment and the ground-motion files. This site does not do that.",
    ],
    status: "Audited computational study of stored nonlinear analyses. Not a physically tested diaphragm.",
    courses: [
      { href: "courses/08-structural-simulation/index.html", label: "Course 08, elementary CalculiX and OpenSeesPy" },
      { href: "courses/09-structural-dynamics/index.html", label: "Course 09, structural dynamics" },
    ],
  },
  {
    id: "shellbench",
    slug: "shellbench",
    number: "02",
    title: "ShellBench whole-building embodied carbon",
    question: "Against one code-checked slab, how much can a thin-shell floor change whole-building material carbon, and on which boundary?",
    domain: "Shell floors and embodied carbon",
    themeId: "shells",
    classification: "Computational screening study",
    featured: true,
    repo: {
      name: "ShellBench",
      url: "https://github.com/syednafizreja/ShellBench",
    },
    revision: shellbenchRevision,
    revisionNote: "Academy evidence register, commit e3a724f. On 4 December 2026 the local checkout HEAD was this commit. The remote was not fetched for this page.",
    motivation: "A saving measured on the floor alone can shrink once walls, columns, and the rest of the building stay in the sum. The study keeps both scales, on a declared A1-A3 boundary.",
    model: [
      "Generated frames and shell floors. The base comparison is one code-checked conventional slab per building.",
      "A1-A3 in this code is quantity times the factor in data/carbon_factors.csv, summed per square metre of floor. The module does not split A1, A2, and A3.",
      "Concrete and rebar rows name GB/T 51366-2019 Table D.0.1. C40 at 340 kgCO2e/m3 is the mean of C30 at 295 and C50 at 385, labelled a judgement.",
      "The seismic path inspected in the register is an elastic response spectrum, not a nonlinear time history.",
    ],
    method: [
      "Paired building comparisons and preregistered hypotheses.",
      "The Count chapter in Studio reads the stored marks. It does not calculate them.",
      "Pytest is named in the readme as 287 tests. This site did not run them.",
    ],
    results: [
      {
        label: "Whole-building median",
        value: "0.0566346",
        context: "Median S_b on 33 paired buildings, of which 32 are positive. Printed as 5.66 percent, and as 5.7 percent to one decimal place.",
        source: "results/verdicts_summary.csv row base,H1",
        kind: "Computed and stored",
      },
      {
        label: "Floor median",
        value: "0.143377",
        context: "Median S_f, printed as 14.3 percent. Same paired buildings and the same A1-A3 boundary.",
        source: "results/verdicts_summary.csv row base,H1",
        kind: "Computed and stored",
      },
      {
        label: "Range of whole-building S_b",
        value: "-0.00331251 to 0.306756",
        context: "One building rose by about 0.33 percent. The far value is not the headline median.",
        source: "Same base,H1 row",
        kind: "Computed and stored",
      },
      {
        label: "Grade I left out",
        value: "0.0565499",
        context: "Median S_b on 26 buildings. Maximum 0.0963668.",
        source: "results/verdicts_summary.csv row drop_grade_I,H1",
        kind: "Computed and stored",
      },
    ],
    limitations: [
      "The count is an A1-A3 material inventory at screening level. It is not a life-cycle total.",
      "It is not a seismic-safety claim. The inspected seismic path is elastic and spectral.",
      "The readme's hypothesis language is H1 partly supported, H2 not supported, H3 not supported, and H4 partly supported. The dossier also notes that H4 coverage failed its bar.",
      "Three of 36 buildings had no pair. paper/paper1/numbers.md was not opened.",
      "Code-level elastic checks are not a site measurement of carbon.",
    ],
    reproducibility: [
      "Public repository at the audited revision above.",
      "The stored verdict file is the source of the medians on this page.",
      "A full regeneration is a long run in that repository. This site does not start it.",
    ],
    status: "Computational screening study of stored A1-A3 comparisons. Not a complete life-cycle assessment.",
    courses: [
      { href: "courses/13-sustainable-engineering/index.html", label: "Course 13, a separate classroom inventory" },
      { href: "studio.html#/cut", label: "Studio Count chapter, a reading of the stored marks" },
    ],
  },
  {
    id: "shellform",
    slug: "shellform",
    number: "03",
    title: "ShellForm form-finding and shell stability",
    question: "What does a seismic-aware shell shape cost in material, and when is form-finding not yet a stability result?",
    domain: "Shell form-finding",
    themeId: "shells",
    classification: "Computational form-finding study, readme-level on the paired result",
    featured: false,
    repo: {
      name: "ShellForm",
      url: "https://github.com/syednafizreja/ShellForm",
    },
    extraRepos: [
      { name: "ShellLab", url: "https://github.com/syednafizreja/ShellLab" },
    ],
    revision: shellformRevision,
    revisionNote: "ShellForm commit 063352b and ShellLab commit 1375fb3, as recorded in the Academy evidence register. On 4 December 2026 each local checkout HEAD matched that commit. The remotes were not fetched for this page.",
    extraRevision: shelllabRevision,
    motivation: "A shape found for gravity can still need thickness once buckling or a seismic load case is admitted. Adding that load to the form-finding is a different step from proving the built shell.",
    model: [
      "A force-density network, then a sized continuum shell. The readme describes gravity-only and seismic-aware strategies.",
      "Thickness is set by linear buckling for corner supports, or by a 50 mm minimum for edge supports, in that readme. Steel is set by the minimum ratio.",
      "ShellLab is a browser force-density solver for a rectangular plan. Its readme says the lateral load is the shape a seismic case pushes towards, and it is not a seismic check.",
      "No IFC or DXF writer was found in the ShellForm Python searched at this commit. Those exports belong to the ribs study.",
    ],
    method: [
      "Force density, then CalculiX sizing, as the readme describes the workflow.",
      "The paired-carbon sentence below is the repository readme. fe.py and paper/numbers.md were not opened.",
      "A force-density residual below 2.5e-11 N is a readme verification statement. It was not rerun here.",
    ],
    results: [
      {
        label: "Paired cells within 5 percent",
        value: "79 of 84",
        context: "The readme states 168 sized designs and 84 paired cells, and counts a difference below 5 percent as no meaningful difference under its preregistered rule.",
        source: "ShellForm README at the audited commit. Not re-counted from an opened results file for this page.",
        kind: "Stated in the repository readme",
      },
    ],
    limitations: [
      "Form-finding equilibrium is not a sized shell, and a sized shell is not a fabrication test.",
      "The element formulation and paper/numbers.md were not opened. The 79 of 84 sentence stays a readme study-record.",
      "ShellLab's lateral load is not a seismic analysis and not a physical test.",
      "The readme names concept DOI 10.5281/zenodo.24084110. This page did not re-open the deposit.",
    ],
    reproducibility: [
      "Public repositories at the audited revisions above.",
      "ShellLab can run a force-density network in the browser. That check is not the 168-design sizing loop.",
      "This page does not claim a one-click reproduction of the sizing campaign.",
    ],
    status: "Computational form-finding and sizing study. The paired result on this page is the repository's own readme statement.",
    courses: [
      { href: "courses/06-computational-geometry/index.html", label: "Course 06, an educational surface, not this shell" },
      { href: "courses/10-shell-mechanics/index.html", label: "Course 10, shell mechanics. The course does not rerun ShellForm." },
    ],
  },
  {
    id: "ribs",
    slug: "ribs-versus-thickness",
    number: "04",
    title: "Ribs versus optimised thickness",
    question: "At equal volume, do stress-line ribs recover what an optimised thickness provides?",
    domain: "Shell stability",
    themeId: "shells",
    classification: "Closed computational comparison",
    featured: false,
    repo: {
      name: "stress-line-ribs-shell-buckling",
      url: "https://github.com/syednafizreja/stress-line-ribs-shell-buckling",
    },
    revision: ribsRevision,
    revisionNote: "Academy evidence register, commit d2f850e, read from the local checkout P2_ribs_vs_thickness. On 4 December 2026 that checkout HEAD was this commit. The remote was not fetched for this page.",
    motivation: "A drawing of principal-moment lines can look like a stiffener layout. The study fixes the question before the results: at equal concrete volume, how much of an optimised thickness gain do those ribs recover.",
    model: [
      "The dossier describes a 12 m by 12 m form-found shell, rise 2.4 m, pinned on four edges, with self-weight plus 0.20 g sideways.",
      "Force density in this repository is its own module. The audit recorded that it does not import ShellForm. Course 10 records that the module imports ShellBench's form-finding. This page did not re-open the import lines.",
      "Linear buckling uses CalculiX S8R and B32R. A geometric nonlinear step exists as NLGEOM. The report says this CalculiX build ignores *STATIC, RIKS.",
      "IFC4 and DXF writers are in this study. They were not found in ShellForm.",
    ],
    method: [
      "The hypothesis was written before the results. The report says it is not supported.",
      "CMA-ES searches the thickness field. That search was not rerun.",
      "This page quotes the printed linear headlines only. Nonlinear result files were not reopened for a new number.",
    ],
    results: [
      {
        label: "Orthogonal grid against the uniform shell",
        value: "+16.05 percent",
        context: "Printed linear buckling headline, layout B.",
        source: "report/report.md at the audited commit",
        kind: "Stated in the project report",
      },
      {
        label: "Optimised thickness against the uniform shell",
        value: "+25.74 percent",
        context: "Printed linear buckling headline, layout E.",
        source: "report/report.md at the audited commit",
        kind: "Stated in the project report",
      },
      {
        label: "Stress-line ribs against the uniform shell",
        value: "-31.10 percent",
        context: "Printed linear buckling headline, layout D. The report says this layout recovers none of E's gain over the uniform shell.",
        source: "report/report.md at the audited commit",
        kind: "Stated in the project report",
      },
    ],
    limitations: [
      "The hypothesis is not supported on the printed linear comparison.",
      "A linear factor is not the nonlinear check. This page does not supply a nonlinear factor.",
      "Equal volume is equal carbon only under the factor the report states, with reinforcement excluded. The report asks the author to confirm that factor.",
      "No fabrication test or physical shell is part of the record opened here.",
      "The campaign was not rerun for this page.",
    ],
    reproducibility: [
      "Public repository at the audited revision above.",
      "The report is the source of the three headlines. Reading it is not the same as rerunning CalculiX.",
      "This page does not claim a one-click reproduction.",
    ],
    status: "Closed computational comparison. The printed linear result does not support the rib hypothesis.",
    courses: [
      { href: "courses/10-shell-mechanics/index.html", label: "Course 10, shell mechanics, not this comparison" },
    ],
  },
  {
    id: "diagrid",
    slug: "diagrid-seismic-opt",
    number: "05",
    title: "Diagrid seismic optimisation",
    question: "How should a diagrid canopy be chosen when drift and carbon are both in the decision?",
    domain: "Seismic engineering and structural optimisation",
    themeId: "seismic",
    classification: "Audited computational workflow",
    featured: true,
    repo: {
      name: "diagrid-seismic-opt",
      url: "https://github.com/syednafizreja/diagrid-seismic-opt",
    },
    revision: diagridRevision,
    revisionNote: "Academy evidence register, commit 1f64840. On 4 December 2026 the local checkout HEAD was this commit. The remote was not fetched for this page.",
    motivation: "A fuse that recentres can raise peak drift and upfront carbon at the same time. The study keeps those outcomes separate, on one synthetic excitation, and then asks which surrogate proposals survive a re-analysis.",
    model: [
      "Eighty paired canopy geometries. The structural fuse is OpenSees SelfCentering for the NiTi case and Steel02 for the steel case.",
      "Course 12's source note, from this same commit, records the other members as elasticBeamColumn and the fuse as a corotTruss. The frame is not a fibre section.",
      "The frame does not call niti_update. That return map is a separate record.",
      "Motions are synthetic, seeds 101, 202, and 303. The published comparison table is seed 101 at 0.40 g.",
    ],
    method: [
      "Nonlinear analyses of the two fuse alternatives, a Gaussian-process surrogate, and an NSGA-II search. The search was not rerun.",
      "Candidates are re-analysed. A point on the surrogate front is not, by that fact, a certified design.",
      "Grouped cross-validation was read from stored out-of-fold vectors. The surrogate was not refit for this page.",
    ],
    results: [
      {
        label: "Design cases",
        value: "80",
        context: "Paired canopies in the verified Latin-hypercube table.",
        source: "data/verified_lhs_dataset.csv, recounted without writing a file",
        kind: "Computed and stored",
      },
      {
        label: "Fuse analyses in the grouped check",
        value: "160",
        context: "80 steel and 80 NiTi peak-drift rows in the stored grouped cross-validation.",
        source: "data/gp_surrogate.json validation object",
        kind: "Computed and stored",
      },
      {
        label: "Mean absolute residual drift",
        value: "0.0659 percent to 0.0175 percent",
        context: "Steel to NiTi. Lower on 66 of 80. Printed from the CSV means.",
        source: "data/verified_lhs_dataset.csv",
        kind: "Computed and stored",
      },
      {
        label: "Mean peak roof drift",
        value: "1.788 percent to 3.397 percent",
        context: "Steel to NiTi. Higher on 80 of 80. Seed 101 at 0.40 g is the published table.",
        source: "data/verified_lhs_dataset.csv",
        kind: "Computed and stored",
      },
      {
        label: "Mean A1-A3 difference",
        value: "620.9 kgCO2e",
        context: "NiTi minus steel, higher on 80 of 80. The recounted difference of means is 620.896 kgCO2e.",
        source: "data/verified_lhs_dataset.csv",
        kind: "Computed and stored",
      },
      {
        label: "Peak-drift interval coverage",
        value: "142 of 160",
        context: "Stored rows inside the mean plus or minus 1.96 standard deviations. Steel 68 of 80, NiTi 74 of 80. Not a calibrated 95 percent probability.",
        source: "data/gp_surrogate.json",
        kind: "Computed and stored",
      },
      {
        label: "Re-analysed candidates",
        value: "8 accepted, 0 rejected",
        context: "Population 60, 60 generations, seed 42. The search evaluation count is not stored.",
        source: "data/pareto_canopies.json meta",
        kind: "Computed and stored",
      },
    ],
    limitations: [
      "No physical shake-table validation is established by this numerical campaign.",
      "The excitation is synthetic. It is not a recorded ground-motion suite.",
      "The NiTi residual grouped-CV R2 is -0.154299. The mean of the data beats that residual model.",
      "The 95 percent bound was false-safe on 0 of 160 stored rows, and the mean rule on 8 of 160. The bound is not taught as a calibrated probability.",
      "pymoo 0.6.2 was read in the project environment and is not stamped in the Pareto JSON.",
      "The 620.9 kgCO2e figure is an A1-A3 mean difference, not a whole-life result.",
      "Elastic diagrid members and a flag-shaped fuse are modelling choices. They are not a laboratory canopy.",
    ],
    reproducibility: [
      "Public repository at the audited revision above.",
      "Re-running NSGA-II rewrites pareto_canopies.json. The audit did not do that.",
      "OpenSeesPy, PyTorch, and the project environment are required for a full rerun. This site does not provide them.",
    ],
    status: "Audited computational workflow on synthetic excitation. Not a shake-table study, and not a completed publication on this page.",
    courses: [
      { href: "courses/12-engineering-optimisation/lessons/19-diagrid.html", label: "Course 12 lesson that reads this source and does not rerun it" },
      { href: "research/niti-constitutive/index.html", label: "The separate return-map record", home: true },
    ],
  },
  {
    id: "niti",
    slug: "niti-constitutive",
    number: "06",
    title: "NiTi constitutive modelling",
    question: "What does a one-dimensional isothermal return map claim, and how was it identified?",
    domain: "Constitutive modelling",
    themeId: "materials",
    classification: "Constitutive algorithm and synthetic identification",
    featured: false,
    repo: {
      name: "diagrid-seismic-opt",
      url: "https://github.com/syednafizreja/diagrid-seismic-opt",
    },
    revision: diagridRevision,
    revisionNote: "Same audited commit as the diagrid study, 1f64840. There is no separate public repository for the return map. On 4 December 2026 the local checkout HEAD was this commit.",
    motivation: "A flag-shaped structural element does not answer whether a one-dimensional law dissipates energy or whether its parameters can be recovered from a noisy loop.",
    model: [
      "A one-dimensional isothermal return map. The free-energy statement was read from thermodynamics.py.",
      "niti_update lives in the material modules. optimize_nsga2.py calls it inside constitutive metadata, not as the frame integrator.",
      "The identification uses noise added to the model's own stress. It is not a named laboratory coupon.",
      "Default parameters were read from NiTiParams. Two source files may carry the law. A fork has to check both.",
    ],
    method: [
      "A central-difference tangent check and a discrete dissipation check, read from stored meta. Neither check was rerun.",
      "Parameter identification at 3 percent stress noise, read from the stored identification record.",
      "The diagrid drift table is not evidence for this law. Those drifts come from SelfCentering.",
    ],
    results: [
      {
        label: "Stored tangent relative error",
        value: "1.8504164817172542e-10",
        context: "The readme rounds it to 1.85e-10. The gate cited in the dossier is below 1e-7.",
        source: "data/pareto_canopies.json meta",
        kind: "Computed and stored",
      },
      {
        label: "Stored dissipation minimum",
        value: "-1.700029006457271e-15 MJ/m³",
        context: "Dissipated energy per unit volume. discrete_dissipation subtracts the change in Helmholtz free energy from the trapezoidal stress work. The stored field is minimum_cyclic_dissipation_MPa. The readme rounds it to -1.7e-15 MPa, and the gate is at or above -1e-9 MPa. MPa and MJ/m³ are the same unit for this density. This page did not rerun the check.",
        source: "data/pareto_canopies.json meta.minimum_cyclic_dissipation_MPa",
        kind: "Computed and stored",
      },
      {
        label: "Largest identification point error",
        value: "7.28 percent on eps_L",
        context: "3 percent stress noise added to the model's own stress. Saved intervals miss sigma_Mf, sigma_Af, and eps_L.",
        source: "Identification record cited by the dossier from the same commit",
        kind: "Computed and stored",
      },
    ],
    limitations: [
      "The identification is synthetic. It is not validation against an alloy.",
      "Cyclic durability records were not opened. They are not part of this result.",
      "The structural fuse does not integrate this map.",
      "One dimension, isothermal, no fatigue, and no latent heat, as the dossier states the model.",
      "A Newton residual quoted in an older note was not re-run and is not repeated here.",
    ],
    reproducibility: [
      "The law is in the diagrid repository at the audited revision. There is no second repository to clone.",
      "pytest gates are the project's own checks. They were not run for this page.",
      "Course 11 is an educational reimplementation. Running it does not update this repository.",
    ],
    status: "Constitutive algorithm with a stored numerical check and a synthetic identification. Not a validated material-to-structure workflow.",
    courses: [
      { href: "courses/11-computational-materials/index.html", label: "Course 11, educational reimplementation" },
      { href: "research/diagrid-seismic-opt/index.html", label: "The diagrid frame, which does not call this update", home: true },
    ],
  },
  {
    id: "pavement",
    slug: "pavement-carbon",
    number: "07",
    title: "Pavement mechanics and carbon assessment",
    question: "How does a predicted life become an annualised carbon comparison for one lane?",
    domain: "Pavement mechanics and embodied carbon",
    themeId: "materials",
    classification: "Computational pavement and carbon comparison",
    featured: false,
    repo: {
      name: "nano-wma-pavement-carbon",
      url: "https://github.com/syednafizreja/nano-wma-pavement-carbon",
    },
    revision: pavementRevision,
    revisionNote: "Academy evidence register, commit 86d2952. On 4 December 2026 the local checkout HEAD was this commit. The remote was not fetched for this page.",
    motivation: "Dividing a production inventory by a predicted life can change the ranking even when the plant factor barely moves. The life model is then part of the carbon result.",
    model: [
      "The readme and MODEL.md describe one lane-kilometre and an axisymmetric pavement idealisation.",
      "The finite-element assembly source was not line-read. The stored mesh object says 1,280 elements. That count was not regenerated.",
      "Annualised carbon follows the life the transfer functions predict. A transfer function is not a measurement of that pavement.",
      "No field-performance file was opened.",
    ],
    method: [
      "The headline values were read from results/results.json. The study was not rerun.",
      "A stored Monte Carlo sample, n = 1500, seed 2026, is the uncertainty record used here.",
      "The readme rounds several JSON values. This page quotes the stored JSON and says where the readme rounds.",
    ],
    results: [
      {
        label: "Hot-mix life and year-15 rut",
        value: "15.0 years and 10.0 mm",
        context: "Stored hot-mix fatigue life and rut at 15 years.",
        source: "results/results.json",
        kind: "Computed and stored",
      },
      {
        label: "Nanosilica warm-mix life and year-15 rut",
        value: "19.349 years and 5.607 mm",
        context: "The readme rounds these to 19.3 years and 5.6 mm. Governing life is the same 19.349 years.",
        source: "results/results.json",
        kind: "Computed and stored",
      },
      {
        label: "Annualised A1-A3",
        value: "4.414 t to 3.246 t",
        context: "Per lane-kilometre per year. Stored change 26.47 percent. The readme rounds the pair to 4.41 t and 3.25 t, and the change to 26.5 percent.",
        source: "results/results.json",
        kind: "Computed and stored",
      },
      {
        label: "Monte Carlo change",
        value: "13.88 percent to 42.91 percent",
        context: "n = 1500, seed 2026. Spearman 0.827 on beta_f. The readme rounds the band to 14 to 43 percent.",
        source: "results/results.json",
        kind: "Computed and stored",
      },
      {
        label: "Warm mix without the nano benefit",
        value: "9.709 years",
        context: "Stored governing life of that counterfactual.",
        source: "results/results.json",
        kind: "Computed and stored",
      },
    ],
    limitations: [
      "No field measurement was opened. The lives are model output.",
      "The finite-element assembly was not line-read, so this page does not describe element formulation beyond MODEL.md.",
      "The annualised figures are not a whole-life assessment of a built road.",
      "The repository readme describes a manuscript as under review. This page does not confirm a journal decision.",
    ],
    reproducibility: [
      "Public repository at the audited revision above.",
      "The JSON file is the source of the numbers on this page.",
      "Rebuilding the mesh or the Monte Carlo sample needs that project's environment. This site does not start it.",
    ],
    status: "Computational pavement and annualised-carbon comparison. Not a field study.",
    courses: [
      { href: "courses/13-sustainable-engineering/index.html", label: "Course 13, classroom inventory, not this pavement" },
    ],
  },
]);

export function projectById(id) {
  return PROJECTS.find((project) => project.id === id) || null;
}

export function projectBySlug(slug) {
  return PROJECTS.find((project) => project.slug === slug) || null;
}

export function projectsInTheme(themeId) {
  const theme = THEMES.find((item) => item.id === themeId);
  if (!theme) return [];
  return theme.projectIds.map((id) => projectById(id));
}
