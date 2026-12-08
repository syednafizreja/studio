"""Write the Course 12 pages. Running this file does not start a solver."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lesson_bodies import bodies  # noqa: E402
from viva_bank import QUESTIONS  # noqa: E402

LESSONS = [
    ("00", "00-what.html", "What is engineering optimisation?", "labs/design.html", "Design-space explorer"),
    ("01", "01-variables.html", "Design variables, objectives, and constraints", "labs/feasible.html", "Feasible-region visualiser"),
    ("02", "02-scaling.html", "Design spaces, units, and scaling", "labs/design.html", "Design-space explorer"),
    ("03", "03-single.html", "Single-variable optimisation", "labs/gradient.html", "Gradient and line-search laboratory"),
    ("04", "04-derivatives.html", "Numerical derivatives and sensitivity", "labs/sensitivity.html", "Sensitivity analysis explorer"),
    ("05", "05-gradient.html", "Gradient-based optimisation", "labs/gradient.html", "Gradient and line-search laboratory"),
    ("06", "06-kkt.html", "Constrained optimisation and KKT conditions", "labs/feasible.html", "Feasible-region visualiser"),
    ("07", "07-experiments.html", "Design of experiments", "labs/sampling.html", "Design-of-experiments sampling explorer"),
    ("08", "08-sensitivity.html", "Sensitivity analysis", "labs/sensitivity.html", "Sensitivity analysis explorer"),
    ("09", "09-uncertainty.html", "Engineering uncertainty", "labs/monte-carlo.html", "Monte Carlo uncertainty propagation"),
    ("10", "10-monte-carlo.html", "Monte Carlo simulation and uncertainty propagation", "labs/monte-carlo.html", "Monte Carlo uncertainty propagation"),
    ("11", "11-surrogates.html", "Why surrogate models are needed", "labs/gaussian.html", "Gaussian-process prediction and uncertainty"),
    ("12", "12-gaussian.html", "Gaussian-process regression", "labs/gaussian.html", "Gaussian-process prediction and uncertainty"),
    ("13", "13-validation.html", "Surrogate validation and data leakage", "labs/grouped.html", "Random versus grouped cross-validation"),
    ("14", "14-acquisition.html", "Acquisition functions and active learning", "labs/acquisition.html", "Upper-confidence-bound explorer"),
    ("15", "15-pareto.html", "Multi-objective optimisation", "labs/pareto.html", "Pareto-front visualiser"),
    ("16", "16-nsga.html", "NSGA-II", "labs/nsga.html", "NSGA-II population and seed comparison"),
    ("17", "17-reliability.html", "Robust optimisation and reliability constraints", "labs/reliability.html", "Robust and chance-constrained design explorer"),
    ("18", "18-carbon.html", "Optimisation with embodied carbon", "labs/carbon.html", "Carbon-versus-response case"),
    ("19", "19-diagrid.html", "Reading a real surrogate-assisted seismic optimisation study", "labs/coverage.html", "Prediction error and empirical coverage"),
    ("20", "20-project.html", "Integrated project", "labs/nsga.html", "NSGA-II population and seed comparison"),
]

LABS = [
    ("design.html", "design", "Design-space explorer",
     "Move breadth and depth. The readout is the classroom beam, not a code check.",
     '<label>Breadth, in metres <input id="breadth" type="range" min="0.08" max="0.24" value="0.12" step="0.01"></label><label>Depth, in metres <input id="depth" type="range" min="0.16" max="0.55" value="0.3" step="0.01"></label>',
     "Carbon is A1-A3 steel for one 6 m beam at 1.55 kgCO2e/kg. Stress and deflection use the Euler-Bernoulli formulae. The page does not run Python."),
    ("feasible.html", "feasible", "Feasible-region visualiser",
     "The rectangle is the design box. The marker is feasible only when both classroom limits hold.",
     '<label>Breadth, in metres <input id="breadth" type="range" min="0.08" max="0.24" value="0.12" step="0.01"></label><label>Depth, in metres <input id="depth" type="range" min="0.16" max="0.55" value="0.3" step="0.01"></label>',
     "The stress limit is 120 MPa and the deflection limit is L/250, which is 24 mm. Neither number is a code allowable."),
    ("gradient.html", "gradient", "Gradient and line-search laboratory",
     "One step on f(x) = (x - 0.4)^2. Sand is the start. Cyan is the next point.",
     '<label>Start <input id="start" type="range" min="-0.2" max="1" value="0.1" step="0.01"></label><label>Step size <input id="rate" type="range" min="0.05" max="1" value="0.2" step="0.05"></label>',
     "From 0.1 with step size 0.2 the next point is 0.22. The minimum of this quadratic is 0.4. This picture is not NSGA-II."),
    ("sampling.html", "sampling", "Design-of-experiments sampling explorer",
     "Grey squares are the four factorial corners. Cyan points are a classroom stratified sample.",
     '<label>Sample count <input id="count" type="range" min="4" max="16" value="8" step="1"></label>',
     "The page uses a classroom stratified generator. The Python Latin hypercube uses SciPy. This page does not run SciPy."),
    ("sensitivity.html", "sensitivity", "Sensitivity analysis explorer",
     "Local central differences of bending stress with respect to breadth and depth.",
     '<label>Breadth, in metres <input id="breadth" type="range" min="0.08" max="0.24" value="0.12" step="0.01"></label><label>Depth, in metres <input id="depth" type="range" min="0.16" max="0.55" value="0.3" step="0.01"></label>',
     "The bars are absolute slopes in MPa per metre. A local slope is not a variance-based global index."),
    ("monte-carlo.html", "monte-carlo", "Monte Carlo uncertainty propagation",
     "Live load is drawn from a uniform box. The section stays at the reference size.",
     '<label>Samples <input id="samples" type="range" min="8" max="256" value="64" step="8"></label>',
     "Seed 7 and the same linear congruential generator as the Python check. The box is an assumption, not site data."),
    ("gaussian.html", "gaussian", "Gaussian-process prediction and uncertainty",
     "A one-dimensional squared-exponential teaching process on depth, at breadth 0.12 m.",
     '<label>Query depth, in metres <input id="query" type="range" min="0.08" max="0.56" value="0.36" step="0.01"></label>',
     "Training depths run from 0.16 m to 0.48 m. The sand band is mean plus and minus 1.96 standard deviations. It is not a calibrated 95 percent interval. This page does not run scikit-learn."),
    ("grouped.html", "grouped", "Random versus grouped cross-validation",
     "Four groups of related designs. Change which group is held out.",
     '<label>Held-out group <input id="holdout" type="range" min="0" max="3" value="3" step="1"></label>',
     "Holding out group 3 is the classroom check. The grouped bar is clipped on the picture. The readout keeps the real R2. This table is not the beam Gaussian process."),
    ("coverage.html", "coverage", "Prediction error and empirical coverage",
     "Twenty hand-specified prediction rows. Change kappa and recount coverage and false-safe calls.",
     '<label>kappa <input id="kappa" type="range" min="0.5" max="3" value="1.96" step="0.01"></label>',
     "At kappa 1.96 the classroom table does not support a 95 percent claim. A count of zero false-safe rows would still not be zero risk."),
    ("acquisition.html", "acquisition", "Upper-confidence-bound explorer",
     "For a harmful stress, the screen looks at mean + kappa times the standard deviation.",
     '<label>kappa <input id="kappa" type="range" min="0" max="3" value="1.96" step="0.01"></label><label>Mean stress, in MPa <input id="mean" type="range" min="50" max="180" value="110" step="1"></label><label>Std, in MPa <input id="std" type="range" min="0.5" max="40" value="8" step="0.5"></label>',
     "Raising kappa explores the unsafe side of a harmful response. The same expression is not automatically a calibrated interval."),
    ("pareto.html", "pareto", "Pareto-front visualiser",
     "Nine beam designs. Carbon and stress are both minimised. The ring marks the index you select.",
     '<label>Design index <input id="which" type="range" min="0" max="8" value="0" step="1"></label>',
     "Non-dominated on this grid is not the global Pareto front and not a pymoo result."),
    ("nsga.html", "nsga", "NSGA-II population and seed comparison",
     "The seed control selects a front already stored in project/results.json.",
     '<label>Front index <input id="seed" type="range" min="0" max="2" value="0" step="1"></label>',
     "The page fetches a file. It does not run pymoo. If the file is missing, no front is drawn, and that absence is not a result."),
    ("reliability.html", "reliability", "Robust and chance-constrained design explorer",
     "Compare an estimated exceedance rate with a chosen alpha.",
     '<label>Samples <input id="samples" type="range" min="8" max="256" value="64" step="8"></label><label>alpha <input id="alpha" type="range" min="0.01" max="0.5" value="0.1" step="0.01"></label>',
     "The live-load box is not a code distribution. A small sample can sit under alpha by luck."),
    ("carbon.html", "carbon", "Carbon-versus-response case",
     "At fixed breadth, depth changes carbon and stress by different amounts.",
     '<label>Breadth, in metres <input id="breadth" type="range" min="0.08" max="0.24" value="0.12" step="0.01"></label><label>Depth, in metres <input id="depth" type="range" min="0.16" max="0.55" value="0.3" step="0.01"></label>',
     "The boundary is A1-A3 fossil carbon of the beam steel only. The functional unit is one 6 m beam. This is not a whole-life result."),
]

ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E"

LESSON_VIVA = (0, 4, 5, 7, 9, 11, 13, 15, 17, 18, 20, 22, 23, 26, 28, 30, 32, 34, 36, 38, 44)


def reject(name: str, text: str) -> None:
    if "\u2014" in text or "\u2013" in text:
        raise SystemExit(f"{name} contains a dash")
    for banned in ("Model answer.", "Mathematical justification."):
        if banned in text:
            raise SystemExit(f"{name} contains {banned}")


def write(relative: str, text: str) -> None:
    reject(relative, text)
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def head(title: str, depth: int) -> str:
    src = "../" * (depth + 1) + "src/style.css"
    css = "../css/course.css" if depth == 2 else "css/course.css"
    return f"""<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="dark">
  <link rel="icon" href="{ICON}">
  <link rel="stylesheet" href="{src}">
  <link rel="stylesheet" href="{css}">
</head>
"""


def footer(depth: int) -> str:
    prefix = "../" if depth == 2 else ""
    return f"""  <footer>
    <div class="sheet">
      <a href="{prefix}index.html">Course index</a>
      <a href="{prefix}exercises/RUN.md">How to run the files</a>
      <p>Educational text CC BY 4.0. Code MIT. Syed Nafiz Reja Hasib.</p>
    </div>
  </footer>
"""


def path_nav(current: str) -> str:
    items = []
    for number, filename, title, _lab, _name in LESSONS:
        current_attr = ' aria-current="page"' if number == current else ""
        items.append(f'<li><a href="{filename}" data-id="{number}" title="{title}"{current_attr}>{number}</a></li>')
    return '<nav aria-label="Lessons"><ol class="path">' + "\n".join(items) + "</ol></nav>"


def paras(items: list[str]) -> str:
    return "\n".join(f"<p>{item}</p>" for item in items)


def bullets(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def viva_block(index: int) -> str:
    title, intention, prior, answer, maths, weak, follow, defence = QUESTIONS[LESSON_VIVA[index]]
    return f"""<h2 id="viva">Viva questions</h2>
<details>
        <summary>{title}</summary>
        <p><strong>Examiner's intention.</strong> {intention}</p>
        <p><strong>Prerequisites.</strong> {prior}</p>
        <p><strong>Technically sound model answer.</strong> {answer}</p>
        <p><strong>Mathematical or computational justification.</strong> {maths}</p>
        <p><strong>Common weak answer.</strong> {weak}</p>
        <p><strong>Challenging follow-up.</strong> {follow}</p>
        <p><strong>Expected defence.</strong> {defence}</p>
      </details>
<p>The full bank is <a href="../questions.html">questions.html</a>. Forty-six questions use the same seven parts.</p>"""


def lesson_page(index: int, body: dict) -> str:
    number, filename, title, lab, lab_name = LESSONS[index]
    nxt = LESSONS[index + 1] if index < 20 else None
    next_html = f'<p class="pager"><a href="{nxt[1]}">Next lesson</a></p>' if nxt else '<p class="pager"><a href="../assessment.html">Assessment</a></p>'
    return f"""{head(f"Lesson {number}. {title}", 2)}<body class="course" data-lesson="{number}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 12</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
    {path_nav(number)}
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson {number}</p>
      <h1>{title}</h1>
      <p class="stand">{body["stand"]}</p>
      <p class="callout">This page does not run Python. Checks use the JavaScript twin of <code>python/check_course.py</code>. The page does not run scikit-learn, OpenSees, CalculiX, or pymoo. A mark stored under <code>academy-course-12</code> is not a certificate.</p>
      <ul class="lesson-jump">
        <li><a href="#objectives">Objectives</a></li>
        <li><a href="#intuition">Intuition</a></li>
        <li><a href="#technical">Derivation</a></li>
        <li><a href="#engineering">Engineering</a></li>
        <li><a href="#worked">Worked example</a></li>
        <li><a href="#viva">Viva</a></li>
      </ul>
      <h2 id="objectives">Learning objectives</h2>
      {bullets(body["objectives"])}
      <h2 id="previous">Required previous knowledge</h2>
      {paras(body["previous"])}
      <h2 id="intuition">Intuition</h2>
      {paras(body["intuition"])}
      <h2 id="technical">Mathematical derivation</h2>
      {body["technical"]}
      <h2 id="engineering">Engineering and computational application</h2>
      {paras(body["engineering"])}
      <h2 id="worked">Worked example</h2>
      {paras(body["worked"])}
      <h2 id="python">Python</h2>
      {paras(body["python"])}
      <h2 id="experiment">Interactive experiment</h2>
      <p><a href="../{lab}">{lab_name}</a> computes the same relations in JavaScript. It does not run Python, scikit-learn, OpenSees, CalculiX, or pymoo. Change a number with the keyboard or a pointer. The readout states the unit.</p>
      <h2 id="practice">Practice</h2>
      <ol>{"".join(f"<li>{item}</li>" for item in body["practice"])}</ol>
      <h2 id="verification">Verification check</h2>
      {body["checks"]}
      <h2 id="mistakes">Common mistakes</h2>
      {bullets(body["mistakes"])}
      {viva_block(index)}
      <h2 id="research">Where this skill is used</h2>
      {paras(body["research"])}
      <h2 id="summary">Summary</h2>
      {paras(body["summary"])}
      <h2 id="next">Next</h2>
      <p>{body["next"]}</p>
      <p><button type="button" id="mark-complete">Mark this lesson in this browser</button></p>
      <p>That mark stays in this browser under the key <code>academy-course-12</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>
      {next_html}
    </article>
  </main>
{footer(2)}  <script type="module" src="../js/course.js"></script>
</body>
</html>
"""


def lab_page(filename, slug, title, stand, controls, note) -> str:
    return f"""{head(title, 2)}<body class="course lab wide" data-lab="{slug}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 12</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 12 laboratory</p>
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      <p class="callout">This page does not run Python. The numbers are computed in JavaScript from the same relations as <code>python/check_course.py</code>, except the NSGA-II page, which only reads a stored file. This page does not run OpenSees. It does not run scikit-learn, CalculiX, or pymoo. The picture is SVG. A result here is not a certificate.</p>
      <div class="controls">{controls}</div>
      <svg id="plot" class="svg-lab" viewBox="0 0 640 320" role="img" aria-label="{title}"></svg>
      <pre id="readout" class="step-readout" aria-live="polite"></pre>
      <p>{note}</p>
      <p><a href="../index.html">Back to the course</a></p>
    </article>
  </main>
{footer(2)}  <script type="module" src="../js/labs.js"></script>
</body>
</html>
"""


def index_page() -> str:
    lessons = "\n".join(
        f'        <li><a href="lessons/{filename}">{number}. {title}</a></li>'
        for number, filename, title, _lab, _name in LESSONS
    )
    labs = "\n".join(
        f'        <li><a href="labs/{filename}">{title}</a></li>'
        for filename, _slug, title, _stand, _controls, _note in LABS
    )
    return f"""{head("Engineering Optimisation and Uncertainty Quantification", 1)}<body class="course wide" data-lesson="index">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">Course 12</a>
    <p class="progress" id="progress">Progress stays in this browser. A mark is not a certificate.</p>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 12</p>
      <h1>Engineering Optimisation and Uncertainty Quantification</h1>
      <p class="stand">From design variables and constraints to surrogate-assisted, multi-objective engineering decisions under uncertainty.</p>
      <p class="status" data-state="now">Available now</p>
      <p>This course assumes Courses 01 to 11. The browser pages compute the teaching beam in JavaScript. This page does not run Python, scikit-learn, OpenSees, CalculiX, or pymoo. A script runs only when you execute it. The classroom beam is not the diagrid canopy, and a surrogate prediction is not a solver result.</p>
      <p>Course 12 opens Pathway 08, Optimisation and Uncertainty. The pathway is partly open and is not finished. Pathway 09 is opened in part by Course 13. Pathway 10 is opened in part by Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16 and are not finished. It is not open as a completed optimisation programme, and it is not a completed carbon, reproducibility, publication, or advanced-specialisation programme.</p>
      <h2>How a lesson is organised</h2>
      <p>Intuition, then a derivation with units, then a numerical check. The evidence standard is <a href="verification/EVIDENCE.md">verification/EVIDENCE.md</a>. The matrix is <a href="verification/MATRIX.md">verification/MATRIX.md</a>. The diagrid source map is <a href="verification/SOURCE_MAP.md">verification/SOURCE_MAP.md</a>. A passing check is not experimental validation and not a certificate.</p>
      <h2>Lessons</h2>
      <ol>
{lessons}
      </ol>
      <h2>Laboratories</h2>
      <p>These pages are JavaScript. The page does not run Python, scikit-learn, OpenSees, CalculiX, or pymoo. A drawn curve is not a solver contour.</p>
      <ul>
{labs}
      </ul>
      <h2>Files you can run</h2>
      <ul>
        <li><a href="exercises/RUN.md">How to run the files</a></li>
        <li><a href="ENVIRONMENT.md">Installation notes</a></li>
        <li><a href="requirements.txt">Python requirements</a></li>
        <li><a href="prerequisites.html">Prerequisite map</a></li>
        <li><a href="data/README.md">Classroom data</a></li>
        <li><a href="data/beam_doe.csv">Beam design-of-experiments table</a></li>
        <li><a href="solutions/hand_checks.py">Worked solution checks</a></li>
        <li><a href="notebooks/beam_checks.ipynb">Beam checks</a></li>
        <li><a href="notebooks/surrogate_case.ipynb">Surrogate case</a></li>
        <li><a href="project/run_project.py">Project script</a></li>
        <li><a href="project/REPORT.md">Project report</a></li>
        <li><a href="project/results.json">Project results</a></li>
        <li><a href="project/carbon_stress.png">Carbon and stress plot</a></li>
        <li><a href="questions.html">Oral questions</a></li>
        <li><a href="oral.html">How the oral works</a></li>
        <li><a href="assessment.html">Assessment</a></li>
        <li><a href="applications.html">Research connections</a></li>
        <li><a href="python/SOURCE.md">Source note</a></li>
      </ul>
    </article>
  </main>
{footer(1)}  <script type="module" src="js/course.js"></script>
</body>
</html>
"""


def questions_page() -> str:
    blocks = []
    for index, item in enumerate(QUESTIONS, start=1):
        title, intention, prior, answer, maths, weak, follow, defence = item
        blocks.append(f"""    <article class="question">
      <h2>Question {index}. {title}</h2>
      <p><strong>Examiner's intention.</strong> {intention}</p>
      <p><strong>Prerequisites.</strong> {prior}</p>
      <p><strong>Technically sound model answer.</strong> {answer}</p>
      <p><strong>Mathematical or computational justification.</strong> {maths}</p>
      <p><strong>Common weak answer.</strong> {weak}</p>
      <p><strong>Challenging follow-up.</strong> {follow}</p>
      <p><strong>Expected defence.</strong> {defence}</p>
    </article>""")
    return f"""{head("Course 12 oral questions", 1)}<body class="course wide">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="index.html">Course 12</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Oral question bank</h1>
      <p class="stand">Forty-six questions for a defence of a surrogate-assisted engineering decision. They are not a certificate.</p>
      <p>This page does not run Python. Each question states the examiner's intention, the prerequisites, a technically sound model answer, the mathematical or computational justification, a common weak answer, a follow-up, and the expected defence.</p>
{chr(10).join(blocks)}
    </article>
  </main>
{footer(1)}</body>
</html>
"""


def static_page(title: str, stand: str, inner: str) -> str:
    return f"""{head(title, 1)}<body class="course wide">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="index.html">Course 12</a></header>
  <main id="main">
    <article class="sheet">
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      {inner}
    </article>
  </main>
{footer(1)}</body>
</html>
"""


def applications_page() -> str:
    inner = """
      <p>This page does not run Python. This course does not rerun the research repositories. Completing it is not a claim that a surrogate has been validated. Pathway 08 is partly open and is not finished. Pathway 09 is opened in part by Course 13. Pathway 10 is opened in part by Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16 and are not finished. It is not open as a completed optimisation path.</p>
      <h2>Classroom beam and diagrid canopy</h2>
      <p><strong>Classroom model.</strong> A simply supported rectangular steel beam, span 6 m, live load 40 kN/m plus self-weight. Carbon is A1-A3 fossil steel at 1.55 kgCO2e/kg for that one beam. The functional unit is one beam. Stress uses sigma = M y / I. The reference section is 0.12 m by 0.30 m.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/diagrid-seismic-opt">diagrid-seismic-opt</a> at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113. The expensive model is OpenSeesPy 3.8.0.0, recorded in <code>data/pareto_canopies.json</code>. Members other than the fuse are <code>elasticBeamColumn</code>. The fuse is a <code>corotTruss</code> with SelfCentering or Steel02. That frame is not the standalone <code>niti_update</code> and not a fibre section. The working tree was clean when read. This course does not modify that repository and does not rerun its campaign.</p>
      <h2>Diagrid</h2>
      <p><strong>Classroom model.</strong> The teaching search minimises surrogate means of beam carbon and beam stress. It then re-evaluates candidates on the analytical beam. Population 16, 12 generations, seeds 7, 19, and 42. Those settings are not the research settings.</p>
      <p><strong>Source implementation.</strong> <code>src/diagrid_opt/dataset.py</code> draws 80 Latin-hypercube designs, seed 42, in five variables, and evaluates steel and NiTi fuses with OpenSees. <code>src/diagrid_opt/surrogate_gp.py</code> fits ConstantKernel times Matern(nu=2.5) plus WhiteKernel, with 4-fold GroupKFold by span quartile. <code>data/gp_surrogate.json</code> records fold sizes 20, 20, 20, and 20. <code>src/diagrid_opt/optimize_nsga2.py</code> minimises predicted total carbon intensity and negative span, subject to upper-confidence-bound screens. The stored optimisation meta is NSGA2, population 60, generations 60, seed 42. Certification re-runs OpenSees. The stored certification meta records 8 attempted exact front points and 0 false-safe rejections. That count is not a proof of zero risk. The full source map is <a href="verification/SOURCE_MAP.md">verification/SOURCE_MAP.md</a>.</p>
      <h2>Diaphragm</h2>
      <p><strong>Classroom model.</strong> No diaphragm model is solved in this course.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/diaphragm-rom-seismic">diaphragm-rom-seismic</a> is a different study. This course does not rerun it.</p>
      <h2>ShellBench</h2>
      <p><strong>Classroom model.</strong> No whole-building carbon count is computed here. The beam factor 1.55 kgCO2e/kg is the steel factor used in the diagrid carbon module. The boundary here is one beam.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellBench">ShellBench</a> remains the source of the homepage count. This course does not rerun it.</p>
      <h2>ShellForm</h2>
      <p><strong>Classroom model.</strong> No shell form-finding problem is solved in this course.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellForm">ShellForm</a> is not this optimisation course. This course does not rerun it.</p>
      <h2>Ribs</h2>
      <p><strong>Classroom model.</strong> No rib layout is optimised here.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/stress-line-ribs-shell-buckling">stress-line-ribs-shell-buckling</a> is a shell study. This course does not rerun it.</p>
    """
    return static_page(
        "Research connections",
        "Classroom model and source implementation stay on separate lines.",
        inner,
    )


def prerequisites_page() -> str:
    inner = """
      <p>This page does not run Python. Course 12 uses earlier courses as tools. It does not replace them.</p>
      <ul>
        <li>Courses 01 to 04: units, a derivative, a linear solve, and a residual.</li>
        <li>Course 05: a beam, a bending stress, and a deflection.</li>
        <li>Course 07: what a finite-element result is, and what a hand check is.</li>
        <li>Course 08: an OpenSees model and a CalculiX deck. This course does not require you to run either one.</li>
        <li>Course 09: a dynamic response is not the same object as a static beam formula.</li>
        <li>Course 10: a shell result is not this beam, and a picture of a surface is not an optimum.</li>
        <li>Course 11: a material law is not a frame analysis. The diagrid fuse makes that distinction concrete.</li>
      </ul>
      <p>You can complete the analytical checks without scikit-learn or pymoo. The project script needs both. OpenSees and CalculiX are not required for the classroom beam.</p>
    """
    return static_page("Prerequisites", "What you need before the optimisation lessons, and what you do not need.", inner)


def oral_page() -> str:
    inner = """
      <p>This page does not run Python. The oral is a conversation about a decision you can recompute. It is not a certificate.</p>
      <p>Bring one design. Name the variables and their units, the objectives, and the constraints. Say which number came from the beam formula, which came from a surrogate, and which came from a stored research file. If you quote a Gaussian-process standard deviation, say what it is and what it is not. If you quote a Pareto set, say the seed, the population, and why one seed is not the global front.</p>
      <p>Separate the classroom beam from the diagrid OpenSees model. Separate a training score from a grouped holdout. Separate A1-A3 beam steel from a whole-life building total.</p>
      <p>The question bank is <a href="questions.html">questions.html</a>. Forty-six questions use the same seven parts. A mark under <code>academy-course-12</code> is not a grade.</p>
    """
    return static_page("Oral", "Defend the decision you computed, and name the model you did not run.", inner)


def assessment_page() -> str:
    inner = """
      <p>This page does not run Python. A completed browser record is not a certificate and not a grade.</p>
      <ol>
        <li>Formulate one beam problem: variables, units, two objectives, and two inequality constraints. State the carbon boundary.</li>
        <li>Give one design-of-experiments choice and one validation split, including the number of rows in the holdout.</li>
        <li>Give one uncertainty number and one prediction-error number. Do not treat them as the same thing.</li>
        <li>Give one optimised candidate, the seed and population that produced it, and the beam values that checked it.</li>
        <li>Say what remains unverified. A surrogate is not a structural analysis. Optimisation is not verification. Verification is not validation.</li>
      </ol>
      <h2>Capstone rubric</h2>
      <table>
        <thead><tr><th>Part</th><th>What must be present</th><th>What does not pass</th></tr></thead>
        <tbody>
          <tr><td>Formulation</td><td>Variables, units, objectives, constraints, and a stated carbon boundary.</td><td>A solver name with no decision.</td></tr>
          <tr><td>Data</td><td>A reproducible sample, a seed, and a count.</td><td>An unsourced cloud of points.</td></tr>
          <tr><td>Surrogate</td><td>A model name, a split, and out-of-fold scores kept apart from the fit used for search.</td><td>A training score called validation.</td></tr>
          <tr><td>Uncertainty</td><td>A standard deviation and an empirical coverage or false-safe count, each labelled.</td><td>mu + 1.96 sigma called a guaranteed 95 percent bound.</td></tr>
          <tr><td>Search</td><td>Algorithm, population, generations, seeds, and the software version.</td><td>One picture called the global front.</td></tr>
          <tr><td>Check</td><td>Selected candidates re-evaluated on the original beam formula.</td><td>A surrogate mean accepted as the design stress.</td></tr>
          <tr><td>Defence</td><td>One limitation you would tell a structural engineering professor.</td><td>A claim of mastery or of experimental validation.</td></tr>
        </tbody>
      </table>
      <p>The project script is <a href="project/run_project.py">project/run_project.py</a>. The oral is <a href="oral.html">oral.html</a>.</p>
    """
    return static_page("Assessment", "Five statements, each with a unit, a split, or a limit.", inner)


DOCS = {}


def docs() -> dict[str, str]:
    return {
        "exercises/RUN.md": """# How to run the files

Educational text CC BY 4.0. The scripts are MIT.

The Academy page does not run Python. Run these commands yourself from the course directory.

```
python -I exercises/beam.py
python -I exercises/scaling.py
python -I exercises/gradient.py
python -I exercises/sampling.py
python -I exercises/coverage.py
python -I solutions/hand_checks.py
python -I project/run_project.py
python -m pytest -q
```

Install the packages in `requirements.txt` into the interpreter you call. `python -I` does not read a user site. The scripts insert `python/` on `sys.path`. They do not import the diagrid repository.

`project/run_project.py` fits a scikit-learn Gaussian process and calls pymoo. The browser does not do that. A passing script is a check of the educational beam. It is not a validated structure and not a certificate.
""",
        "ENVIRONMENT.md": """# Installation

Educational text CC BY 4.0.

The pages need a browser. They do not need Python.

The analytical scripts need Python 3.12, NumPy, and SciPy. The GitHub test workflow uses Python 3.12. The project script also needs pandas, Matplotlib, scikit-learn, and pymoo, as in `requirements.txt`. pymoo 0.6.1.5 publishes no Windows wheel for Python 3.15, so a 3.15 interpreter can run the classroom checks and still be unable to run the project. The versions actually imported by a successful project run are written into `project/results.json`. Do not treat a floor in `requirements.txt` as the version that produced a quoted result until that file names it.

The classroom pages do not import those packages. A missing pymoo install means the project did not run. It does not mean a front was invented.

OpenSees and CalculiX are not started by this project. The candidate check is the analytical beam. Course 08 is where a CalculiX beam deck is exercised. A missing solver number here is not a fabricated result.
""",
        "TOLERANCES.md": """# Tolerances

Educational text CC BY 4.0.

| Check | Tolerance | Meaning |
| --- | --- | --- |
| JavaScript snapshot against `python/check_course.py` | 1e-8 + 1e-9 times the larger absolute value | The two implementations of the classroom arithmetic agree. |
| Closed-form stress against M y / I | 1e-9 MPa in the unit test | The bending formula was rearranged, not replaced. |
| Central difference against the analytical depth slope | relative gap below 1e-6 at a step of 1e-4 m | The step is small enough for this smooth beam. It is not a universal step. |
| Objective-gradient cosine | absolute cosine below 0.98 at the reference section | Carbon and stress are not the same direction. |
| Classroom calibration gate | at least 200 samples and coverage within 0.02 of the claim | The 20-row table fails this gate. Passing it would still be a classroom rule, not a proof of calibration. |

These gates were not opened to hide a failed comparison.
""",
        "data/README.md": """# Classroom data

Educational text CC BY 4.0.

`beam_doe.csv` is written by `academy_opt.engineering_case.build_dataset`. It is a SciPy Latin hypercube of 32 sections, seed 12, evaluated with the analytical beam. It is not a measurement and not the diagrid CSV.

The diagrid file `verified_lhs_dataset.csv` has 80 data rows. That count is cited as `dataset_rows` in the classroom snapshot. This course does not copy that CSV and does not rerun it.

Do not replace the teaching table with a private laboratory record.
""",
        "python/SOURCE.md": """# Source note

Educational text CC BY 4.0. The package is MIT.

Read at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113 of diagrid-seismic-opt, branch main. The working tree was clean. Nothing in that repository was modified, and its campaign was not rerun.

Files read for the optimisation pathway include `src/diagrid_opt/dataset.py`, `surrogate_gp.py`, `optimize_nsga2.py`, `solver_opensees.py`, `carbon_lca.py`, `data/gp_surrogate.json`, and `data/pareto_canopies.json`.

The expensive model is an OpenSees elastic-beam frame with a corotational truss fuse. `niti_update` is called from `_constitutive_metadata` inside the optimiser file, as a constitutive tangent and dissipation record. `solver_opensees.py` does not call it. The educational beam does not import `diagrid_opt`.

The trace is `verification/SOURCE_MAP.md`. A claim with no file in that map is not a course result.
""",
        "verification/MATRIX.md": """# Verification matrix

Educational text CC BY 4.0.

| Check | Quantity | Gate | What it does not prove |
| --- | --- | --- | --- |
| Beam identity | closed form against M y / I | 1e-9 MPa | a code check |
| Reference section | snapshot stress, carbon, and deflection | JavaScript twin within 1e-8 + 1e-9 times the magnitude | the diagrid canopy |
| Scaling | breadth 0.12 m maps to 0.25 | exact unit-interval arithmetic | that the optimiser is well scaled |
| Slope | analytical depth slope against a central difference | relative gap below 1e-6 | every step size |
| Quadratic step | one gradient step from 0.1 with rate 0.2 | lands at 0.22 | global optimality |
| KKT example | multiplier for the bound x at least 0 | equals 2 | a structural optimum |
| Leakage table | random R2 against grouped R2, 4 test rows each | grouped score is worse | the beam Gaussian process |
| Coverage table | 20 rows, kappa 1.96 | coverage is not 0.95 and false-safe count is at least 1 | zero risk |
| Outside prediction | GP standard deviation at depth 0.08 m | larger than the inside query at 0.36 m | a calibrated interval |
| Project | unconstrained NSGA-II kept as a comparison, plus constrained NSGA-II with n_ieq_constr 2 | every returned candidate re-evaluated on the beam; infeasible counts recorded; feasible front excludes an infeasible point | a global Pareto front or a code-compliant design |

Tolerances are absolute unless a relative slope gap is named.
""",
        "verification/EVIDENCE.md": """# Evidence

Educational text CC BY 4.0.

Verification in this course means a recomputed classroom number, a residual between two implementations, or a field read from a named research file. Validation would compare the model with measurements it did not generate. No such measurement is in this course.

The browser and `python/check_course.py` share the beam, the linear congruential Monte Carlo, the squared-exponential teaching process, the sibling table, and the 20-row coverage table. Agreement of those numbers checks the twin. It does not run scikit-learn.

The project script is a separate program. Its out-of-fold scores, coverage, and NSGA-II fronts live in `project/results.json` after you run it. A training score is not in that validation block. The search uses a model refit on all design rows. The lesson says so. Objective dominance on beam carbon and beam stress is not classroom feasibility. The unconstrained re-evaluated set may contain an infeasible candidate. The feasible non-dominated set may not.

Diagrid numbers on the source map were read from the named files at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113. They were not recomputed. A zero false-safe count in that artifact is not a proof of zero risk.

A passing pytest file is not a validated design.
""",
        "verification/SOURCE_MAP.md": """# Diagrid source map

Educational text CC BY 4.0.

Checkout inspected: `diagrid-seismic-opt`, branch main, commit 1f648409c1c8fdbcbcff52dff9a0b28097072113. The working tree was clean. This course did not modify it and did not rerun the campaign.

| Question | What the source supports | Where |
| --- | --- | --- |
| Expensive model | OpenSeesPy 3.8.0.0. Frame members use elasticBeamColumn. The fuse is a corotTruss with SelfCentering or Steel02. | `data/pareto_canopies.json` meta.solver; `src/diagrid_opt/solver_opensees.py` |
| Not the fuse | `niti_update` is used in `_constitutive_metadata` for a tangent and dissipation record. The frame builder does not call it. It is not a fibre section. | `src/diagrid_opt/optimize_nsga2.py`; `src/diagrid_opt/solver_opensees.py` |
| Design variables | Span 14 m to 28 m, rise ratio 0.08 to 0.22, divisions in {6, 8, 10, 12}, glulam depth 0.22 m to 0.48 m, NiTi fuse area 60 mm2 to 260 mm2. Branch spread is 0.17 times the span and is not free. | `src/diagrid_opt/dataset.py` `sample_lhs_designs`; `CanopyOptimizationProblem.decode` |
| Training data | 80 Latin-hypercube designs, seed 42, both fuse types. Static equilibrium must be below 1e-4. Seismic demand is 0.40 g, seed 101, and must converge 1800 of 1800 steps. | `src/diagrid_opt/dataset.py` |
| Objectives | Predicted total carbon intensity, mean only, and negative span. | `CanopyOptimizationProblem._evaluate` |
| Constraints | peak UCB at most 2 percent drift, and gravity UCB at most L/250. UCB is mean + 1.96 standard deviations. | same `_evaluate` |
| Gaussian process | ConstantKernel times Matern(nu=2.5) plus WhiteKernel. Features and targets are named in the artifact. | `src/diagrid_opt/surrogate_gp.py`; `data/gp_surrogate.json` |
| Validation | 4-fold GroupKFold by span quartile. Fold sizes 20, 20, 20, 20. Out-of-fold metrics are stored. Exported regressors used by the search are refit on all rows. | `data/gp_surrogate.json` validation.cv and fold_sizes |
| One weak model | NiTi absolute residual drift has a negative out-of-fold R2, -0.1542986705252969. A high carbon R2 does not repair it. Screening uses peak drift and gravity deflection, not residual drift. | `data/pareto_canopies.json` meta.gp_validation_by_case.niti |
| Uncertainty | Predictive standard deviation from the Gaussian process. The artifact key `ucb_95` is the code's label for mean + 1.96 standard deviations. That label is not a calibration proof. | `surrogate_gp.py`; pareto meta.gp_false_safe_rates |
| False-safe count | Pooled held-out count 160, actual unsafe 72, mean false-safe rate 0.05, UCB false-safe rate 0.0. Zero observed UCB false-safe rows is not zero risk. | pareto meta.gp_false_safe_rates |
| Search | NSGA2, population 60, generations 60, seed 42. Crossover and mutation are not recorded in that meta. | pareto meta.optimization |
| Verification of candidates | Exact OpenSees static and seismic checks. Stored certification: 8 attempted exact front points, 0 false-safe rejections, 4 accepted per fuse. | pareto meta.certification |
| Carbon | `assess_lifecycle_carbon` documents A1-A3 plus the specified single-event repair, then divides by shaded area. The optimiser minimises the predicted total intensity, not an A1-A3-only objective and not a whole-life total. Steel factor in that module is 1.55 kgCO2e/kg. | `src/diagrid_opt/carbon_lca.py` |

The course does not paste the eight certified geometries. They were not needed to teach the workflow, and a transcribed coordinate would still not be a rerun.

What the source does not support: a claim that the UCB is a calibrated 95 percent bound; a claim that one NSGA-II seed is the global Pareto front; a claim that the Gaussian process replaces OpenSees; a claim that the NiTi residual model is adequate because other targets score well.
""",
    }


def main() -> None:
    lesson_text = bodies()
    if len(lesson_text) != len(LESSONS):
        raise SystemExit(f"lesson count {len(lesson_text)} != {len(LESSONS)}")
    if len(QUESTIONS) < 45:
        raise SystemExit("viva bank is short")
    for index, body in enumerate(lesson_text):
        write(f"lessons/{LESSONS[index][1]}", lesson_page(index, body))
    for lab in LABS:
        write(f"labs/{lab[0]}", lab_page(*lab))
    write("index.html", index_page())
    write("questions.html", questions_page())
    write("applications.html", applications_page())
    write("prerequisites.html", prerequisites_page())
    write("oral.html", oral_page())
    write("assessment.html", assessment_page())
    for relative, text in docs().items():
        write(relative, text)
    print(f"wrote {len(LESSONS)} lessons, {len(LABS)} labs, {len(QUESTIONS)} questions")


if __name__ == "__main__":
    main()
