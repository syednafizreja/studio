"""Write the Course 14 pages. Run from any directory: python render_pages.py"""

from __future__ import annotations

from pathlib import Path

from lesson_text import CHECKS, LAB_CONTROLS, LABS, LESSONS, VIVAS

ROOT = Path(__file__).resolve().parents[1]


def reject(path: Path, text: str) -> None:
    if "\u2014" in text or "\u2013" in text:
        raise SystemExit(f"dash in {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def paras(items: list[str]) -> str:
    return "\n".join(f"<p>{item}</p>" for item in items)


def path_nav(current: str) -> str:
    rows = []
    for item in LESSONS:
        mark = ' aria-current="page"' if item["id"] == current else ""
        rows.append(
            f'<li><a href="{item["file"]}" data-id="{item["id"]}" title="{item["title"]}"{mark}>{item["id"]}</a></li>'
        )
    return "\n".join(rows)


def surface_scheme(body: str) -> str:
    if "data-lab=" in body or 'data-lesson="lab"' in body or 'class="course lab' in body:
        return "dark"
    return "light"


def page(title: str, body: str, css: str, style: str) -> str:
    scheme = surface_scheme(body)
    return f"""<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="{scheme}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="{style}">
  <link rel="stylesheet" href="{css}">
</head>
{body}
</html>
"""


def viva_block(item: dict) -> str:
    return f"""<details>
        <summary>{item["title"]}</summary>
        <p><strong>Examiner's intention.</strong> {item["intention"]}</p>
        <p><strong>Prerequisites.</strong> {item["prereq"]}</p>
        <p><strong>Technically sound model answer.</strong> {item["answer"]}</p>
        <p><strong>Mathematical or computational justification.</strong> {item["math"]}</p>
        <p><strong>Common weak answer.</strong> {item["weak"]}</p>
        <p><strong>Challenging follow-up.</strong> {item["follow"]}</p>
        <p><strong>Expected defence.</strong> {item["defence"]}</p>
      </details>"""


def check_form(item: dict) -> str:
    spec = CHECKS[item["id"]]
    radios = "".join(
        f'<label><input type="radio" name="answer" value="{value}" data-why="{why}"> {caption}</label>'
        for value, caption, why in spec["options"]
    )
    return f"""<form data-check="numeric" data-source="{spec["source"]}" data-tol="{spec["tol"]}" data-digits="{spec["digits"]}">
        <label>{spec["label"]} <input name="answer" inputmode="decimal"></label>
        <button type="submit">Check</button>
        <p class="check-result" role="status"></p>
      </form>
      <form class="check" data-check="choice" data-correct="{spec["correct"]}"><fieldset><legend>{spec["legend"]}</legend>{radios}</fieldset><button type="submit">Check</button><p class="check-result" role="status"></p></form>"""


def lesson_page(index: int) -> str:
    item = LESSONS[index]
    nav = path_nav(item["id"])
    if index > 0:
        prev = LESSONS[index - 1]
        previous = f'<a href="{prev["file"]}">Previous lesson</a>'
    else:
        previous = '<a href="../index.html">Course index</a>'
    if index < 20:
        nxt = LESSONS[index + 1]
        following = f'The next lesson is {nxt["title"]}.'
        nxt_link = f'<a href="{nxt["file"]}">Next lesson</a>'
    else:
        following = "This is the last lesson. The report is project/REPORT.md."
        nxt_link = '<a href="../project/REPORT.md">Open the report</a>'
    vivas = "\n".join(viva_block(VIVAS[n]) for n in item["vivas"])
    return f"""<body class="course" data-lesson="{item["id"]}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 14</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
    <nav aria-label="Lessons"><ol class="path">{nav}</ol></nav>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson {item["id"]}</p>
      <h1>{item["title"]}</h1>
      <p class="stand">{item["stand"]}</p>
      <p class="callout">This page does not run Python. It does not run pytest, Git, Docker, or GitHub Actions. Checks use the JavaScript twin of <code>python/check_course.py</code>. A mark stored under <code>academy-course-14</code> is not a certificate. Finishing the course does not make a later study reproducible.</p>
      <ul class="lesson-jump">
        <li><a href="#objectives">Objectives</a></li>
        <li><a href="#intuition">Intuition</a></li>
        <li><a href="#technical">Derivation</a></li>
        <li><a href="#engineering">Engineering</a></li>
        <li><a href="#worked">Worked example</a></li>
        <li><a href="#viva">Viva</a></li>
      </ul>
      <h2 id="objectives">Learning objectives</h2>
      {paras(item["objectives"])}
      <h2 id="previous">Required previous knowledge</h2>
      <p>Courses 01 to 13 are useful, especially a tested Python program from Course 02 and equilibrium of a beam from Course 05. You do not need to be a software developer. The classroom beam is not the Course 12 optimiser.</p>
      <h2 id="intuition">Intuition</h2>
      {paras(item["intuition"])}
      <h2 id="technical">Mathematical derivation</h2>
      {item["technical"]}
      <h2 id="engineering">Engineering and computational application</h2>
      {item["engineering"]}
      <h2 id="worked">Worked example</h2>
      {paras(item["worked"])}
      <h2 id="python">Python</h2>
      <p>{item["python"]} The page does not run that file. The JavaScript twin is <code>js/repro.js</code>.</p>
      <h2 id="experiment">Interactive experiment</h2>
      <p><a href="../labs/{item["lab"]}">{item["lab_name"]}</a>. The laboratory computes in the browser. It does not run Python, pytest, Git, Docker, or GitHub Actions. Change a control with the keyboard or a pointer. The readout states the unit. If the picture is missing, read the text under it.</p>
      <h2 id="practice">Practice</h2>
      {paras(item["practice"])}
      <h2 id="verification">Verification check</h2>
      {check_form(item)}
      <h2 id="mistakes">Common mistakes</h2>
      {paras(item["mistakes"])}
      <h2 id="viva">Viva questions</h2>
      {vivas}
      <p>The full bank is <a href="../questions.html">questions.html</a>. Each question uses the same seven parts.</p>
      <h2 id="research">Where this skill is used</h2>
      {paras(item["research"])}
      <h2 id="summary">Summary</h2>
      <p>{item["summary"]}</p>
      <h2 id="next">Next</h2>
      <p>{following}</p>
      <p><button type="button" id="mark-complete">Mark this lesson in this browser</button></p>
      <p>That mark stays in this browser under the key <code>academy-course-14</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>
      <p class="pager">{previous} {nxt_link}</p>
    </article>
  </main>
  <footer>
    <div class="sheet">
      <a href="../index.html">Course index</a>
      <a href="../exercises/RUN.md">How to run the files</a>
      <p>Educational text CC BY 4.0. Code MIT. Syed Nafiz Reja Hasib.</p>
    </div>
  </footer>
  <script type="module" src="../js/course.js"></script>
</body>
"""


def lab_page(lab: dict) -> str:
    return f"""<body class="course" data-lab="{lab["id"]}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 14</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Laboratory</p>
      <h1>{lab["title"]}</h1>
      <p class="stand">{lab["stand"]}</p>
      <p class="callout">This page does not run Python. It does not run pytest, Git, Docker, or GitHub Actions. The numbers come from <code>js/repro.js</code> or from the controls on this page. A browser picture is not the package run.</p>
      <noscript><p>Scripts are off. The classroom beam is an 8 m simple span with 12000 N/m. Each reaction is 48000 N and the midspan deflection is 8/525 m downward. Use the Python command in exercises/RUN.md for the real run.</p></noscript>
      <div class="controls">
        {LAB_CONTROLS[lab["id"]]}
      </div>
      <svg id="plot" class="svg-lab" viewBox="0 0 640 280" role="img" aria-label="{lab["title"]}"></svg>
      <p id="readout" class="step-readout" aria-live="polite"></p>
      <p><a href="../index.html">Back to the course</a></p>
    </article>
  </main>
  <script type="module" src="../js/labs.js"></script>
</body>
"""


def index_page() -> str:
    lessons = "\n".join(
        f'<li><a href="lessons/{item["file"]}">{item["id"]} {item["title"]}</a></li>' for item in LESSONS
    )
    labs = "\n".join(f'<li><a href="labs/{lab["file"]}">{lab["title"]}</a></li>' for lab in LABS)
    return f"""<body class="course">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">Course 14</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 14</p>
      <h1>Research Software and Reproducibility</h1>
      <p class="stand">A script that runs and draws a plausible curve is not yet a research result. Another person should be able to see the question, the inputs, the method, the environment, the command, the outputs, and the limits.</p>
      <p>Course 14 opens the first part of Pathway 10, Research software and reproducibility. The pathway is available now. The course introduces practices for a small computational experiment. It does not certify that every later project is reproducible, and it does not make you a professional software engineer. Pathway 09 is available now. Pathways 11 and 12 are available now as Courses 15 and 16. Publication is not offered here.</p>
      <svg class="flow" viewBox="0 0 920 72" role="img" aria-label="Research question, inputs, configuration, code, tests, execution, results, provenance, report">
        <title>Workflow</title>
        <rect x="4" y="16" width="90" height="40" fill="none" stroke="#22d3ee"></rect>
        <text x="49" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Question</text>
        <rect x="106" y="16" width="70" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="141" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Inputs</text>
        <rect x="188" y="16" width="100" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="238" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Configuration</text>
        <rect x="300" y="16" width="60" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="330" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Code</text>
        <rect x="372" y="16" width="60" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="402" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Tests</text>
        <rect x="444" y="16" width="80" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="484" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Execution</text>
        <rect x="536" y="16" width="70" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="571" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Results</text>
        <rect x="618" y="16" width="90" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="663" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Provenance</text>
        <rect x="720" y="16" width="70" height="40" fill="none" stroke="#ecebe8"></rect>
        <text x="755" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Report</text>
      </svg>
      <h2>The classroom experiment</h2>
      <p>The model is a simply supported Euler-Bernoulli beam, span 8 m, uniform load 12000 N/m downward, modulus 210 GPa, second moment 0.0002 m^4 given as an input, depth 0.3 m. Self-weight is omitted. Each reaction is 48000 N. The midspan moment is 96000 N m. The extreme-fibre stress is 72 MPa. The downward midspan deflection is 8/525 m. A seeded sample varies the load and the modulus. This is not the Course 12 rectangular beam, not a finite-element model, and not a measured structure.</p>
      <h2>Lessons</h2>
      <ol>{lessons}</ol>
      <h2>Laboratories</h2>
      <ol>{labs}</ol>
      <h2>Also in this course</h2>
      <ul>
        <li><a href="assessment.html">Assessment</a></li>
        <li><a href="questions.html">Oral questions</a></li>
        <li><a href="applications.html">What this course does not rerun</a></li>
        <li><a href="project/RUBRIC.md">Capstone rubric</a></li>
        <li><a href="project/CHECKLIST.md">Reproducibility checklist</a></li>
        <li><a href="project/REPORT.md">Technical report</a></li>
        <li><a href="exercises/RUN.md">How to run the package</a></li>
        <li><a href="ENVIRONMENT.md">Environment</a></li>
        <li><a href="verification/SOURCE_MAP.md">References</a></li>
      </ul>
    </article>
  </main>
</body>
"""


def questions_page() -> str:
    blocks = []
    for number, item in enumerate(VIVAS, start=1):
        blocks.append(f"<h2>Question {number}. {item['title']}</h2>\n{viva_block(item)}")
    body = f"""<body class="course">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head"><a class="mark" href="../../index.html">Academy</a><a class="mark" href="index.html">Course 14</a></header>
  <main id="main"><article class="sheet">
    <h1>Oral questions</h1>
    <p>There are {len(VIVAS)} questions. A mark under <code>academy-course-14</code> is not a grade. These answers are a defence of reasoning, not a certificate.</p>
    {"".join(blocks)}
  </article></main>
</body>"""
    return page("Course 14 questions", body, "css/course.css", "../../src/style.css")


def assessment_page() -> str:
    body = """<body class="course">
  <header class="course-head"><a class="mark" href="../../index.html">Academy</a><a class="mark" href="index.html">Course 14</a></header>
  <main id="main"><article class="sheet">
    <h1>Assessment</h1>
    <p>This page does not run Python. It does not run pytest, Git, Docker, or GitHub Actions. A browser mark is not the assessment.</p>
    <h2>Written</h2>
    <p>Answer in your own words. Then open the model.</p>
    <details><summary>Why is a matching SHA-256 not a proof that the beam model is correct?</summary>
      <p><strong>Model answer.</strong> SHA-256 maps bytes to a digest. If two files have the same digest, those bytes match under that function for any practical purpose. The digest does not know whether the load is the load that was applied on site, whether shear deformation should have been included, or whether 5 w L^4 / (384 EI) was the right closed form. Verification compares the program with an independent calculation. Validation compares the model with the physical question. The hash does neither.</p>
    </details>
    <details><summary>A colleague changes the seed and the midspan deflection of the deterministic case stays 8/525 m. Have they broken reproducibility?</summary>
      <p><strong>Model answer.</strong> The deterministic case does not use the seed. The samples do. Reproducibility of the sample file requires the same seed, the same generator, and the same count. Changing the seed and still expecting the old samples.csv is a different experiment. Leaving the seed unrecorded, so that a later run cannot recover the samples, is the reproducibility failure.</p>
    </details>
    <h2>Practical</h2>
    <p>From the course directory run <code>python -I python/run_cli.py --config data/beam.json --outdir project/run</code>. Run it twice. Compare <code>results.json</code> and compare the <code>run</code> object in the two manifests. Then change only <code>seed</code> and explain which files must change.</p>
    <h2>Audit</h2>
    <p>Use <a href="labs/audit.html">the audit laboratory</a> and <a href="project/CHECKLIST.md">the checklist</a>. Name one missing item as a failure of reproducibility, one check as verification, and one claim the bundle cannot make about a real beam.</p>
    <h2>Capstone</h2>
    <p>The rubric is <a href="project/RUBRIC.md">project/RUBRIC.md</a>. The report is <a href="project/REPORT.md">project/REPORT.md</a>.</p>
  </article></main>
</body>"""
    return page("Course 14 assessment", body, "css/course.css", "../../src/style.css")


def applications_page() -> str:
    body = """<body class="course">
  <header class="course-head"><a class="mark" href="../../index.html">Academy</a><a class="mark" href="index.html">Course 14</a></header>
  <main id="main"><article class="sheet">
    <h1>Classroom model and source studies</h1>
    <p>This page does not run Python. This course does not rerun the research repositories. Completing it is not a claim that a study has been reproduced. Pathway 10 is available now. It is not open as a completed research-software qualification.</p>
    <h2>Classroom model</h2>
    <p>The beam lives in <code>python/academy_repro</code>. Span 8 m. Uniform load 12000 N/m. Second moment 0.0002 m^4 as an input. Self-weight omitted. It is not a validated structure.</p>
    <h2>Source implementation</h2>
    <p>Diaphragm, ShellBench, ShellForm, Ribs, Diagrid, and ShellLab stay in their own repositories. This course does not import them and does not copy their solvers. Naming them is not opening those studies.</p>
    <p>It is not open as a publication course. Pathway 11 stays planned.</p>
  </article></main>
</body>"""
    return page("Course 14 sources", body, "css/course.css", "../../src/style.css")


def main() -> None:
    if len(VIVAS) < 50:
        raise SystemExit(f"need at least 50 vivas, have {len(VIVAS)}")
    for index, item in enumerate(LESSONS):
        reject(ROOT / "lessons" / item["file"], page(item["title"], lesson_page(index), "../css/course.css", "../../../src/style.css"))
    for lab in LABS:
        reject(ROOT / "labs" / lab["file"], page(lab["title"], lab_page(lab), "../css/course.css", "../../../src/style.css"))
    reject(ROOT / "index.html", page("Research Software and Reproducibility", index_page(), "css/course.css", "../../src/style.css"))
    reject(ROOT / "questions.html", questions_page())
    reject(ROOT / "assessment.html", assessment_page())
    reject(ROOT / "applications.html", applications_page())


if __name__ == "__main__":
    main()
