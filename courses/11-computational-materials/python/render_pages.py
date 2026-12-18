"""Write the Course 11 pages. Running this file does not start OpenSees or the research solver."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lesson_bodies import bodies  # noqa: E402
from viva_bank import QUESTIONS  # noqa: E402

LESSONS = [
    ("00", "00-what.html", "What is a constitutive model?", "labs/stress.html", "Stress and strain"),
    ("01", "01-stress.html", "Stress: from force to the stress tensor", "labs/tensor.html", "Stress tensor"),
    ("02", "02-strain.html", "Strain and deformation kinematics", "labs/stress.html", "Stress and strain"),
    ("03", "03-elasticity.html", "Linear elasticity from first principles", "labs/elastic.html", "Elastic law"),
    ("04", "04-energy.html", "Energy, work and thermodynamics of materials", "labs/energy.html", "Stored energy"),
    ("05", "05-thermodynamics.html", "Thermodynamic restrictions on constitutive models", "labs/free-energy.html", "Free energy"),
    ("06", "06-plasticity.html", "Elasticity, plasticity and inelasticity", "labs/plastic.html", "Elastic and plastic"),
    ("07", "07-internal.html", "Internal variables and history-dependent material laws", "labs/plastic.html", "Elastic and plastic"),
    ("08", "08-return-map.html", "Constitutive update algorithms", "labs/return-map.html", "Return map"),
    ("09", "09-tangent.html", "Tangent moduli and numerical consistency", "labs/tangent.html", "Tangent comparison"),
    ("10", "10-hysteresis.html", "Hysteresis and cyclic material response", "labs/hysteresis.html", "Cyclic hysteresis"),
    ("11", "11-sma.html", "Shape-memory alloys and superelasticity", "labs/transformation.html", "Transformation"),
    ("12", "12-superelastic.html", "One-dimensional superelastic constitutive modelling", "labs/superelastic.html", "Superelastic response"),
    ("13", "13-free-energy.html", "Thermodynamic formulation of the NiTi return map", "labs/dissipation.html", "Dissipation check"),
    ("14", "14-implement.html", "Implementing a NiTi return map in Python", "labs/return-map.html", "Return map"),
    ("15", "15-testing.html", "Experimental materials testing and data processing", "labs/identification.html", "Parameter identification"),
    ("16", "16-identification.html", "Inverse parameter identification", "labs/identification.html", "Parameter identification"),
    ("17", "17-uncertainty.html", "Uncertainty, bootstrap and parameter confidence", "labs/identification.html", "Parameter identification"),
    ("18", "18-structural.html", "Material models inside structural simulation", "labs/superelastic.html", "Superelastic response"),
    ("19", "19-response.html", "From material behaviour to structural response", "labs/structural.html", "Material law and structural response"),
    ("20", "20-project.html", "Integrated project: develop, identify and verify a superelastic model", "labs/structural.html", "Material law and structural response"),
]

LABS = [
    ("stress.html", "stress", "Stress and strain",
     "Uniform bar stress from force and area. The height is only a picture of the stress.",
     '<label>Force, in newtons <input id="force" type="range" min="1000" max="20000" value="10000" step="100"></label><label>Area, in mm^2 <input id="area" type="range" min="50" max="500" value="200" step="10"></label>',
     "At 10 kN and 200 mm^2 the stress is 50 MPa. This is not a tensor."),
    ("tensor.html", "tensor", "Stress tensor",
     "Plane components and the principal stresses. The square shows the faces, not the principals.",
     '<label>sigma_x, in MPa <input id="sx" type="range" min="-100" max="150" value="80" step="1"></label><label>sigma_y, in MPa <input id="sy" type="range" min="-100" max="150" value="20" step="1"></label><label>tau_xy, in MPa <input id="tau" type="range" min="-80" max="80" value="30" step="1"></label>',
     "At 80, 20, and 30 MPa the major principal is about 92.426 MPa."),
    ("elastic.html", "elastic", "Elastic constitutive relationship",
     "Uniaxial stress and the isotropic moduli. G, K, and lambda come from E and nu.",
     '<label>E, in MPa <input id="young" type="range" min="20000" max="220000" value="200000" step="1000"></label><label>nu <input id="poisson" type="range" min="0" max="0.45" value="0.3" step="0.01"></label><label>Axial strain <input id="strain" type="range" min="0.00005" max="0.001" value="0.00025" step="0.00001"></label>',
     "At E = 200000 MPa and nu = 0.3, G is 76923.0769 MPa. Plane stress is a later formula."),
    ("energy.html", "energy", "Energy storage and dissipation",
     "The triangle under a linear elastic line. Unloading returns it.",
     '<label>Axial strain <input id="strain" type="range" min="0.00005" max="0.001" value="0.00025" step="0.00001"></label>',
     "At strain 0.00025 the stored energy is 0.00625 MJ/m^3. One MPa of energy density is one MJ/m^3."),
    ("plastic.html", "plastic", "Elastic and plastic response",
     "A virgin isotropic bilinear law. The marker is the strain you set.",
     '<label>Strain <input id="strain" type="range" min="0" max="0.004" value="0.002" step="0.0001"></label>',
     "At strain 0.002 the returned stress is about 257.143 MPa. This is not Steel02."),
    ("return-map.html", "return-map", "Return mapping",
     "Trial stress at frozen plastic strain, then the correction.",
     '<label>New strain <input id="strain" type="range" min="-0.001" max="0.004" value="0.002" step="0.0001"></label><label>Prior plastic strain <input id="prior" type="range" min="-0.002" max="0.002" value="0" step="0.0001"></label>',
     "The trial at strain 0.001 from a virgin state is 200 MPa and it is accepted. This is not the structural Newton loop."),
    ("tangent.html", "tangent", "Tangent comparison",
     "Algorithmic tangent against a central difference at frozen z.",
     '<label>Strain <input id="strain" type="range" min="0.001" max="0.04" value="0.025" step="0.001"></label><label>Frozen z <input id="zed" type="range" min="-0.8" max="0.8" value="0.2" step="0.05"></label><label>Finite-difference step <input id="step" type="range" min="0.0000001" max="0.01" value="0.0000001" step="0.0000001"></label>',
     "One small relative gap is not a proof. Increase the step or move onto another branch."),
    ("hysteresis.html", "hysteresis", "Cyclic hysteresis",
     "A generated sine cycle through the educational return map.",
     '<label>Strain amplitude <input id="amplitude" type="range" min="0.005" max="0.05" value="0.03" step="0.001"></label>',
     "The area is net work in MJ/m^3. It is dissipation only if the free energy returns. The path is not a coupon. Repeating the cycle does not degrade this model. A positive area is not a fatigue life. The slope drawn here is a teaching secant. The Python algorithmic tangent is checked by a finite difference that stays on one branch."),
    ("transformation.html", "transformation", "Austenite to martensite",
     "Signed fraction z against strain, starting from z = 0.",
     '<label>Final strain <input id="strain" type="range" min="0.005" max="0.08" value="0.02" step="0.001"></label>',
     "Forward flow starts only above 380 MPa. z is not a temperature."),
    ("superelastic.html", "superelastic", "One-dimensional superelastic response",
     "Educational flag and educational return map on one virgin pull. Two curves, two implementations.",
     '<label>Final strain <input id="strain" type="range" min="0.005" max="0.08" value="0.02" step="0.001"></label>',
     "Below bearing strain 0.071 the stresses agree for these defaults. At 0.072 they differ by about 9.717 MPa. sigma_As is not a flag input."),
    ("free-energy.html", "free-energy", "Thermodynamic free energy",
     "Elastic and transformation parts of the Helmholtz potential at the z you set.",
     '<label>Strain <input id="strain" type="range" min="0" max="0.08" value="0.02" step="0.001"></label><label>z <input id="zed" type="range" min="-1" max="1" value="0.17" step="0.01"></label>',
     "The stress readout holds z fixed. Temperature is not in the potential."),
    ("dissipation.html", "dissipation", "Dissipation and the Clausius-Duhem check",
     "Trapezoidal dissipation from 0 to strain 0.02, split into the number of steps you choose.",
     '<label>Steps <input id="steps" type="range" min="1" max="80" value="1" step="1"></label>',
     "One step is negative, near -0.561 MJ/m^3. More steps reduce that quadrature error. A nonnegative result is not an experiment."),
    ("identification.html", "identification", "Parameter identification",
     "Least squares on four synthetic elastic points. The truth is 200000 MPa.",
     '<label>Noise scale, in MPa <input id="noise" type="range" min="0" max="20" value="0" step="0.5"></label>',
     "A recovered modulus on points this model generated is not experimental validation."),
    ("structural.html", "structural", "Material law and structural response",
     "Three spring forces at one imposed displacement. Area 100 mm^2. Length 1 m.",
     '<label>Displacement, in metres <input id="displacement" type="range" min="0.001" max="0.04" value="0.02" step="0.001"></label>',
     "At 0.02 m the elastic force is 80000 N. This spring is not the diagrid study."),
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
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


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


LESSON_VIVA = (0, 10, 11, 4, 5, 16, 6, 7, 8, 20, 9, 22, 24, 26, 27, 40, 32, 31, 33, 37, 44)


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
<p>The full bank is <a href="../questions.html">questions.html</a>. Forty-five questions use the same seven parts.</p>"""


def lesson_page(index: int, body: dict) -> str:
    number, filename, title, lab, lab_name = LESSONS[index]
    nxt = LESSONS[index + 1] if index < 20 else None
    next_html = f'<p class="pager"><a href="{nxt[1]}">Next lesson</a></p>' if nxt else '<p class="pager"><a href="../assessment.html">Assessment</a></p>'
    return f"""{head(f"Lesson {number}. {title}", 2)}<body class="course" data-lesson="{number}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 11</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
    {path_nav(number)}
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson {number}</p>
      <h1>{title}</h1>
      <p class="stand">{body["stand"]}</p>
      <p class="callout">This page does not run Python. Checks use the JavaScript twin of <code>python/check_course.py</code>. The page does not run OpenSees or CalculiX. A mark stored under <code>academy-course-11</code> is not a certificate.</p>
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
      <p><a href="../{lab}">{lab_name}</a> computes the same relations in JavaScript. It does not run Python, OpenSees, or CalculiX. Change a number with the keyboard or a pointer. The readout states the unit.</p>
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
      <p>That mark stays in this browser under the key <code>academy-course-11</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>
      {next_html}
    </article>
  </main>
{footer(2)}  <script type="module" src="../js/course.js"></script>
</body>
</html>
"""


def lab_page(filename, slug, title, stand, controls, note) -> str:
    return f"""{head(title, 2, "dark")}<body class="course lab wide" data-lab="{slug}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 11</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 11 laboratory</p>
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      <p class="callout">This page does not run Python. The numbers are computed in JavaScript from the same relations as <code>python/check_course.py</code>. The page does not run OpenSees or CalculiX. The picture is SVG. A result here is not a certificate.</p>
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
    return f"""{head("Computational Materials and Constitutive Modelling", 1)}<body class="course wide" data-lesson="index">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">Course 11</a>
    <p class="progress" id="progress">Progress stays in this browser. A mark is not a certificate.</p>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 11</p>
      <h1>Computational Materials and Constitutive Modelling</h1>
      <p class="stand">From material behaviour and stress-strain relationships to thermodynamically consistent computational material models.</p>
      <p class="status" data-state="now">Available now</p>
      <p>This course assumes Courses 01 to 10. The browser pages compute the teaching models in JavaScript. This page does not run Python, OpenSees, or CalculiX. A script runs only when you execute it. The educational return map is not the OpenSees fuse, and neither one is a validated alloy.</p>
      <p>Pathways 01 and 02 stay open to begin. Pathways 03, 04, 05, and 07 are partly open. Pathway 06 is partly open through this course. Pathways 08, 09, and 10 are partly open: Course 12, Course 13, and Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16. A design-code shell is not open. A validated material law is not included. Course 11 is published. The materials path is partly open.</p>
      <h2>How a lesson is organised</h2>
      <p>Intuition, then a derivation with units, then a numerical check. The evidence standard is <a href="verification/EVIDENCE.md">verification/EVIDENCE.md</a>. The matrix is <a href="verification/MATRIX.md">verification/MATRIX.md</a>. A passing check is not experimental validation and not a certificate.</p>
      <h2>Lessons</h2>
      <ol>
{lessons}
      </ol>
      <h2>Laboratories</h2>
      <p>These pages are JavaScript. The page does not run Python, OpenSees, or CalculiX. A drawn curve is not a solver contour.</p>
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
        <li><a href="data/synthetic_cycle.csv">Synthetic cycle</a></li>
        <li><a href="solutions/hand_checks.py">Worked solution checks</a></li>
        <li><a href="notebooks/checks.ipynb">Forward checks</a></li>
        <li><a href="notebooks/cycle.ipynb">Cycle notebook</a></li>
        <li><a href="project/run_project.py">Project script</a></li>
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
    return f"""{head("Course 11 oral questions", 1)}<body class="course wide">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="index.html">Course 11</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Oral question bank</h1>
      <p class="stand">Forty-five questions for a defence of an educational constitutive model. They are not a certificate.</p>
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
  <header class="course-head"><a class="mark" href="index.html">Course 11</a></header>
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
      <p>This page does not run Python. This course does not rerun the research repositories. Completing it is not a claim that a constitutive model has been validated. Pathway 06 is partly open. Pathways 08, 09, and 10 are partly open: Course 12, Course 13, and Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16. It is not open as a completed materials path.</p>
      <h2>Two NiTi pathways</h2>
      <p><strong>Classroom model.</strong> Pathway B is the educational signed-martensite return map. At strain 0.02 from z = 0 the stress is 391.90283400809716 MPa and z is 0.1700404858299595. The forward tangent is 1133.6032388663969 MPa. One coarse step from 0 to 0.02 dissipates -0.5611336032388654 MJ/m^3. The NumPy 5001-point minimum is -1.700029006457271e-15 MJ/m^3.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/diagrid-seismic-opt">diagrid-seismic-opt</a> at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113. <code>constitutive_sma.niti_update</code> and the duplicate <code>niti.py</code> are pathway B. <code>solver_opensees.py</code> does not call them. The working tree was clean when read. This course does not modify that repository and does not rerun its solvers.</p>
      <h2>OpenSees fuse</h2>
      <p><strong>Classroom model.</strong> The educational flag uses the SelfCentering arguments in MPa. beta is 0.7105263157894737. The initial reverse stress is 110 MPa. The gap is 270 MPa. Bearing strain is 0.071. At strain 0.072 the flag stress exceeds the return-map stress by 9.7165991902836 MPa. Below 0.071 the stresses agree to roundoff for these copied defaults. sigma_As is not a flag argument.</p>
      <p><strong>Source implementation.</strong> The builder assigns SelfCentering or Steel02 to corotational truss fuses. Steel02 uses Fy = 355 MPa and an area scaled by 380/355 so the activation forces match. k2 is the forward return-map tangent copied into pascals. Copying a number is not a shared code path. Python in this course is not an OpenSees material. No CalculiX user material is implemented.</p>
      <h2>Identification</h2>
      <p><strong>Classroom model.</strong> A noiseless one-parameter recovery returns sigma_Ms = 380 MPa within 1e-6. sigma_As has zero sensitivity on the monotonic forward path.</p>
      <p><strong>Source implementation.</strong> <code>diff_ident_sciml.py</code> fits <code>smooth_stress_history</code> to observations generated by the exact map plus 3 percent noise. The stored summary, transcribed into <a href="data/stored_identification.json">stored_identification.json</a>, has 20 bootstrap members. All six recovered parameters lie within 8 percent of the synthetic truth. Two recovered values and three true values lie outside the reported percentile intervals. Those intervals are not calibrated experimental coverage. The loops were not copied. The fit was not rerun. PyTorch is not part of this course.</p>
      <h2>Diagrid</h2>
      <p><strong>Classroom model.</strong> The spring of area 100 mm^2 and length 1 m compares an elastic law, a bilinear law, and the educational superelastic law at one displacement. It is not a canopy.</p>
      <p><strong>Source implementation.</strong> The repository README and <code>paper/tables/tab2_niti_vs_steel.tex</code> at the same commit report mean absolute residual drift 0.0659 percent for steel and 0.0175 percent for NiTi, lower on 66 of 80; mean peak roof drift 1.788 percent and 3.397 percent, higher on 80 of 80; mean A1-A3 carbon 17669.4 and 18290.3 kgCO2e, higher by 620.9 kgCO2e on 80 of 80; lifecycle intensity 174.76 and 184.24 kgCO2e/m2, higher on 66 of 80 and lower on 14. This course does not recount the CSV and does not rerun the 80-design campaign. Those figures are not Course 11 output.</p>
      <h2>Diaphragm</h2>
      <p><strong>Classroom model.</strong> No diaphragm spring is in this course.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/diaphragm-rom-seismic">diaphragm-rom-seismic</a> is a different study. This course does not rerun it.</p>
      <h2>ShellBench</h2>
      <p><strong>Classroom model.</strong> No shell and no carbon count are computed here.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellBench">ShellBench</a> remains the source of the homepage count. This course does not rerun it.</p>
      <h2>ShellForm</h2>
      <p><strong>Classroom model.</strong> No force-density network is solved in this course.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellForm">ShellForm</a> is not a materials model. This course does not rerun it.</p>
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
      <p>This page does not run Python. Course 11 uses earlier courses as tools. It does not replace them.</p>
      <ul>
        <li>Courses 01 to 04: units, a derivative, a linear solve, and a residual.</li>
        <li>Course 05: stress, strain, and a bar.</li>
        <li>Course 07: an element that needs a material matrix. The plane-stress triangle is not this return map.</li>
        <li>Course 08: an OpenSees model and a CalculiX deck. Neither deck in that course is a user material.</li>
        <li>Course 09: dynamics and hysteresis of a spring. That bilinear spring is not the NiTi return map and not SelfCentering.</li>
        <li>Course 10: shells. A shell constitutive law for bending is not this one-dimensional alloy model.</li>
      </ul>
      <p>Continuum thermodynamics is taught in the lessons. It is not assumed on entry. OpenSees and CalculiX are not required to complete the analytical checks.</p>
    """
    return static_page("Prerequisites", "What you need before the material lessons, and what you do not need.", inner)


def oral_page() -> str:
    inner = """
      <p>This page does not run Python. The oral is a conversation about a model you can recompute. It is not a certificate.</p>
      <p>Bring one constitutive update. Name the strain, the internal variable, and the stress unit. Say whether the step was elastic, forward, reverse, or plastic. Give one tangent and the branch it belongs to. If you quote dissipation, give the path and the sign convention. If you quote the diagrid table, say that you did not rerun it.</p>
      <p>Separate pathway A, the OpenSees fuse, from pathway B, the return map. Agreement below bearing strain 0.071 is not a shared implementation.</p>
      <p>The question bank is <a href="questions.html">questions.html</a>. Forty-five questions use the same seven parts. A mark under <code>academy-course-11</code> is not a grade.</p>
    """
    return static_page("Oral", "Defend the model you ran, and name the model you did not run.", inner)


def assessment_page() -> str:
    inner = """
      <p>This page does not run Python. A completed browser record is not a certificate and not a grade.</p>
      <ol>
        <li>Give one stress with its area and its unit, or one principal pair with the components that produced it.</li>
        <li>Give one returned material state: plastic strain or z, the stress, and the tangent branch.</li>
        <li>Give one thermodynamic number and its limit: the coarse negative dissipation, or the fine-path minimum and the -1e-9 gate.</li>
        <li>Say what is verification, what was not measured, and why the result is not a validated material law.</li>
      </ol>
      <p>The project script is <a href="project/run_project.py">project/run_project.py</a>. The oral is <a href="oral.html">oral.html</a>.</p>
    """
    return static_page("Assessment", "Four statements, each with a unit and a limit.", inner)


DOCS = {
    "exercises/RUN.md": """# How to run the files

Educational text CC BY 4.0. The scripts are MIT.

The Academy page does not run Python. Run these commands yourself from the course directory.

```
python -I exercises/bar.py
python -I exercises/plastic.py
python -I exercises/niti_cycle.py
python -I exercises/tangent.py
python -I exercises/identify.py
python -I solutions/hand_checks.py
python -I project/run_project.py
python -m pytest -q
```

`python -I` does not read user site packages. Install NumPy, SciPy, and pytest from `requirements.txt` if the imports fail. The scripts insert `python/` on `sys.path`. They do not import the diagrid repository.

A passing script is a check of the educational model. It is not a validated alloy and not a certificate.
""",
    "ENVIRONMENT.md": """# Installation

Educational text CC BY 4.0.

The pages need a browser. They do not need Python.

The scripts need Python 3.11 or later, NumPy, SciPy, and pytest, as in `requirements.txt`. Matplotlib is not required. PyTorch is not required and is not used. OpenSees and CalculiX are not used by this course.

The research identification used a smooth model and PyTorch. This course documents that difference and does not reinstall it.
""",
    "data/README.md": """# Classroom data

Educational text CC BY 4.0.

`synthetic_cycle.csv` is generated by `academy_materials.experiments` with seed 11. The stress column is the educational return map. The observed column adds uniform noise of amplitude 2 MPa. It is not a measurement.

`stored_identification.json` transcribes the summary of `data/diff_id_uncertainty.json` at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113. The loops array was not copied. The file is not a rerun and not an experiment.

Do not replace either file with a private laboratory record.
""",
    "python/SOURCE.md": """# Source note

Educational text CC BY 4.0. The package is MIT.

Read at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113 of diagrid-seismic-opt. The working tree was clean. Nothing in that repository was modified.

Files read for the material pathways: `constitutive_sma.py`, `niti.py`, `thermodynamics.py`, `solver.py`, `diff_ident_sciml.py`, `src/diagrid_opt/solver_opensees.py`, `src/diagrid_opt/optimize_nsga2.py`, `data/diff_id_uncertainty.json`, `data/pareto_canopies.json` metadata, `docs/VALIDATION.md`, `docs/handoff.md`, `README.md`, and `paper/tables/tab2_niti_vs_steel.tex` as cited from the README.

Pathway A is OpenSees SelfCentering or Steel02. Pathway B is `niti_update`. `build_opensees_model` does not call `niti_update`. Metadata in the optimiser does. The educational package reimplements the branches and does not import `diagrid_opt`.

Gaps that remain: no temperature, no rate, no three-dimensional transformation, no coupon, no calibrated interval, and no structural element that calls the Python update. The stored bootstrap intervals miss the truth for three parameters. The educational flag and the return map diverge once bearing starts.
""",
    "verification/MATRIX.md": """# Verification matrix

Educational text CC BY 4.0.

| Check | Quantity | Gate | What it does not prove |
| --- | --- | --- | --- |
| Bar | 50 MPa, strain 0.00025, extension 0.0005 m | exact classroom arithmetic | a physical coupon |
| Elastic matrix | symmetry of the 3D, plane-stress, and plane-strain maps | boolean | a shell section |
| Energy | 0.00625 MJ/m^3 | exact triangle | dissipation |
| Plasticity | stress 257.1428571428571 MPa and yield residual below 1e-9 MPa | consistency | Steel02 |
| History | both gaps above 1 MPa | two paths, one strain | a measured Bauschinger effect |
| Return map | z at 0.02 and saturation at 0.08 | branch tests, including z outside [-1, 1] | a 3D transformation |
| Tangent | relative error 1.8504164817172542e-10 | below 1e-7 on four states at h = 1e-7 | every strain, and not the corner |
| Dissipation | coarse -0.5611336032388654 and fine -1.700029006457271e-15 | fine value at least -1e-9 | a theorem or a calorimeter |
| Identification | sigma_Ms within 1e-6 of 380 on noiseless data | one parameter, H_f fixed | an experiment |
| Uncertainty | stored miss counts 2 and 3 | transcription, not a rerun | calibrated coverage |
| Spring | forces at 0.02 m and static displacements | residual below 1e-6 N | the diagrid campaign |

Tolerances are absolute unless a relative tangent error is named. They were not opened to hide a failed branch.
""",
    "verification/EVIDENCE.md": """# Evidence

Educational text CC BY 4.0.

Verification in this course means a recomputed classroom number, a residual, a tangent comparison, or a transcribed research summary. Validation would compare the model with measurements it did not generate. No such measurement is in this course.

The tangent relative error and the fine dissipation minimum match the metadata in `pareto_canopies.json` at commit 1f648409 when the educational update is evaluated on the same states and on NumPy's 5001-point sine. That match checks the reimplementation. It does not replace the research file.

The flag gap at strain 0.072 is 9.7165991902836 MPa. It is produced by the educational flag and the educational return map. It is not an OpenSees printout. OpenSees was not run for this course.

The diagrid drift and carbon sentences on `applications.html` are attributed to the repository README and `tab2_niti_vs_steel.tex`. They were not recomputed.

A passing pytest file is not a validated material law.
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
    for relative, text in DOCS.items():
        write(relative, text)
    print(f"wrote {len(LESSONS)} lessons, {len(LABS)} labs, {len(QUESTIONS)} questions")


if __name__ == "__main__":
    main()
