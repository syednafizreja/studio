"""Write the Course 09 pages. Running this file does not start an analysis."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from viva_bank import QUESTIONS

ROOT = Path(__file__).resolve().parents[1]
LESSONS = [
    ("00", "00-why.html", "Why structures vibrate", "labs/free.html"),
    ("01", "01-equation.html", "Deriving the equation of motion", "labs/free.html"),
    ("02", "02-undamped.html", "Undamped free vibration", "labs/free.html"),
    ("03", "03-damped.html", "Damped free vibration", "labs/damping.html"),
    ("04", "04-resonance.html", "Harmonic forced vibration and resonance", "labs/resonance.html"),
    ("05", "05-base.html", "Base excitation and earthquake loading", "labs/base.html"),
    ("06", "06-spectra.html", "Response spectra from first principles", "labs/spectrum.html"),
    ("07", "07-records.html", "Ground-motion records and seismic input", "labs/signal.html"),
    ("08", "08-mdof.html", "Multi-degree-of-freedom systems", "labs/twodof.html"),
    ("09", "09-modes.html", "Modal analysis and natural modes", "labs/modes.html"),
    ("10", "10-participation.html", "Modal participation and modal superposition", "labs/participation.html"),
    ("11", "11-combination.html", "SRSS and CQC modal combination", "labs/combination.html"),
    ("12", "12-damping-models.html", "Damping models in structural analysis", "labs/rayleigh.html"),
    ("13", "13-newmark.html", "Numerical integration of dynamic equations", "labs/newmark.html"),
    ("14", "14-hysteresis.html", "Nonlinear dynamic response and hysteresis", "labs/hysteresis.html"),
    ("15", "15-opensees-sdof.html", "An SDOF model in OpenSeesPy", "labs/opensees.html"),
    ("16", "16-opensees-mdof.html", "MDOF frames and modal analysis in OpenSeesPy", "labs/modes.html"),
    ("17", "17-history.html", "Ground-motion response-history analysis", "labs/timestep.html"),
    ("18", "18-diaphragm.html", "Diaphragm behaviour and modelling assumptions", "labs/diaphragm.html"),
    ("19", "19-uncertainty.html", "Nonlinear interpretation and research uncertainty", "labs/signal.html"),
    ("20", "20-project.html", "Integrated research-style project", "labs/timestep.html"),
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
    for number, filename, title, _lab in LESSONS:
        current_attr = ' aria-current="page"' if number == current else ""
        items.append(
            f'<li><a href="{filename}" data-id="{number}" title="{title}"{current_attr}>{number}</a></li>'
        )
    return '<nav aria-label="Lessons"><ol class="path">' + "\n".join(items) + "</ol></nav>"


def paras(items: list[str]) -> str:
    return "\n".join(f"<p>{item}</p>" for item in items)


def bullets(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def numeric(prompt: str, source: str, tol: str, digits: str) -> str:
    return f"""<form class="check" data-check="numeric" data-source="{source}" data-tol="{tol}" data-digits="{digits}">
        <label>{prompt}
          <input name="answer" inputmode="decimal">
        </label>
        <button type="submit">Check</button>
        <p class="check-result" role="status"></p>
      </form>"""


def choice(legend: str, correct: str, options: list[tuple[str, str, str]]) -> str:
    labels = []
    for value, why, label in options:
        labels.append(
            f'<label><input type="radio" name="answer" value="{value}" data-why="{why}"> {label}</label>'
        )
    return f"""<form class="check" data-check="choice" data-correct="{correct}">
        <fieldset>
          <legend>{legend}</legend>
          {"".join(labels)}
        </fieldset>
        <button type="submit">Check</button>
        <p class="check-result" role="status"></p>
      </form>"""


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
    number, filename, title, lab = LESSONS[index]
    nxt = LESSONS[index + 1] if index < 20 else None
    next_html = (
        f'<p class="pager"><a href="{nxt[1]}">Next lesson</a></p>'
        if nxt
        else '<p class="pager"><a href="../assessment.html">Assessment</a></p>'
    )
    return f"""{head(f"Lesson {number}. {title}", 2)}<body class="course" data-lesson="{number}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 09</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
    {path_nav(number)}
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson {number}</p>
      <h1>{title}</h1>
      <p class="stand">{body["stand"]}</p>
      <p class="callout">This page does not run Python. Checks use the JavaScript twin of <code>python/check_course.py</code>. The page does not run OpenSeesPy. A mark stored under <code>academy-course-09</code> is not a certificate.</p>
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
      <p><a href="../{lab}">{body["lab_name"]}</a> computes the same relations in JavaScript. It does not run Python and it does not run OpenSeesPy. Change a number with the keyboard or a pointer. The readout states the unit.</p>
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
      <p>That mark stays in this browser under the key <code>academy-course-09</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>
      {next_html}
    </article>
  </main>
{footer(2)}  <script type="module" src="../js/course.js"></script>
</body>
</html>
"""


def p(text: str) -> str:
    return f"<p>{text}</p>"


def eq(text: str) -> str:
    return f'<pre class="eq">{text}</pre>'


def lab_page(filename: str, slug: str, title: str, stand: str, controls: str, note: str) -> str:
    control_html = f'<div class="controls">{controls}</div>' if controls else ""
    return f"""{head(title, 2)}<body class="course lab wide" data-lab="{slug}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 09</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 09 laboratory</p>
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      <p class="callout">This page does not run Python. The numbers are computed in JavaScript from the same relations as <code>python/check_course.py</code>. The page does not run OpenSeesPy. The picture is SVG. A result here is not a certificate.</p>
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


LABS = [
    ("free.html", "free", "SDOF free-vibration explorer",
     "The curve is the undamped closed form for the mass, stiffness, and release you set.",
     '<label>Mass, in kilograms <input id="mass" type="range" min="200" max="4000" value="1000" step="100"></label><label>Stiffness, in newtons per metre <input id="stiffness" type="range" min="200000" max="2000000" value="1000000" step="100000"></label><label>Initial displacement, in metres <input id="u0" type="range" min="0.001" max="0.05" value="0.01" step="0.001"></label>',
     "At the classroom values the quarter-period displacement is 0 and the half-period displacement is -0.01 m."),
    ("damping.html", "damping", "Damping-ratio explorer",
     "The curve is the free response at the damping ratio you set. The mass and stiffness stay at the classroom values.",
     '<label>Damping ratio <input id="zeta" type="range" min="0" max="1.5" value="0.05" step="0.01"></label>',
     "Below 1 the motion is underdamped. At 1 it is critical. Above 1 it is overdamped. A named 5 percent is an assumption."),
    ("resonance.html", "resonance", "Harmonic resonance laboratory",
     "Cyan is the total solution from rest. Sand is the steady state. The force amplitude is 1000 N.",
     '<label>Frequency ratio <input id="ratio" type="range" min="0" max="2" value="1" step="0.01"></label><label>Damping ratio <input id="zeta" type="range" min="0.01" max="0.5" value="0.05" step="0.01"></label>',
     "At ratio 1 and damping 0.05 the steady amplitude is 0.01 m and the phase is pi/2."),
    ("base.html", "base", "Base-excitation explorer",
     "Relative displacement under a half-sine ground acceleration. The half-sine is a teaching pulse, not a recorded earthquake.",
     '<label>Pulse amplitude, in metres per second squared <input id="amplitude" type="range" min="0.1" max="2" value="0.5" step="0.1"></label>',
     "The force in the relative equation is minus mass times ground acceleration."),
    ("spectrum.html", "spectrum", "Response-spectrum generator",
     "The curve is the synthetic acceleration. The readout is one oscillator at the period you set.",
     '<label>Oscillator period, in seconds <input id="period" type="range" min="0.05" max="2" value="0.2" step="0.01"></label>',
     "Spectral displacement, pseudo-acceleration, and peak absolute acceleration are printed separately. The motion is not a record."),
    ("signal.html", "signal", "Ground-motion signal inspector",
     "The synthetic modulated sine is drawn at every second sample. Event: none. Station: none.",
     "",
     "Read <a href=\"../data/PROVENANCE.md\">data/PROVENANCE.md</a> before treating any sample as a ground motion."),
    ("twodof.html", "twodof", "Two-degree-of-freedom oscillator",
     "Equal static forces on the two-storey shear building. Each mass is 1000 kg and each storey stiffness is 1e6 N/m.",
     '<label>Force on each floor, in newtons <input id="force" type="range" min="200" max="2000" value="1000" step="100"></label>',
     "At 1000 N the floor is 0.002 m and the roof is 0.003 m."),
    ("modes.html", "modes", "Mode-shape explorer",
     "The sign of a mode is arbitrary. Two storeys use the shear closed form. More storeys use the uniform shear sine shape.",
     '<label>Mode number <input id="mode" type="range" min="1" max="3" value="1" step="1"></label><label>Storeys <input id="storeys" type="range" min="2" max="3" value="2" step="1"></label>',
     "This picture is not an OpenSees eigenvector."),
    ("participation.html", "participation", "Modal participation laboratory",
     "The bars are effective modal masses for the two-storey shear building.",
     "",
     "The two effective masses sum to 2000 kg. Truncation would not."),
    ("combination.html", "combination", "SRSS and CQC comparison",
     "Two modal peaks of 1, in the same unit. SRSS does not use the frequency ratio. CQC does.",
     '<label>Frequency ratio <input id="ratio" type="range" min="1" max="3" value="1.05" step="0.01"></label><label>Damping ratio <input id="zeta" type="range" min="0.01" max="0.2" value="0.05" step="0.01"></label>',
     "These rules combine modal peaks. They do not combine steps of a nonlinear time history."),
    ("rayleigh.html", "rayleigh", "Rayleigh damping explorer",
     "The curve is the damping ratio of a Rayleigh matrix anchored at the two shear frequencies.",
     '<label>Anchor damping ratio <input id="zeta" type="range" min="0.01" max="0.2" value="0.05" step="0.01"></label><label>Probe frequency, in radians per second <input id="omega" type="range" min="5" max="80" value="31.6" step="0.1"></label>',
     "Hitting 5 percent at two frequencies does not put 5 percent at every other frequency."),
    ("newmark.html", "newmark", "Newmark integration laboratory",
     "Cyan is average-acceleration Newmark. Sand is the exact constant-force solution. Gamma is 1/2 and beta is 1/4.",
     '<label>Steps over half a period <input id="steps" type="range" min="4" max="80" value="20" step="2"></label>',
     "The exact half-period displacement is 0.002 m. Unconditional stability is a linear statement."),
    ("hysteresis.html", "hysteresis", "Nonlinear hysteresis explorer",
     "An elastic-perfectly plastic spring under an imposed displacement. Yield force 5000 N. Stiffness 1e6 N/m.",
     '<label>Imposed peak displacement, in metres <input id="peak" type="range" min="0.002" max="0.04" value="0.02" step="0.001"></label>',
     "From 0.02 m the residual at zero force is 0.015 m. A demand of 8000 N is refused. This spring is not a NiTi return map and not an OpenSees SelfCentering material."),
    ("timestep.html", "timestep", "Time-step convergence laboratory",
     "The curve is the base-10 logarithm of the absolute displacement error at half a period.",
     "",
     "The error falls for this smooth linear force. That is not a proof for a yield event inside a step."),
    ("opensees.html", "opensees", "OpenSeesPy SDOF model explorer",
     "The page names the script a student runs. It does not execute that script.",
     "",
     "The analytical period is about 0.1987 s. Run <a href=\"../python/solvers/opensees_models.py\">opensees_models.py</a> where OpenSeesPy is installed. If the import fails, report the absence and do not invent a displacement."),
    ("diaphragm.html", "diaphragm", "Diaphragm idealisation comparison",
     "Two frames and one diaphragm spring. The rigid value does not depend on the diaphragm stiffness you set.",
     '<label>Diaphragm stiffness, in newtons per metre <input id="kd" type="range" min="0" max="500000" value="50000" step="10000"></label>',
     "At 5e4 N/m the flexible displacements are 1.12 mm and 3.52 mm. The rigid displacement is 1.60 mm. This is not the 605-analysis diaphragm study."),
]


def index_page() -> str:
    lessons = "\n".join(
        f'        <li><a href="lessons/{filename}">{number}. {title}</a></li>'
        for number, filename, title, _lab in LESSONS
    )
    labs = "\n".join(
        f'        <li><a href="labs/{filename}">{title}</a></li>'
        for filename, _slug, title, _stand, _controls, _note in LABS
    )
    return f"""{head("Structural Dynamics and Earthquake Engineering", 1)}<body class="course wide" data-lesson="index">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">Course 09</a>
    <p class="progress" id="progress">Progress stays in this browser. A mark is not a certificate.</p>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 09</p>
      <h1>Structural Dynamics and Earthquake Engineering</h1>
      <p class="stand">From a vibrating mass to nonlinear seismic analysis of structural systems.</p>
      <p class="status" data-state="now">Available now</p>
      <p>This course assumes Courses 01 to 08. It does not assume an earlier course in structural dynamics or earthquake engineering. The browser pages compute the teaching models in JavaScript. This page does not run Python or OpenSeesPy. A script runs only when you execute it.</p>
      <p>Pathway 07 is partly open because this course is published. The pathway is not finished: there is no design-code check, no multi-record campaign, and no fibre-section building. Pathways 01 and 02 stay open to begin. Pathways 03, 04, and 05 stay partly open. Pathway 06 is partly open as Course 11 and is not finished. Pathways 08, 09, and 10 are partly open and are not finished: Course 12, Course 13, and Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16 and are not finished.</p>
      <h2>How a lesson is organised</h2>
      <p>Each lesson moves from a physical picture to a derivation with units, then to a numerical check. Tolerances are stated in <a href="tests/TOLERANCES.md">tests/TOLERANCES.md</a>. The evidence standard is <a href="verification/EVIDENCE.md">verification/EVIDENCE.md</a>. A passing check is not experimental validation and not a certificate. Positive displacement and positive force share a direction.</p>
      <h2>Lessons</h2>
      <ol>
{lessons}
      </ol>
      <h2>Laboratories</h2>
      <p>These pages are JavaScript. The page does not run Python or OpenSeesPy.</p>
      <ul>
{labs}
      </ul>
      <h2>Files you can run</h2>
      <ul>
        <li><a href="exercises/RUN.md">How to run the files</a></li>
        <li><a href="ENVIRONMENT.md">Installation notes</a></li>
        <li><a href="requirements.txt">Python requirements</a></li>
        <li><a href="prerequisites.html">Prerequisite map</a></li>
        <li><a href="data/PROVENANCE.md">Ground-motion provenance</a></li>
        <li><a href="python/solvers/opensees_models.py">OpenSeesPy models</a></li>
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
    body = "\n".join(blocks)
    return f"""{head("Course 09 oral questions", 1)}<body class="course wide">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="index.html">Course 09</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Oral question bank</h1>
      <p class="stand">Forty-two questions for a defence of a small dynamic model. They are not a certificate.</p>
      <p>This page does not run Python. Each question states the examiner's intention, the prerequisites, a technically sound model answer, the mathematical or software explanation, a common weak answer, a follow-up, and the expected defence. The classroom numbers are the ones in <code>python/check_course.py</code>.</p>
{body}
    </article>
  </main>
{footer(1)}</body>
</html>
"""


def static_page(title: str, stand: str, inner: str) -> str:
    return f"""{head(title, 1)}<body class="course wide">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="index.html">Course 09</a></header>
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
      <p>This page does not run Python. This course does not rerun the research repositories. Completing it is not a claim that every OpenSeesPy capability has been mastered. Pathway 07 is only partly open. Pathway 06 is partly open as Course 11 and is not finished. Pathways 08, 09, and 10 are partly open and are not finished: Course 12, Course 13, and Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16 and are not finished. An educational shell model is Course 10. A design-code shell and a nonlinear shell proof are not this course. It is not open as a finished seismic design path. Naming a repository does not open the rest of a pathway.</p>
      <h2>Diaphragm</h2>
      <p><strong>Classroom model.</strong> Two springs and one diaphragm spring. Flexible displacements 1.12 mm and 3.52 mm. Rigid displacement 1.60 mm. No ground-motion suite is run.</p>
      <p><strong>Source implementation.</strong> The homepage describes continuum diaphragms, wall-frame models, nonlinear time histories, and reduced-order comparison in <a href="https://github.com/syednafizreja/diaphragm-rom-seismic">diaphragm-rom-seismic</a>. That study is a 605-analysis matrix. This course does not rerun it and does not quote a moving converged-count as if it were fixed. CQC error models in that repository are not the two-peak classroom sum.</p>
      <h2>ShellBench</h2>
      <p><strong>Classroom model.</strong> This course does not compute embodied carbon. A vibration frequency is not a carbon result.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellBench">ShellBench</a> is the source of the stored count on the homepage. That count is not a seismic-safety claim. This page does not restate the medians.</p>
      <h2>ShellForm</h2>
      <p><strong>Classroom model.</strong> No shell is analysed here. A shear building is not a form-found shell.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/ShellForm">ShellForm</a> is the form-finding study named on the homepage. Shell vibration and shell buckling are different eigenproblems. This course teaches only the vibration statement (K - omega squared M) phi = 0, and it does not solve it on a shell. Nonlinear shell buckling is not covered.</p>
      <h2>Ribs</h2>
      <p><strong>Classroom model.</strong> No equal-volume shell comparison is computed.</p>
      <p><strong>Source implementation.</strong> Ribs versus thickness is <a href="https://github.com/syednafizreja/stress-line-ribs-shell-buckling">stress-line-ribs-shell-buckling</a>. A linear buckling factor is not a natural frequency. This course does not rerun that comparison.</p>
      <h2>Diagrid</h2>
      <p><strong>Classroom model.</strong> The synthetic modulated series and the half-sine pulse are teaching signals. Neither one is a recorded earthquake. Peak and residual displacement are defined on the bilinear spring.</p>
      <p><strong>Source implementation.</strong> <a href="https://github.com/syednafizreja/diagrid-seismic-opt">diagrid-seismic-opt</a> is the seismic optimisation study. Its OpenSees SelfCentering fuse is not the one-dimensional NiTi return map, and it is not the classroom bilinear spring. A surrogate proposal still needs the nonlinear model. This course does not run that search.</p>
      <h2>NiTi</h2>
      <p><strong>Classroom model.</strong> Elastic-perfectly plastic and bilinear kinematic springs. Residual displacement 0.015 m from a 0.02 m peak. An 8000 N demand is refused.</p>
      <p><strong>Source implementation.</strong> The NiTi study is a superelastic constitutive model with its own hysteresis, energy balance, and thermodynamic statement. That return map stays distinct from the OpenSees material used as a structural fuse in the diagrid frame. This course does not implement the NiTi model and does not claim thermodynamic consistency for the bilinear spring.</p>
      <p>Course 11 is an educational materials course. The materials specialisation is not finished. It is not open as a completed materials path.</p>
    """
    return static_page(
        "Research connections",
        "Classroom models teach a habit the research studies need. They are not those studies.",
        inner,
    )


def prerequisites_page() -> str:
    inner = """
      <p>This page does not run Python. It points at earlier courses. It does not replace them.</p>
      <h2>Course 03</h2>
      <p>You can separate a function from its derivative, and you have seen one damped oscillator as a differential equation. Here omega_n = sqrt(k/m), zeta = c / (2 sqrt(k m)), and omega_d = omega_n sqrt(1 - zeta squared). The numbers are a 1000 kg mass and a 1e6 N/m spring, not the Course 03 mass of 2 kg.</p>
      <h2>Course 04</h2>
      <p>You can form a matrix product and a generalised eigenproblem. Structural vibration is (K - omega squared M) phi = 0. Orthogonality is phi_i transpose M phi_j = 0 for i different from j. A mode sign is arbitrary.</p>
      <h2>Course 05</h2>
      <p>You can draw a free-body diagram and keep a sign convention. The spring force on the mass is -k u when u and the applied force share a positive direction. Equilibrium of the two-storey shear building is the same habit with two equations.</p>
      <h2>Course 07</h2>
      <p>You can assemble a stiffness and impose a support. The shear matrix K = [[2k, -k], [-k, k]] is that assembly for two storey springs and a fixed base. A diaphragm spring is another assembled stiffness. A rigid diaphragm is a constraint, not a large number left unexplained.</p>
      <h2>Course 08</h2>
      <p>You have called OpenSeesPy, seen a Newmark step, and read a nonzero analysis status as a failure. The unit truss with EA/L = k is the same pattern. eigen -fullGenLapack is still required for one mode. A missing import is still reported. The half-sine pulse is still not a ground-motion record. Steel01 and SelfCentering are not the NiTi return map, and this course does not pretend otherwise.</p>
    """
    return static_page(
        "Prerequisite map",
        "Five earlier courses supply the tools. This page restates only the sentences Course 09 uses.",
        inner,
    )


def assessment_page() -> str:
    inner = """
      <p>This page does not run Python. The assessment is not a certificate and not a grade stored by the Academy.</p>
      <p>Submit a short report that a reader can check against <a href="project/run_project.py">project/run_project.py</a> and <a href="verification/EVIDENCE.md">verification/EVIDENCE.md</a>.</p>
      <ol>
        <li>Define the oscillator and the sign convention.</li>
        <li>Derive m u_ddot + c u_dot + k u = F(t) and the base-excited form with -m u_g_ddot.</li>
        <li>Compute the period, the resonant amplitude 0.01 m, and the half-period displacement 0.002 m.</li>
        <li>Show the two-storey static solution, 0.002 m and 0.003 m, and the modal sum.</li>
        <li>State SRSS for 0.012 m and 0.004 m, and say why CQC is a different rule.</li>
        <li>Show the Rayleigh anchors and the ratio at the geometric mean.</li>
        <li>Show Newmark errors at more than one time step, and state the linear limit of the stability claim.</li>
        <li>Show the 0.015 m residual and the refused 8000 N case with no displacement.</li>
        <li>Compare OpenSeesPy where it imports. If it does not import, say so.</li>
        <li>Use either the half-sine, labelled as a pulse, or the synthetic file with its checksum. Do not call either a recorded earthquake.</li>
        <li>Change one diaphragm stiffness, or compare 1.12 mm and 3.52 mm with 1.60 mm.</li>
        <li>List what would be required before the same numbers could be called a validation or a code check. Those requirements are not met here.</li>
      </ol>
      <p>The oral is <a href="oral.html">oral.html</a>, using <a href="questions.html">questions.html</a>.</p>
    """
    return static_page(
        "Assessment",
        "One small study, checked against the analytical values, with the limits written down.",
        inner,
    )


def oral_page() -> str:
    inner = """
      <p>This page does not run Python. The oral is a defence of the project, not a certificate.</p>
      <p>Expect questions on free vibration, resonance, base excitation, spectra, records, modes, effective mass, SRSS, CQC, Rayleigh damping, Newmark, hysteresis, diaphragms, and the difference between verification and validation. The bank has forty-two questions. Each answer you give should be able to survive the follow-up printed with it.</p>
      <p>A sound defence names units, the sign convention, the idealisation, the motion's provenance, and what a finished time step does not prove. It refuses a code-compliance claim. It refuses to treat the synthetic file as a record. It refuses to treat the two-spring diaphragm as the 605-analysis study.</p>
      <p>Read <a href="questions.html">the question bank</a> and <a href="applications.html">the research connections</a> before the oral.</p>
    """
    return static_page(
        "Oral defence",
        "Defend the model you can actually rebuild. Do not defend a study this course did not run.",
        inner,
    )


EXERCISES = {
    "free_vibration.py": '''"""Undamped period, half-cycle displacement, and energy."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import mechanical_energy, natural_period, undamped_free

period = natural_period()
half = undamped_free(period / 2.0)
energy = mechanical_energy(0.01, 0.0)
print(f"period_s {period:.10f}")
print(f"half_m {half:.10f}")
print(f"energy_j {energy:.10f}")
if abs(half + 0.01) > 1e-12 or abs(energy - 50.0) > 1e-9:
    raise SystemExit("undamped check failed")
''',
    "damping.py": '''"""Underdamped half-cycle and logarithmic decrement."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import damped_frequency, logarithmic_decrement, underdamped_free

zeta = 0.05
omega_d = damped_frequency(zeta)
half_time = math.pi / omega_d
value = underdamped_free(half_time, zeta=zeta)
print(f"omega_d {omega_d:.10f}")
print(f"decrement {logarithmic_decrement(zeta):.10f}")
print(f"half_m {value:.10f}")
if not -0.009 < value < -0.008:
    raise SystemExit("damped half-cycle is outside the expected band")
''',
    "harmonic.py": '''"""Resonant amplitude and phase."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import dynamic_amplification, harmonic_amplitude, harmonic_phase

amplitude = harmonic_amplitude(ratio=1.0)
phase = harmonic_phase(ratio=1.0)
gain = dynamic_amplification(ratio=1.0)
print(f"amplitude_m {amplitude:.10f}")
print(f"phase_rad {phase:.10f}")
print(f"amplification {gain:.10f}")
if abs(amplitude - 0.01) > 1e-12 or abs(phase - math.pi / 2) > 1e-12 or abs(gain - 10) > 1e-12:
    raise SystemExit("resonance check failed")
''',
    "base_excitation.py": '''"""Harmonic base motion: pseudo-acceleration is not the absolute peak."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.sdof import harmonic_base_peaks

peaks = harmonic_base_peaks(1.0, 0.05)
print(f"psa {peaks['psa_m_per_s2']:.10f}")
print(f"sa {peaks['sa_m_per_s2']:.10f}")
if abs(peaks["psa_m_per_s2"] - 10.0) > 1e-9:
    raise SystemExit("pseudo-acceleration is not 10")
if abs(peaks["sa_m_per_s2"] - math.sqrt(101.0)) > 1e-9:
    raise SystemExit("absolute peak is not sqrt(101)")
if peaks["psa_m_per_s2"] == peaks["sa_m_per_s2"]:
    raise SystemExit("the two accelerations must differ")
''',
    "spectrum.py": '''"""One spectral ordinate of the synthetic series."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.ground import synthetic_series
from academy_dyn.sdof import natural_period
from academy_dyn.spectrum import oscillator_peaks

series = synthetic_series()
peaks = oscillator_peaks(series["acceleration_m_per_s2"], series["dt_s"], natural_period(), 0.05)
print(f"sd_m {peaks['sd_m']:.10f}")
print(f"psa {peaks['psa_m_per_s2']:.10f}")
print(f"sa {peaks['sa_abs_m_per_s2']:.10f}")
if abs(peaks["psa_m_per_s2"] - peaks["sa_abs_m_per_s2"]) < 1e-6:
    raise SystemExit("pseudo-acceleration and absolute acceleration should be reported separately")
''',
    "signal.py": '''"""Reload the synthetic CSV and check the published checksum."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.ground import checksum, series_matches_csv, synthetic_series

root = Path(__file__).resolve().parents[1]
series = synthetic_series()
text = (root / "data" / "synthetic_modulated.csv").read_text(encoding="utf-8")
digest = checksum(text)
provenance = (root / "data" / "PROVENANCE.md").read_text(encoding="utf-8")
print(f"samples {series['samples']}")
print(f"pga {series['pga_m_per_s2']:.6f}")
print(f"mean {series['mean_m_per_s2']:.3e}")
print(f"sha256 {digest}")
if not series_matches_csv(text, series):
    raise SystemExit("CSV values do not match the generator within 1e-9 m/s^2")
if digest not in provenance:
    raise SystemExit("checksum missing from PROVENANCE.md")
if "not a recorded" not in provenance:
    raise SystemExit("provenance must say the file is not a recorded motion")
''',
    "shear.py": '''"""Static two-storey solution."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import static_response

response = static_response()
print(f"floor_m {response['floor_m']:.6f}")
print(f"roof_m {response['roof_m']:.6f}")
if abs(response["floor_m"] - 0.002) > 1e-12 or abs(response["roof_m"] - 0.003) > 1e-12:
    raise SystemExit("static shear solution failed")
''',
    "modes.py": '''"""Shear frequencies and mass orthogonality."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import orthogonality, shear_frequencies

first, second = shear_frequencies()
product = orthogonality()
print(f"omega_1 {first:.8f}")
print(f"omega_2 {second:.8f}")
print(f"orthogonality_kg {product:.3e}")
if abs(product) > 1e-9 or not first < second:
    raise SystemExit("modal check failed")
''',
    "participation.py": '''"""Effective modal mass sums to the storey mass that was assembled."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import participation, static_response

modal = participation()
response = static_response()
print(f"effective_sum_kg {modal['total_kg']:.6f}")
gap = response["mode1_roof_m"] - response["roof_m"]
print(f"mode1_gap_m {gap:.8f}")
if abs(modal["total_kg"] - 2000.0) > 1e-6:
    raise SystemExit("effective mass does not sum to 2000 kg")
if not 1e-5 < gap < 1e-4:
    raise SystemExit("mode-1 roof gap is not the small positive correction")
''',
    "combine.py": '''"""SRSS, and CQC for a close pair."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.combine import cqc, srss

separated = srss((0.012, 0.004))
close = cqc((1.0, 1.0), (10.0, 10.5), 0.05)
print(f"srss_m {separated:.8f}")
print(f"cqc_close {close:.8f}")
if abs(separated - math.sqrt(0.00016)) > 1e-12:
    raise SystemExit("SRSS failed")
if not math.sqrt(2.0) < close < 2.0:
    raise SystemExit("close-mode CQC should lie between SRSS and the absolute sum")
''',
    "rayleigh.py": '''"""Two anchors at 5 percent. The geometric mean is not 5 percent."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import rayleigh_coefficients, rayleigh_ratio, shear_frequencies

omega = shear_frequencies()
alpha, beta = rayleigh_coefficients(0.05, omega[0], omega[1])
mid = math.sqrt(omega[0] * omega[1])
print(f"alpha {alpha:.8f}")
print(f"beta {beta:.8f}")
print(f"zeta_mid {rayleigh_ratio(mid, alpha, beta):.6f}")
for value in omega:
    if abs(rayleigh_ratio(value, alpha, beta) - 0.05) > 1e-12:
        raise SystemExit("anchor damping is not 0.05")
gap = abs(rayleigh_ratio(mid, alpha, beta) - 0.05)
if not 1e-3 < gap < 0.02:
    raise SystemExit("geometric-mean gap is unexpected")
''',
    "newmark.py": '''"""Average acceleration approaches 0.002 m. Central difference has a limit."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.integrate import central_difference_demo, newmark_step_history, timestep_errors

result = newmark_step_history(20)
errors = timestep_errors()
demo = central_difference_demo()
print(f"newmark_m {result['displacement_m']:.8f}")
print(f"exact_m {result['exact_m']:.8f}")
print(f"errors {errors[0]:.3e} {errors[1]:.3e} {errors[2]:.3e}")
print(f"central_limit_s {demo['limit_s']:.6f}")
if abs(result["exact_m"] - 0.002) > 1e-12:
    raise SystemExit("exact half-period displacement is not 0.002 m")
if not errors[0] > errors[1] > errors[2]:
    raise SystemExit("time-step error did not fall")
if demo["stable_peak_m"] > 0.02 or demo["unstable_peak_m"] < 1.0:
    raise SystemExit("central-difference stability demo failed")
''',
    "hysteresis.py": '''"""Residual displacement, hardened peak, and a refused static demand."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.hysteresis import plastic_cycle, residual_displacement
from academy_dyn.nonlinear import static_plastic_check

residual = residual_displacement(0.02)
cycle = plastic_cycle(0.02, ratio=0.02)
refused = static_plastic_check(8000.0)
print(f"residual_m {residual:.6f}")
print(f"hardened_peak_n {cycle['peak_force_n']:.6f}")
print(f"status {refused['status']}")
print(f"unbalanced_n {refused['residual_n']:.1f}")
print(f"displacement {refused['displacement_m']}")
if abs(residual - 0.015) > 1e-12:
    raise SystemExit("residual is not 0.015 m")
if refused["displacement_m"] is not None or refused["residual_n"] != 3000.0:
    raise SystemExit("the 8000 N case must stay refused")
''',
    "diaphragm.py": '''"""Flexible pair against the rigid constraint."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.diaphragm import flexible, rigid

left = flexible()
locked = rigid()
print(f"u_a_m {left['u_a_m']:.8f}")
print(f"u_b_m {left['u_b_m']:.8f}")
print(f"u_rigid_m {locked['u_m']:.8f}")
if abs(left["u_a_m"] - 0.00112) > 1e-12 or abs(left["u_b_m"] - 0.00352) > 1e-12:
    raise SystemExit("flexible diaphragm solution failed")
if abs(locked["u_m"] - 0.0016) > 1e-12:
    raise SystemExit("rigid diaphragm solution failed")
''',
}


def hand_checks() -> str:
    names = " ".join(f"exercises/{name}" for name in EXERCISES)
    return f'''"""Run the analytical exercise checks. This file does not launch a ground-motion suite."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for relative in "{names}".split():
    ran = subprocess.run([sys.executable, "-I", str(root / relative)], check=False)
    if ran.returncode != 0:
        raise SystemExit(f"{{relative}} failed")
print("hand checks passed")
'''


def project_script() -> str:
    return '''"""Small Course 09 project. A refused plastic demand is printed and not replaced."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.diaphragm import flexible, rigid
from academy_dyn.hysteresis import residual_displacement
from academy_dyn.integrate import newmark_step_history
from academy_dyn.nonlinear import static_plastic_check
from academy_dyn.sdof import harmonic_amplitude, natural_period

print("synthetic_or_pulse: the modulated CSV is synthetic; the half-sine is a debug pulse; neither is a recorded earthquake")
print(f"period_s {natural_period():.10f}")
print(f"resonance_m {harmonic_amplitude(ratio=1.0):.6f}")
step = newmark_step_history(20)
print(f"newmark_m {step['displacement_m']:.8f}")
print(f"exact_m {step['exact_m']:.8f}")
print(f"residual_m {residual_displacement(0.02):.6f}")
refused = static_plastic_check(8000.0)
print(f"plastic_status {refused['status']}")
print(f"plastic_unbalanced_n {refused['residual_n']}")
print(f"plastic_displacement_m {refused['displacement_m']}")
if refused["displacement_m"] is not None:
    raise SystemExit("refused demand must not grow a displacement")
left = flexible()
print(f"diaphragm_ua_m {left['u_a_m']:.8f}")
print(f"diaphragm_ub_m {left['u_b_m']:.8f}")
print(f"diaphragm_rigid_m {rigid()['u_m']:.8f}")
try:
    from solvers.opensees_models import sdof_frequency, sdof_step

    frequency = sdof_frequency()
    transient = sdof_step()
except ImportError:
    print("OpenSeesPy is not installed. No solver displacement was invented.")
else:
    print(f"opensees_period_s {frequency['period_s']:.10f}")
    print(f"opensees_half_m {transient['displacement_m']:.8f}")
    print(f"opensees_status {transient['status']}")
print("project finished: one oscillator, one refusal, no ground-motion suite")
'''


def figures_script() -> str:
    return '''"""Write two teaching figures. The Academy page does not run this file."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from academy_dyn.sdof import natural_period, undamped_free

root = Path(__file__).resolve().parents[2]
out = root / "samples"
out.mkdir(exist_ok=True)
period = natural_period()
times = [period * index / 200 for index in range(201)]
values = [undamped_free(time) for time in times]
figure, axis = plt.subplots(figsize=(6, 3))
axis.plot(times, values, color="#22d3ee")
axis.set_xlabel("time (s)")
axis.set_ylabel("displacement (m)")
axis.set_title("Undamped free vibration, analytical")
figure.tight_layout()
figure.savefig(out / "free_vibration.png", dpi=120)
plt.close(figure)
print(out / "free_vibration.png")
'''


def notebook(markdown: str, code: str) -> dict:
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "pygments_lexer": "ipython3"},
        },
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": [markdown + "\n"]},
            {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": [line + "\n" for line in code.splitlines()]},
        ],
    }


def write_half_sine() -> None:
    sys_path = str(ROOT / "python")
    if sys_path not in __import__("sys").path:
        __import__("sys").path.insert(0, sys_path)
    from academy_dyn.ground import checksum, csv_text, half_sine

    times = [index * 0.01 for index in range(21)]
    series = {"time_s": times, "acceleration_m_per_s2": [half_sine(time) for time in times]}
    text = csv_text(series)
    write("data/debug_half_sine.csv", text)
    digest = checksum(text)
    provenance = ROOT / "data" / "PROVENANCE.md"
    note = provenance.read_text(encoding="utf-8")
    line = f"SHA-256 of debug_half_sine.csv: {digest}."
    if digest not in note:
        note = note.rstrip() + "\n\n" + line + " The pulse amplitude is 0.5 m/s^2 and the duration is 0.2 s. It is not a recorded motion.\n"
        write("data/PROVENANCE.md", note)


def write_markdown() -> None:
    write("exercises/RUN.md", """# How to run the files

Work in `courses/09-structural-dynamics`. The Academy page does not run Python or OpenSeesPy.

## Educational checks

```bash
python -I exercises/free_vibration.py
python -I exercises/damping.py
python -I exercises/harmonic.py
python -I exercises/base_excitation.py
python -I exercises/spectrum.py
python -I exercises/signal.py
python -I exercises/shear.py
python -I exercises/modes.py
python -I exercises/participation.py
python -I exercises/combine.py
python -I exercises/rayleigh.py
python -I exercises/newmark.py
python -I exercises/hysteresis.py
python -I exercises/diaphragm.py
python -I solutions/hand_checks.py
python -I python/check_course.py
python -I project/run_project.py
python -m pytest
```

`python/examples/figures.py` needs Matplotlib and writes `samples/free_vibration.png`.

## Ground motion

`data/synthetic_modulated.csv` is synthetic. `data/debug_half_sine.csv` is a 0.2 s pulse. Read `data/PROVENANCE.md` before using either file. Neither file is a recorded earthquake.

## OpenSeesPy

Install it only for the solver script, as `ENVIRONMENT.md` describes. If the import fails, `project/run_project.py` says so and does not invent a displacement.
""")
    write("ENVIRONMENT.md", """# Installation

The educational checks use the Python standard library and the course package. They do not need OpenSeesPy. A solver block runs only when that package imports. A missing import is not a displacement.

## Python

The Academy tests use Python 3.12 in continuous integration. This machine's checked scientific stack, when those imports succeed, is recorded after a real import rather than guessed.

```bash
python -m pip install -r requirements.txt
```

The lower bounds match the other Academy courses that use the same libraries:

- numpy>=2.1
- scipy>=1.14
- matplotlib>=3.9
- pytest>=8.3

Course 08 recorded OpenSeesPy 3.8.0.0 on CPython 3.12. Use that generation for the solver scripts. The import is `openseespy.opensees`. One mode still needs `eigen -fullGenLapack`.

The package import of NumPy and SciPy is not required for the analytical exercises. SciPy is used by the optional generalised eigen check in pytest. Matplotlib is used by `python/examples/figures.py`.
""")
    write("tests/TOLERANCES.md", """# Tolerances

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.

A browser check and the Python snapshot may differ by 1e-8 plus 1e-9 times the larger magnitude. That band is for a shared formula, not for two different idealisations.

Hand values used as exact targets:

- Undamped half-period displacement: -0.01 m.
- Energy at release: 50 J.
- Resonant amplitude at zeta 0.05: 0.01 m. Amplification: 10.
- Constant-force displacement at half a period: 0.002 m.
- Shear static solution: 0.002 m and 0.003 m.
- Effective mass sum: 2000 kg.
- Flexible diaphragm: 0.00112 m and 0.00352 m. Rigid: 0.0016 m.
- Plastic residual from 0.02 m: 0.015 m.
- Refused demand: 3000 N unbalanced, and no displacement.

Mode 1 alone on the equal static forces sits about 0.065 mm above the 3 mm roof. The full modal sum matches 3 mm. The gap is required to be positive and below 0.1 mm.

Rayleigh damping is 0.05 at both anchor frequencies. At the geometric mean the gap from 0.05 is required to exceed 0.001 and stay below 0.02.

An OpenSees comparison, when the library imports, uses a relative tolerance of about 1e-6 on the shear frequencies and an absolute tolerance of 1e-5 m on the 20-step oscillator. A different frame idealisation is not given that tolerance.
""")
    write("verification/EVIDENCE.md", """# Evidence

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.

This course separates five claims.

Mathematical derivation. The lessons derive the scalar equation, the base-excited equation, the shear matrix, the eigenproblem, SRSS, CQC, the Rayleigh coefficients, and the Newmark updates. A derivation is not a test.

Code verification. `python -m pytest` and `node --test` compare the educational Python with closed forms and with the JavaScript twin. OpenSeesPy is compared only where the idealisation is the same truss or the same shear stack, and only when the package imports.

Numerical solution verification. The constant-force Newmark error is shown at 4, 20, and 80 steps. The central-difference stability limit is shown by one stable step and one unstable step. A falling error on a smooth linear force is not a certificate for a yielding step.

Physical validation. No experiment is reported. Agreement of two programs on one formula is not validation. A synthetic file is not a recorded earthquake.

Research reproduction. The diaphragm, diagrid, NiTi, and shell studies are not rerun. Design-code compliance is not claimed. One finished analysis is not a seismic assessment.

A refused plastic demand stays refused. Its displacement is not filled in.
""")


def main() -> None:
    from lesson_bodies import BODIES

    if len(BODIES) != 21:
        raise SystemExit(f"expected 21 lessons, found {len(BODIES)}")
    for index, body in enumerate(BODIES):
        filename = LESSONS[index][1]
        write(f"lessons/{filename}", lesson_page(index, body))
    for spec in LABS:
        write(f"labs/{spec[0]}", lab_page(*spec))
    write("index.html", index_page())
    write("questions.html", questions_page())
    write("applications.html", applications_page())
    write("prerequisites.html", prerequisites_page())
    write("assessment.html", assessment_page())
    write("oral.html", oral_page())
    for name, source in EXERCISES.items():
        write(f"exercises/{name}", source)
    write("solutions/hand_checks.py", hand_checks())
    write("project/run_project.py", project_script())
    write("python/examples/figures.py", figures_script())
    checks_code = "\n".join([
        "import runpy",
        "from pathlib import Path",
        "runpy.run_path(str(Path('exercises') / 'free_vibration.py'))",
        "runpy.run_path(str(Path('exercises') / 'shear.py'))",
        "print('notebook checks finished')",
        "",
    ])
    spectrum_code = "\n".join([
        "import sys",
        "sys.path.insert(0, 'python')",
        "from academy_dyn.sdof import harmonic_base_peaks",
        "peaks = harmonic_base_peaks(1.0, 0.05)",
        "print(peaks['psa_m_per_s2'], peaks['sa_m_per_s2'])",
        "if peaks['psa_m_per_s2'] == peaks['sa_m_per_s2']:",
        "    raise SystemExit('accelerations must differ')",
        "",
    ])
    write("notebooks/checks.ipynb", json.dumps(notebook("The Academy page does not run Python. These cells repeat two analytical checks.", checks_code), indent=2) + "\n")
    write("notebooks/spectrum.ipynb", json.dumps(notebook("The Academy page does not run Python. This cell separates pseudo-acceleration from absolute acceleration.", spectrum_code), indent=2) + "\n")
    write_markdown()
    write_half_sine()
    print("wrote course 09 pages")


if __name__ == "__main__":
    main()
