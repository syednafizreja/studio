"""Write the Course 10 pages. Running this file does not start CalculiX.

project/run_project.py is maintained as the project runner. This generator
checks that the file is present and does not write it. A missing or obsolete
runner stops the generator. It is not replaced by an older snapshot.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_OUT = ROOT
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lesson_bodies import bodies  # noqa: E402
from viva_bank import QUESTIONS  # noqa: E402

LESSONS = [
    ("00", "00-what.html", "What is a structural shell?", "labs/curvature.html", "Curvature and shell geometry"),
    ("01", "01-surfaces.html", "Geometry of curved surfaces", "labs/curvature.html", "Curvature and shell geometry"),
    ("02", "02-forms.html", "Surface differential geometry", "labs/parametric.html", "Parametric shell geometry"),
    ("03", "03-idealisation.html", "Shell geometry and structural behaviour", "labs/thickness.html", "Thickness and bending stiffness"),
    ("04", "04-membrane.html", "Membrane action in shells", "labs/membrane-bending.html", "Membrane and bending"),
    ("05", "05-bending.html", "Bending action and shell deformation", "labs/membrane-bending.html", "Membrane and bending"),
    ("06", "06-material.html", "Material and geometric modelling of shells", "labs/thickness.html", "Thickness and bending stiffness"),
    ("07", "07-form-finding.html", "Equilibrium and form-finding", "labs/funicular.html", "Funicular form"),
    ("08", "08-force-density.html", "Force-density method from first principles", "labs/force-density.html", "Force-density network"),
    ("09", "09-laboratories.html", "Computational form-finding laboratories", "labs/equilibrium.html", "Equilibrium checker"),
    ("10", "10-mesh.html", "From form-found geometry to shell models", "labs/mesh-shell.html", "Mesh and shell model"),
    ("11", "11-elements.html", "Thin-shell finite element foundations", "labs/thickness.html", "Thickness and bending stiffness"),
    ("12", "12-calculix.html", "CalculiX shell modelling", "labs/static.html", "Linear static response"),
    ("13", "13-static.html", "Linear static shell analysis", "labs/static.html", "Linear static response"),
    ("14", "14-eigenvalue.html", "Linear buckling theory", "labs/buckling.html", "Eigenvalue buckling"),
    ("15", "15-shell-buckling.html", "Buckling of shell structures", "labs/buckling.html", "Eigenvalue buckling"),
    ("16", "16-imperfection.html", "Geometric imperfections and imperfection sensitivity", "labs/imperfection.html", "Imperfection sensitivity"),
    ("17", "17-nonlinear.html", "Geometrically nonlinear shell analysis", "labs/nonlinear.html", "Nonlinear equilibrium path"),
    ("18", "18-verification.html", "Verification, validation and mesh convergence", "labs/convergence.html", "Mesh convergence"),
    ("19", "19-project.html", "Integrated research-style shell project", "labs/convergence.html", "Mesh convergence"),
]

LABS = [
    ("curvature.html", "curvature", "Curvature and shell geometry",
     "Signed curvature of the teaching cylinder and sphere. The radius is yours. The surface is parametric.",
     '<label>Radius, in metres <input id="radius" type="range" min="1" max="10" value="4" step="0.1"></label>',
     "At 4 m the cylinder mean curvature is -0.125 per metre. The normal points to the convex side."),
    ("membrane-bending.html", "membrane-bending", "Membrane and bending",
     "D and the edge scale for a radius of 4 m. The bars are log10 of the bending stiffness.",
     '<label>Thickness, in metres <input id="thickness" type="range" min="0.002" max="0.04" value="0.01" step="0.001"></label>',
     "At 0.01 m the edge scale is 0.2 m and D/C is t squared over 12."),
    ("normals.html", "normals", "Surface normals",
     "The teaching cylinder normal at the angle you set.",
     '<label>phi, in radians <input id="phi" type="range" min="-1.2" max="1.2" value="0" step="0.01"></label>',
     "At phi = 0 the unit normal is (0, 0, 1)."),
    ("funicular.html", "funicular", "Funicular form",
     "A three-edge cable with positive force density. A downward load sags.",
     '<label>Free-node vertical load, in newtons <input id="load" type="range" min="-3" max="-0.2" value="-1" step="0.1"></label>',
     "At -1 N the left free node is at z = -0.5 m. Positive q is tension. This is not the ShellForm sign."),
    ("force-density.html", "force-density", "Force-density network",
     "One free node and three ties. The picture is the plan. Read z from the text.",
     '<label>Force density, in newtons per metre <input id="density" type="range" min="0.5" max="4" value="1" step="0.1"></label>',
     "At 1 N/m and a load of -3 N the free node is (1, 2/3, 1) m."),
    ("equilibrium.html", "equilibrium", "Equilibrium checker",
     "The solved tripod, then a shift you add by hand. The residual is in newtons.",
     '<label>Extra z shift, in metres <input id="shift" type="range" min="-0.5" max="0.5" value="0" step="0.01"></label>',
     "A zero shift keeps the residual at zero. Smoothing a network can do what a nonzero shift does."),
    ("parametric.html", "parametric", "Parametric shell geometry",
     "A formula for a cylinder. No force density is solved.",
     '<label>Radius, in metres <input id="radius" type="range" min="1" max="8" value="4" step="0.1"></label><label>phi, in radians <input id="phi" type="range" min="0" max="1.2" value="0.4" step="0.01"></label>',
     "A parametric surface is not a form-found shape."),
    ("mesh-shell.html", "mesh-shell", "Mesh and shell model",
     "A parameter grid. Counts come from the loop. They are not an S8R deck.",
     '<label>Cells along x <input id="nu" type="range" min="1" max="12" value="4" step="1"></label><label>Cells around phi <input id="nv" type="range" min="1" max="12" value="4" step="1"></label>',
     "A 4 by 4 grid has 25 nodes and 16 quads. Gmsh is not required."),
    ("thickness.html", "thickness", "Thickness and bending stiffness",
     "Bending stiffness against thickness. Doubling t multiplies D by eight.",
     '<label>Thickness, in metres <input id="thickness" type="range" min="0.004" max="0.04" value="0.01" step="0.001"></label>',
     "D/C equals t squared over 12 for this isotropic section."),
    ("static.html", "static", "Linear static response",
     "The Euler-Bernoulli tip for a strip of length 2 m and width 0.2 m. Not a CalculiX contour.",
     '<label>Thickness, in metres <input id="thickness" type="range" min="0.01" max="0.05" value="0.02" step="0.005"></label><label>Tip load, in newtons <input id="load" type="range" min="-20" max="-2" value="-10" step="1"></label>',
     "At 0.02 m and -10 N the beam formula gives -0.001 m. The page does not run CalculiX."),
    ("buckling.html", "buckling", "Eigenvalue buckling",
     "The Navier plate load and the Zoelly pressure. Lambda is defined in the lesson.",
     '<label>Thickness, in metres <input id="thickness" type="range" min="0.004" max="0.02" value="0.01" step="0.001"></label>',
     "These closed forms are not CalculiX factors. A factor is not a measured capacity."),
    ("imperfection.html", "imperfection", "Imperfection sensitivity",
     "Sampled peak of a stress-free two-bar arch at the rise you set.",
     '<label>Stress-free rise, in metres <input id="rise" type="range" min="0.1" max="0.3" value="0.2" step="0.005"></label>',
     "The 0.2 m arch peaks higher than the 0.18 m arch. This is not an eigenmode in CalculiX."),
    ("nonlinear.html", "nonlinear", "Nonlinear equilibrium path",
     "Newton corrections on the two-bar arch toward the load you set.",
     '<label>Target load, in newtons <input id="target" type="range" min="200" max="2500" value="1000" step="50"></label>',
     "One step from 0.01 m toward 1000 N is about 988.93 N. Further steps land on 1000 N. This is not a CalculiX shell."),
    ("convergence.html", "convergence", "Mesh convergence",
     "Trapezoidal integration of the cantilever curvature. Not an S8R mesh.",
     '<label>Panels <input id="panels" type="range" min="2" max="64" value="8" step="2"></label>',
     "The beam formula is -0.001 m. The Scordelis solver record is in verification/EVIDENCE.md. This page does not rerun it."),
]

ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E"


def reject(name: str, text: str) -> None:
    if "\u2014" in text or "\u2013" in text:
        raise SystemExit(f"{name} contains a dash")
    for banned in ("Model answer.", "Mathematical justification."):
        if banned in text:
            raise SystemExit(f"{name} contains {banned}")


def write(relative: str, text: str) -> None:
    reject(relative, text)
    path = _OUT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def require_project_runner(root: Path) -> Path:
    """The project runner is a source file. The generator does not emit one."""
    path = root / "project" / "run_project.py"
    if not path.is_file():
        raise SystemExit(
            "project/run_project.py is missing. The page generator does not recreate it. "
            "Restore the maintained project runner, then run the generator again."
        )
    text = path.read_text(encoding="utf-8")
    if "def check_shells(" not in text or "teaching_cable_net" not in text:
        raise SystemExit(
            "project/run_project.py is not the maintained Course 10 runner. "
            "The page generator will not replace it with an older snapshot."
        )
    return path


def head(title: str, depth: int, scheme: str = "light") -> str:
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
  <meta name="color-scheme" content="{scheme}">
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


# One question from the bank for each lesson. The bank is longer than the lesson list.
LESSON_VIVA = (0, 4, 6, 7, 8, 10, 11, 12, 14, 16, 17, 18, 21, 22, 23, 25, 27, 28, 32, 40)


def viva_block(index: int) -> str:
    title, intention, prior, answer, maths, weak, follow, defence = QUESTIONS[index]
    return f"""<h2 id="viva">Viva questions</h2>
<details>
        <summary>{title}</summary>
        <p><strong>Examiner's intention.</strong> {intention}</p>
        <p><strong>Prerequisites.</strong> {prior}</p>
        <p><strong>Technically sound model answer.</strong> {answer}</p>
        <p><strong>Relevant mathematical or software explanation.</strong> {maths}</p>
        <p><strong>Common weak answer.</strong> {weak}</p>
        <p><strong>Challenging follow-up.</strong> {follow}</p>
        <p><strong>Expected defence.</strong> {defence}</p>
      </details>
<p>The full bank is <a href="../questions.html">questions.html</a>. Forty-two questions use the same seven parts.</p>"""


def lesson_page(index: int, body: dict) -> str:
    number, filename, title, lab, lab_name = LESSONS[index]
    nxt = LESSONS[index + 1] if index < 19 else None
    next_html = f'<p class="pager"><a href="{nxt[1]}">Next lesson</a></p>' if nxt else '<p class="pager"><a href="../assessment.html">Assessment</a></p>'
    return f"""{head(f"Lesson {number}. {title}", 2)}<body class="course" data-lesson="{number}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 10</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
    {path_nav(number)}
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson {number}</p>
      <h1>{title}</h1>
      <p class="stand">{body["stand"]}</p>
      <p class="callout">This page does not run Python. Checks use the JavaScript twin of <code>python/check_course.py</code>. The page does not run CalculiX. A mark stored under <code>academy-course-10</code> is not a certificate.</p>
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
      <p><a href="../{lab}">{lab_name}</a> computes the same relations in JavaScript. It does not run Python and it does not run CalculiX. Change a number with the keyboard or a pointer. The readout states the unit.</p>
      <h2 id="practice">Practice</h2>
      <ol>{"".join(f"<li>{item}</li>" for item in body["practice"])}</ol>
      <h2 id="verification">Verification check</h2>
      {body["checks"]}
      <h2 id="mistakes">Common mistakes</h2>
      {bullets(body["mistakes"])}
      {viva_block(LESSON_VIVA[index])}
      <h2 id="research">Where this skill is used</h2>
      {paras(body["research"])}
      <h2 id="summary">Summary</h2>
      {paras(body["summary"])}
      <h2 id="next">Next</h2>
      <p>{body["next"]}</p>
      <p><button type="button" id="mark-complete">Mark this lesson in this browser</button></p>
      <p>That mark stays in this browser under the key <code>academy-course-10</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>
      {next_html}
    </article>
  </main>
{footer(2)}  <script type="module" src="../js/course.js"></script>
</body>
</html>
"""


def lab_page(filename, slug, title, stand, controls, note) -> str:
    control_html = f'<div class="controls">{controls}</div>' if controls else ""
    return f"""{head(title, 2, "dark")}<body class="course lab wide" data-lab="{slug}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 10</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 10 laboratory</p>
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      <p class="callout">This page does not run Python. The numbers are computed in JavaScript from the same relations as <code>python/check_course.py</code>. The page does not run CalculiX. The picture is SVG. A result here is not a certificate.</p>
      {control_html}
      <svg id="plot" class="svg-lab" viewBox="0 0 640 320" role="img" aria-label="{title}"></svg>
      <pre id="readout" class="step-readout"></pre>
      <p>{note}</p>
      <p><a href="../index.html">Back to the course</a></p>
    </article>
  </main>
{footer(2)}  <script type="module" src="../js/labs.js"></script>
</body>
</html>
"""


def index_page() -> str:
    lessons = "\n".join(f'        <li><a href="lessons/{filename}">{number}. {title}</a></li>' for number, filename, title, _lab, _name in LESSONS)
    labs = "\n".join(f'        <li><a href="labs/{filename}">{title}</a></li>' for filename, _slug, title, _stand, _controls, _note in LABS)
    return f"""{head("Shell Mechanics, Form-Finding and Structural Stability", 1)}<body class="course wide" data-lesson="index">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">Course 10</a>
    <p class="progress" id="progress">Progress stays in this browser. A mark is not a certificate.</p>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 10</p>
      <h1>Shell Mechanics, Form-Finding and Structural Stability</h1>
      <p class="stand">From curved geometry and force-density form-finding to finite element shell analysis and buckling.</p>
      <p class="status" data-state="now">Available now</p>
      <p>This course assumes Courses 01 to 09. The browser pages compute the teaching models in JavaScript. This page does not run Python or CalculiX. A script runs only when you execute it. The educational shell is not ShellForm.</p>
      <p>Pathways 03, 04, and 05 are partly open. The published pathway list places this course on pathway 04, with Course 05. The educational force-density network and the educational shell are taught here. They do not replace Courses 05 and 10 on pathway 04. There is no design-code shell check and no reproduction of a research campaign. Pathways 01 and 02 stay open to begin. Pathway 07 is partly open. Pathway 06 is partly open as Course 11. Pathways 08, 09, and 10 are partly open: Course 12, Course 13, and Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16.</p>
      <h2>How a lesson is organised</h2>
      <p>Intuition, then a derivation with units, then a numerical check. The evidence standard is <a href="verification/EVIDENCE.md">verification/EVIDENCE.md</a>. The matrix is <a href="verification/MATRIX.md">verification/MATRIX.md</a>. A passing check is not experimental validation and not a certificate.</p>
      <h2>Lessons</h2>
      <ol>
{lessons}
      </ol>
      <h2>Laboratories</h2>
      <p>These pages are JavaScript. The page does not run Python or CalculiX. A drawn curve is not a solver contour.</p>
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
        <li><a href="calculix/cantilever_s8r.inp">CalculiX decks</a></li>
        <li><a href="solutions/hand_checks.py">Worked solution checks</a></li>
        <li><a href="notebooks/checks.ipynb">Notebooks</a></li>
        <li><a href="project/run_project.py">Project script</a></li>
        <li><a href="questions.html">Oral questions</a></li>
        <li><a href="oral.html">How the oral works</a></li>
        <li><a href="assessment.html">Assessment</a></li>
        <li><a href="applications.html">Research connections</a></li>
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
      <p><strong>Relevant mathematical or software explanation.</strong> {maths}</p>
      <p><strong>Common weak answer.</strong> {weak}</p>
      <p><strong>Challenging follow-up.</strong> {follow}</p>
      <p><strong>Expected defence.</strong> {defence}</p>
    </article>""")
    return f"""{head("Course 10 oral questions", 1)}<body class="course wide">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="index.html">Course 10</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Oral question bank</h1>
      <p class="stand">Forty-two questions for a defence of a small shell model. They are not a certificate.</p>
      <p>This page does not run Python. Each question states the examiner's intention, the prerequisites, a technically sound model answer, the mathematical or software explanation, a common weak answer, a follow-up, and the expected defence.</p>
{chr(10).join(blocks)}
    </article>
  </main>
{footer(1)}  <script type="module" src="js/course.js"></script>
</body>
</html>
"""


def static_page(title: str, stand: str, inner: str) -> str:
    return f"""{head(title, 1)}<body class="course wide">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="index.html">Course 10</a></header>
  <main id="main">
    <article class="sheet">
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      {inner}
    </article>
  </main>
{footer(1)}  <script type="module" src="js/course.js"></script>
</body>
</html>
"""


def applications_page() -> str:
    inner = """
      <p>This page does not run Python. This course does not rerun the research repositories. Completing it is not a claim that ShellForm, ShellBench, or the ribs study has been reproduced. Pathways 03, 04, and 05 are partly open. Pathway 06 is partly open as Course 11. Pathways 08, 09, and 10 are partly open: Course 12, Course 13, and Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16. A design-code shell check is not this course. It is not open as a finished shell-design path.</p>
      <h2>ShellForm</h2>
      <p><strong>Classroom model.</strong> Positive force density is tension. The tripod solves at (1, 2/3, 1) m. The cable sags. S8R checks are the cantilever strip and the Scordelis roof in this course's own decks.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellForm">ShellForm</a> at commit 063352b uses Schek's sign so a compression network stands above the supports. Its sizing loop and its sphere check in paper/audit/FACTS.md are that repository's record. This course does not import the package and does not rerun the campaign. FACTS.md records a complete-sphere *BUCKLE series, R = 5 m, t = 0.10 m and 0.05 m, meshes 384 to 3456 S8R elements, finest-mesh relative errors +0.019645 and +0.013278 against a 3 percent limit. The 384-element mesh at R/t 50 is +0.03547 and fails that limit. Those figures are not Course 10 output.</p>
      <h2>Ribs</h2>
      <p><strong>Classroom model.</strong> The two-bar arch compares a stress-free rise of 0.2 m with a stress-free rise of 0.18 m. That is an equal teaching comparison of two geometries, not an equal-volume shell optimisation.</p>
      <p><strong>Source implementation.</strong> Ribs versus optimised thickness is <a href="https://github.com/syednafizreja/stress-line-ribs-shell-buckling">stress-line-ribs-shell-buckling</a>. The local checkout inspected for this course was d2f850e. <code>src/ribshell/form.py</code> imports ShellBench's form-finding and does not import ShellForm. Equal volume, rib layout, thickness distribution, linear eigenvalue buckling, geometric imperfection, and a nonlinear path are that study's questions. This course does not rerun it and does not copy its factors onto this page.</p>
      <h2>ShellBench</h2>
      <p><strong>Classroom model.</strong> The Scordelis target 0.3024 is taken from validation/benchmarks.csv at commit e3a724f, which cites MacNeal and Harder. The educational mesh is this course's deck.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellBench">ShellBench</a> is a whole-building screening model. Its A1-A3 carbon count is not taught here. This course does not rerun the carbon workflow. The homepage keeps that count in its own scope.</p>
      <h2>Diaphragm</h2>
      <p><strong>Classroom model.</strong> The Diaphragm project is not solved here. No diaphragm spring is in this course. A shell floor and a vault are different idealisations.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/diaphragm-rom-seismic">diaphragm-rom-seismic</a> compares continuum shell floors with frame models. Flexible and rigid diaphragm assumptions belong to that project. This course does not rerun it.</p>
      <h2>Diagrid</h2>
      <p><strong>Classroom model.</strong> Stability in this course is shell buckling and the two-bar arch. No Diagrid member is modelled.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/diagrid-seismic-opt">diagrid-seismic-opt</a> is a lattice stability and dynamics study. This course does not attribute shell elements or shell buckling to that project, and it does not rerun the search.</p>
      <p>It is not open as a reproduction of any of those repositories.</p>
    """
    return static_page("Research connections", "Classroom models and source implementations stay on separate lines.", inner)


def prerequisites_page() -> str:
    inner = """
      <p>This page does not run Python. Course 10 uses earlier courses as tools. It does not replace them.</p>
      <ul>
        <li>Courses 01 to 04: units, vectors, a linear solve, and an eigenvalue.</li>
        <li>Course 05: free-body diagrams, resultants, and beam deflection.</li>
        <li>Course 06: parametric surfaces, normals, and an optional Gmsh rectangle. The Course 06 polynomial shell is not analysed here.</li>
        <li>Course 07: a bar, a beam, and a constant-strain triangle. The triangle is not a shell element.</li>
        <li>Course 08: CalculiX keywords and reaction checks. The flat S4 file there is not a benchmark.</li>
        <li>Course 09: dynamic equilibrium. A vibration eigenvalue is not a buckling eigenvalue.</li>
      </ul>
      <p>Gmsh and CalculiX are optional for the analytical path. The pages do not assume either program is installed.</p>
    """
    return static_page("Prerequisites", "What you need before the shell lessons, and what you do not need.", inner)


def oral_page() -> str:
    inner = """
      <p>This page does not run Python. The oral is a conversation about a model you can recompute. It is not a certificate.</p>
      <p>Bring one geometry. Say whether it is parametric or form-found. Give a residual or say that no network was solved. Give a displacement or a resultant with a unit. If you quote a buckling factor, name the reference load and the convention (K + lambda Kg) phi = 0. If CalculiX did not run, say so.</p>
      <p>The question bank is <a href="questions.html">questions.html</a>. Forty-two questions use the same seven parts. A mark under <code>academy-course-10</code> is not a grade.</p>
    """
    return static_page("Oral", "Defend the model you ran, and name the model you did not run.", inner)


def assessment_page() -> str:
    inner = """
      <p>This page does not run Python. A completed browser record is not a certificate and not a grade.</p>
      <ol>
        <li>State the cylinder curvatures with the normal sign, or the tripod coordinate with the residual.</li>
        <li>State one membrane resultant from equilibrium, or the cantilever tip from the beam formula, and the units.</li>
        <li>State one stability number and its hypothesis: plate N_cr, Zoelly pressure, or the two arch peaks.</li>
        <li>Say what is verification, what was not run, and why the result is not ShellForm.</li>
      </ol>
      <p>The project script is <a href="project/run_project.py">project/run_project.py</a>. The oral is <a href="oral.html">oral.html</a>.</p>
    """
    return static_page("Assessment", "Four statements, each with a unit and a limit.", inner)


def write_support() -> None:
    write("requirements.txt", "pytest>=8.3\n")
    write("ENVIRONMENT.md", """# Environment

Python 3.11 or later runs the analytical checks with the standard library. pytest is the only third-party package the tests import.

CalculiX is optional. The tests skip the solver when `ccx` is not on PATH. Set `CCX` to an executable if the name differs. A conda build may need the DLL directory beside `ccx.exe`. The runner adds that directory, and `Library/mingw-w64/bin` when it sits next to `Library/bin`.

The local record in verification/EVIDENCE.md used CalculiX 2.23, built Mon Sep 28 09:17:36 2026. Ubuntu packages have been 2.21 in this Academy's earlier courses. Do not force every printed digit to match across those builds.

Gmsh is optional. exercises/mesh_inspect.py uses the pure-Python grid when Gmsh does not import. It does not invent a node count.

The browser does not run Python, Gmsh, or CalculiX.
""")
    write("exercises/RUN.md", """# How to run the files

From this course directory:

```
python -I exercises/curvature.py
python -I exercises/network.py
python -I exercises/membrane.py
python -I exercises/stiffness.py
python -I exercises/arch.py
python -I exercises/buckling.py
python -I exercises/mesh_inspect.py
python -I exercises/scordelis_target.py
python -I solutions/hand_checks.py
python -I project/run_project.py
```

`python -I` uses the standard library. The scripts add `python/` to the path themselves.

CalculiX, if it is installed:

```
python -c "from academy_shell.decks import write_decks; write_decks()"
ccx cantilever_s8r
```

Run that command from `calculix/` after the decks exist, or run pytest, which writes the decks and calls the solver when `ccx` is found. A missing program is a skip, not a displacement.

Gmsh is not required. `exercises/cylinder.geo` is a script for a learner who already has Gmsh. The tests do not execute it.

The Academy pages do not run these files.
""")
    write("exercises/cylinder.geo", """// Optional cylinder patch for Gmsh. Units are metres. Not executed by the tests.
lc = 0.5;
Point(1) = {0, 0, 4, lc};
Point(2) = {4, 0, 4, lc};
Line(1) = {1, 2};
Extrude {0, 2, 0} { Line{1}; }
Physical Surface("patch", 1) = {1};
""")
    write("data/README.md", """# Classroom data

`snapshot.json` is the analytical teaching set from `academy_shell.snapshot`. It does not contain CalculiX displacements.

The Scordelis geometry is recorded in verification/SOURCES.md from ShellBench `validation/benchmarks.csv` at e3a724f. The journal PDF was not copied into this course.
""")
    write("verification/SOURCES.md", """# Sources inspected for Course 10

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
""")
    write("verification/MATRIX.md", """# Verification matrix

Analytical rows come from `academy_shell.snapshot`. Solver rows are the local CalculiX 2.23 record in EVIDENCE.md. A skip of ccx is not a row of results.

| Check | Calculation | Reference | Result | Tolerance | Limitation |
| --- | --- | --- | --- | --- | --- |
| Tripod equilibrium | solve_network, q = 1 N/m, load -3 N | (1, 2/3, 1) m | matches to 1e-12 m | residual under 1e-9 N | Educational sign of q. Not ShellForm. |
| Cable equilibrium | three edges, q = 2, 1, 2 N/m | left node (0.5, 0, -0.5) m | residual 0 N | 1e-9 N | Not a shell surface. |
| Cylinder curvature | kappa_2 = -1/R, H = kappa_2/2 | -0.25 and -0.125 per metre | exact | exact | Sign follows the convex normal. |
| Sphere curvature | K = 1/R^2 | 0.0625 per square metre | exact | exact | Outward normal, both principals negative. |
| Edge scale | sqrt(R t) | 0.2 m | exact | exact | A length, not a moment. |
| Stiffness ratio | D/C = t^2/12 | 1e-4/12 square metres | exact | 1e-12 | Isotropic mid-surface. |
| Vessel resultants | N = p R and p R/2 | 2e5 and 1e5 N/m | exact | exact | Closed cylinder, not a short FE model. |
| Radial membrane displacement | strain times R at nu = 0 | 2.0e-4 m | exact | exact | Not a CalculiX displacement. |
| Plate N_cr | 4 pi^2 D / a^2 | about 7.230e5 N/m | snapshot | 1e-2 N/m | Navier mode. Book not re-opened. |
| Zoelly pressure | classical perfect sphere | about 6.052e6 Pa | snapshot | 1e-2 Pa | Not a test, not a CalculiX factor. |
| Arch peaks | 4000 samples | 0.2 m above 0.18 m | snapshot | 1e-3 N | Stress-free at each rise. Not a shell mode. |
| Newton load | 12 corrections to 1000 N | 1000 N | within 1e-6 N | 1e-6 N | One step is about 988.93 N and is not this row. |
| Cantilever tip | beam formula and S8R | -0.001 m | solver within 1 percent | 1 percent | nu = 0 strip. Not a curved shell. |
| Reaction balance | sum of root RF z | +10 N | solver | 1e-4 N | Balance is not a stiffness proof. |
| Scordelis n = 2 and n = 4 | whole-roof S8R | 0.3024 | both within 5 percent, n = 4 closer | 5 percent | Numerical target. Not an experiment. |
| NLGEOM strip | same 10 N | linear tip | within 1e-4 relative | stated in the test | Does not demonstrate geometric nonlinearity. |
| Unidentified plate and strip *BUCKLE | not shipped | classical loads | not recovered | none | Identification failed. Not a capacity. |
| S8R square plate *BUCKLE | generated deck, 8 to 24 divisions, w = 0 on edges, u = 0 on x = 0, v = 0 at one node | plate_ncr about 7.230e5 N/m | CalculiX 2.24 lowest factors about 71.55 to 71.68 | relative error under 0.02 | Perfect-geometry eigenvalue. 24 by 24 is not closer than 16 by 16. Not a collapse load. |
| Normals and aspect | cylinder_patch | crown normal z = 1 | exact | exact | Parameter grid, not S8R. |
| Gmsh | not executed | no invented count | reported absent if missing | n/a | Optional. |

No row is experimental validation.
""")
    write("verification/EVIDENCE.md", """# Evidence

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

## S8R plate on CalculiX 2.24

The project writes a simply supported square plate. w = 0 on every edge, u = 0 on x = 0, and v = 0 at one node. The reference line load inside `*BUCKLE` is 10000 N/m. The deck asks for four factors and the comparison uses the lowest. On `ccx_i4_static` built 15 Nov 2026 the lowest factors were 71.54751, 71.67249, 71.67924, and 71.67884 for 8, 12, 16, and 24 divisions. Relative to `plate_ncr` of 723048 N/m the errors are about -0.01047, -0.00874, -0.00865, and -0.00866. The 24 by 24 mesh is not closer than the 16 by 16 mesh. The centre mode is the first displacement block after the factor heading. This is a perfect-geometry eigenvalue. It is not a collapse load and not an experiment.

## Not evidence

Older flat-plate and flat-strip `*BUCKLE` probes, and a Scordelis buckling add-on, did not recover classical loads. The add-on ended with status 3221226356 and printed factors of order 1e9. Those decks are not in `calculix/`. The factors are not capacities. The S8R plate above is a different deck and does not retire those failures.

Ubuntu calculix-ccx in CI may be 2.21. A difference inside the stated band is not a new physical result. A missing executable is a skip.

## Research pins

ShellForm 063352b, ShellBench e3a724f, ribs d2f850e. Not rerun. See SOURCES.md.
""")
    write("tests/TOLERANCES.md", """# Tolerances

Tripod and cable coordinates: 1e-12 m. Residuals: 1e-9 N.
Curvature identities: exact to 1e-12.
Cantilever tip versus -0.001 m: relative 0.01. Root RF z versus 10 N: absolute 1e-4 N.
Scordelis vertical displacement versus 0.3024: relative 0.05, and the n = 4 error smaller than the n = 2 error.
NLGEOM tip versus the linear tip: relative 1e-4 and absolute 1e-8, and within 1 percent of -0.001 m.
Newton converged load versus 1000 N: absolute 1e-6 N.
Plate and Zoelly closed forms: absolute 1e-2 in their units, against the same function.
Teaching cable net: four free nodes, 33 cables, positive lengths and tensions, residual under 1e-8 N. Boundary z stays 0.
S8R plate buckling: relative error of the critical line load versus plate_ncr under 0.02 on 8, 12, 16, and 24 divisions. The centre mode is transverse. A finer mesh is not required to be closer.

A skipped solver is not a pass of a solver row. pytest skips those tests when ccx is absent. With REQUIRE_SOLVERS=1 a missing solver is a failure.
""")
    geo = ROOT / "exercises" / "cylinder.geo"
    if not geo.exists():
        pass
    write("notebooks/checks.ipynb", json.dumps({
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}},
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": ["The Academy page does not run Python. These cells repeat analytical checks.\n"]},
            {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": [
                "import runpy\n",
                "from pathlib import Path\n",
                "runpy.run_path(str(Path('exercises') / 'curvature.py'))\n",
                "runpy.run_path(str(Path('exercises') / 'network.py'))\n",
                "print('notebook checks finished')\n",
            ]},
        ],
    }, indent=2) + "\n")
    write("notebooks/arch.ipynb", json.dumps({
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}},
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": ["The Academy page does not run Python. The arch peaks are analytical.\n"]},
            {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": [
                "import runpy\n",
                "from pathlib import Path\n",
                "runpy.run_path(str(Path('exercises') / 'arch.py'))\n",
                "runpy.run_path(str(Path('exercises') / 'buckling.py'))\n",
                "print('notebook arch finished')\n",
            ]},
        ],
    }, indent=2) + "\n")


EXERCISES = {
    "exercises/curvature.py": '''"""Cylinder curvatures and the edge scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.geometry import cylinder_curvature, edge_zone_m
curve = cylinder_curvature()
zone = edge_zone_m(4.0, 0.01)
print(f"kappa2 {curve['kappa_2_1_per_m']:.6f}")
print(f"mean {curve['mean_1_per_m']:.6f}")
print(f"edge_m {zone:.6f}")
if abs(curve["mean_1_per_m"] + 0.125) > 1e-12 or abs(zone - 0.2) > 1e-12:
    raise SystemExit("curvature check failed")
''',
    "exercises/network.py": '''"""Tripod and cable equilibrium."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.network import classroom_cable, classroom_tripod
tripod = classroom_tripod()
cable = classroom_cable()
print(f"tripod_z {tripod['z_m']:.6f}")
print(f"tripod_residual {tripod['residual_n']:.3e}")
print(f"cable_z {cable['left_z_m']:.6f}")
print(f"cable_residual {cable['residual_n']:.3e}")
if abs(tripod["z_m"] - 1.0) > 1e-9 or abs(cable["left_z_m"] + 0.5) > 1e-9:
    raise SystemExit("network check failed")
''',
    "exercises/membrane.py": '''"""Closed-cylinder membrane resultants. Not a CalculiX result."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mechanics import cylinder_membrane
vessel = cylinder_membrane()
print(f"hoop {vessel['n_hoop_n_per_m']:.6f}")
print(f"long {vessel['n_long_n_per_m']:.6f}")
print(f"radial {vessel['radial_m']:.6e}")
if abs(vessel["n_hoop_n_per_m"] - 2.0e5) > 1e-6 or abs(vessel["radial_m"] - 2.0e-4) > 1e-12:
    raise SystemExit("membrane check failed")
''',
    "exercises/stiffness.py": '''"""Isotropic C and D."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mechanics import bending_stiffness, membrane_stiffness
d_nm = bending_stiffness()
c_npm = membrane_stiffness()
print(f"D {d_nm:.6f}")
print(f"C {c_npm:.6f}")
print(f"ratio {d_nm / c_npm:.6e}")
if abs(d_nm / c_npm - 1.0e-4 / 12.0) > 1e-12:
    raise SystemExit("stiffness check failed")
''',
    "exercises/arch.py": '''"""Two stress-free arches and one Newton correction."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import snapshot
values = snapshot()
print(f"peak {values['arch_peak_n']:.6f}")
print(f"imperfect {values['arch_imperfect_peak_n']:.6f}")
print(f"first {values['first_newton_load_n']:.6f}")
print(f"converged {values['newton_load_n']:.6f}")
if values["arch_peak_n"] <= values["arch_imperfect_peak_n"]:
    raise SystemExit("arch peak did not fall")
if abs(values["newton_load_n"] - 1000.0) > 1e-6:
    raise SystemExit("newton check failed")
''',
    "exercises/buckling.py": '''"""Plate and sphere closed forms. Not CalculiX factors."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mechanics import plate_ncr, zoelly_pressure
print(f"ncr {plate_ncr():.6f}")
print(f"zoelly {zoelly_pressure():.6f}")
if plate_ncr() < 1.0e5 or zoelly_pressure() < 1.0e6:
    raise SystemExit("buckling check failed")
''',
    "exercises/mesh_inspect.py": '''"""Structured grid. Gmsh is reported, not invented."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mesh import aspect_ratio, cylinder_patch
nodes, quads = cylinder_patch(4, 4)
print(f"nodes {len(nodes)}")
print(f"quads {len(quads)}")
print(f"aspect {aspect_ratio(4, 4):.6f}")
print(f"crown_z {nodes[0][2]:.6f}")
try:
    import gmsh  # noqa: F401
    print("gmsh imported")
except ImportError:
    print("gmsh: not imported")
if len(nodes) != 25 or len(quads) != 16:
    raise SystemExit("mesh check failed")
''',
    "exercises/scordelis_target.py": '''"""Keep the normalisation target distinct from the deep-shell quote."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import SCORDELIS_DEEP, SCORDELIS_TARGET
print(f"target {SCORDELIS_TARGET:.4f}")
print(f"deep {SCORDELIS_DEEP:.4f}")
if SCORDELIS_TARGET == SCORDELIS_DEEP or SCORDELIS_TARGET != 0.3024:
    raise SystemExit("target check failed")
''',
    "solutions/hand_checks.py": '''"""Hand checks gathered for the assessment."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import snapshot
values = snapshot()
print(f"mean {values['cyl_mean_1_per_m']:.6f}")
print(f"hoop {values['hoop_n_per_m']:.1f}")
print(f"tip {values['cantilever_tip_m']:.6f}")
print(f"target {values['scordelis_target']:.4f}")
if abs(values["hoop_n_per_m"] - 200000.0) > 1e-6:
    raise SystemExit("hand check failed")
''',
}


def main(root: Path | None = None) -> None:
    """Write pages under root. The project runner in that tree is left as it is."""
    global _OUT
    previous = _OUT
    _OUT = Path(root) if root is not None else ROOT
    try:
        require_project_runner(_OUT)
        if "project/run_project.py" in EXERCISES:
            raise SystemExit("project/run_project.py must not be in the generator write map")
        lesson_body = bodies()
        if len(lesson_body) != 20:
            raise SystemExit(f"expected 20 lessons, got {len(lesson_body)}")
        if len(QUESTIONS) < 42:
            raise SystemExit(f"expected at least 42 questions, got {len(QUESTIONS)}")
        for index, body in enumerate(lesson_body):
            write(f"lessons/{LESSONS[index][1]}", lesson_page(index, body))
        for spec in LABS:
            write(f"labs/{spec[0]}", lab_page(*spec))
        write("index.html", index_page())
        write("questions.html", questions_page())
        write("applications.html", applications_page())
        write("prerequisites.html", prerequisites_page())
        write("oral.html", oral_page())
        write("assessment.html", assessment_page())
        write_support()
        for relative, text in EXERCISES.items():
            write(relative, text)
        from academy_shell.decks import write_decks
        from academy_shell.snapshot import snapshot
        write_decks(_OUT / "calculix")
        write("data/snapshot.json", json.dumps(snapshot(), indent=2) + "\n")
        print("wrote course 10 pages")
    finally:
        _OUT = previous


if __name__ == "__main__":
    main()
