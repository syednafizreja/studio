"""Write Course 13 pages. Numbers come from the snapshot, not from a second formula."""

from __future__ import annotations

import json
from pathlib import Path

from academy_lca.classroom import snapshot

ROOT = Path(__file__).resolve().parents[1]
VALUES = snapshot()


def n(key: str, digits: int = 3) -> str:
    return f"{VALUES[key]:.{digits}f}"


def reject(path: Path, text: str) -> None:
    if "\u2014" in text or "\u2013" in text:
        raise SystemExit(f"dash in {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


LESSONS = [
    ("00", "00-meaning.html", "What does sustainable engineering mean?"),
    ("01", "01-lifecycle.html", "Life-cycle thinking"),
    ("02", "02-functional-unit.html", "Functional units and reference study periods"),
    ("03", "03-boundaries.html", "Goal, scope, and system boundaries"),
    ("04", "04-epd.html", "Environmental Product Declarations"),
    ("05", "05-metrics.html", "Carbon metrics and units"),
    ("06", "06-a1a3.html", "Product-stage carbon: A1-A3"),
    ("07", "07-a4a5.html", "Transport and construction: A4-A5"),
    ("08", "08-use.html", "Use stage: B modules"),
    ("09", "09-end-of-life.html", "End-of-life and Module D"),
    ("10", "10-quantities.html", "Structural quantities and bill of materials"),
    ("11", "11-concrete.html", "Reinforced-concrete structures"),
    ("12", "12-steel.html", "Steel and composite structures"),
    ("13", "13-timber.html", "Timber, FRP, and alternative materials"),
    ("14", "14-equivalence.html", "Structural systems and functional equivalence"),
    ("15", "15-quality.html", "Environmental data quality and uncertainty"),
    ("16", "16-monte-carlo.html", "Uncertainty propagation and Monte Carlo LCA"),
    ("17", "17-sensitivity.html", "Sensitivity and scenario analysis"),
    ("18", "18-optimisation.html", "Carbon and structural optimisation"),
    ("19", "19-studies.html", "Reading real structural-carbon studies"),
    ("20", "20-project.html", "Integrated project: life-cycle carbon assessment of a structural system"),
]

LABS = [
    ("functional.html", "functional", "Functional-unit and reference-period explorer", "Change the two masses. The per-kilogram ranking and the member ranking are both calculated."),
    ("boundary.html", "boundary", "System-boundary explorer", "Change the boundary. The winner is recalculated. Folding Module D is labelled as not the result."),
    ("modules.html", "modules", "Life-cycle module breakdown", "Change the haul distance. Each module changes or stays according to the formula."),
    ("epd.html", "epd", "EPD reading and declared-unit converter", "Convert a per-tonne factor to a per-kilogram factor and scale a quantity. The number you type is not an EPD."),
    ("quantities.html", "quantities", "Material quantity and bill-of-materials calculator", "Change breadth, depth, bar area, and steel area. Masses and volume are recalculated."),
    ("a1a3.html", "a1a3", "A1-A3 carbon calculator", "Change the quantity and the factor. The product is A1-A3 only."),
    ("transport.html", "transport", "A4 transport scenario explorer", "Change mass and distance. A4 uses the synthetic 120 gCO2e per tonne-kilometre."),
    ("replacement.html", "replacement", "Maintenance and replacement calculator", "Change the study period and the coating life. The replacement count and B4 change."),
    ("end-of-life.html", "end-of-life", "End-of-life and Module D scenario explorer", "Change the mass. C and D are shown apart, and the folded number is labelled."),
    ("inventory.html", "inventory", "Reinforced-concrete versus steel inventory explorer", "Change the sections. A1-A3 is recalculated from the synthetic factors."),
    ("equivalence.html", "equivalence", "Structural functional-equivalence explorer", "Change area, second moment, and extreme-fibre distance. An infeasible section is refused even when its carbon is lower."),
    ("monte-carlo.html", "monte-carlo", "Monte Carlo embodied-carbon uncertainty laboratory", "Change the draw count and sigma. This generator is not NumPy."),
    ("sensitivity.html", "sensitivity", "Carbon sensitivity and break-even explorer", "Change the steel factor and the distance. The readout names which feasible member is lower."),
    ("tradeoff.html", "tradeoff", "Multi-objective structural carbon versus performance laboratory", "Change the depth of a rectangular sweep. Infeasible depths stay marked even when they use less carbon."),
]


def path_nav(current: str) -> str:
    items = []
    for idn, file, title in LESSONS:
        mark = ' aria-current="page"' if idn == current else ""
        items.append(f'<li><a href="{file}" data-id="{idn}" title="{title}"{mark}>{idn}</a></li>')
    return "\n".join(items)


def surface_scheme(body: str) -> str:
    if "data-lab=" in body or 'data-lesson="lab"' in body or 'class="course lab' in body:
        return "dark"
    return "light"


def shell(title: str, body: str, lesson: str, depth: str) -> str:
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
  <link rel="stylesheet" href="{depth}src/style.css">
  <link rel="stylesheet" href="{depth}courses/13-sustainable-engineering/css/course.css">
</head>
{body}
</html>
"""


def lesson_page(index: int) -> str:
    idn, file, title = LESSONS[index]
    text = BODIES[idn]
    nav = path_nav(idn)
    nxt = ""
    if index < 20:
        nid, nfile, ntitle = LESSONS[index + 1]
        nxt = f'<p class="pager"><a href="{nfile}">Next lesson</a></p>'
        following = f"The next lesson is {ntitle}."
    else:
        following = "This is the last lesson. The report is project/REPORT.md."
    prev = "Courses 01 to 12, especially statics and the idea from Course 12 that a lower objective outside the feasible set is not a design."
    return f"""<body class="course" data-lesson="{idn}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 13</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
    <nav aria-label="Lessons"><ol class="path">{nav}</ol></nav>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson {idn}</p>
      <h1>{title}</h1>
      <p class="stand">{text["stand"]}</p>
      <p class="callout">This page does not run Python. Checks use the JavaScript twin of <code>python/check_course.py</code>. The page does not run OpenSees, OpenLCA, or Brightway. A mark stored under <code>academy-course-13</code> is not a certificate.</p>
      <ul class="lesson-jump">
        <li><a href="#objectives">Objectives</a></li>
        <li><a href="#intuition">Intuition</a></li>
        <li><a href="#technical">Derivation</a></li>
        <li><a href="#engineering">Engineering</a></li>
        <li><a href="#worked">Worked example</a></li>
        <li><a href="#viva">Viva</a></li>
      </ul>
      <h2 id="objectives">Learning objectives</h2>
      {text["objectives"]}
      <h2 id="previous">Required previous knowledge</h2>
      <p>{prev}</p>
      <h2 id="intuition">Intuition</h2>
      {text["intuition"]}
      <h2 id="technical">Mathematical derivation</h2>
      {text["technical"]}
      <h2 id="engineering">Engineering and computational application</h2>
      {text["engineering"]}
      <h2 id="worked">Worked example</h2>
      {text["worked"]}
      <h2 id="python">Python</h2>
      <p>{text["python"]} The page does not run that file. The JavaScript twin is <code>js/lca.js</code>.</p>
      <h2 id="experiment">Interactive experiment</h2>
      <p><a href="../labs/{text["lab"]}">{text["lab_name"]}</a> computes the same class of relation in JavaScript. It does not run Python, OpenSees, OpenLCA, or Brightway. Change a number with the keyboard or a pointer. The readout states the unit.</p>
      <h2 id="practice">Practice</h2>
      {text["practice"]}
      <h2 id="verification">Verification check</h2>
      {text["check"]}
      <h2 id="mistakes">Common mistakes</h2>
      {text["mistakes"]}
      <h2 id="viva">Viva questions</h2>
      <details>
        <summary>{text["viva_title"]}</summary>
        {text["viva"]}
      </details>
      <p>The full bank is <a href="../questions.html">questions.html</a>. Forty-six questions use the same seven parts.</p>
      <h2 id="research">Where this skill is used</h2>
      {text["research"]}
      <h2 id="summary">Summary</h2>
      {text["summary"]}
      <h2 id="next">Next</h2>
      <p>{following}</p>
      <p><button type="button" id="mark-complete">Mark this lesson in this browser</button></p>
      <p>That mark stays in this browser under the key <code>academy-course-13</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>
      {nxt}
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


def check(source: str, label: str, tol: str, digits: str, correct: str, options: list[tuple[str, str, str]]) -> str:
    radios = "".join(
        f'<label><input type="radio" name="answer" value="{value}" data-why="{why}"> {caption}</label>'
        for value, caption, why in options
    )
    return f"""<form data-check="numeric" data-source="{source}" data-tol="{tol}" data-digits="{digits}">
        <label>{label} <input name="answer" inputmode="decimal"></label>
        <button type="submit">Check</button>
        <p class="check-result" role="status"></p>
      </form>
      <form class="check" data-check="choice" data-correct="{correct}"><fieldset><legend>Choose the statement the calculation supports.</legend>{radios}</fieldset><button type="submit">Check</button><p class="check-result" role="status"></p></form>"""


def viva(title: str, intention: str, answer: str, follow: str) -> tuple[str, str]:
    body = f"""<p><strong>Examiner's intention.</strong> {intention}</p>
        <p><strong>Prerequisites.</strong> A functional unit, a boundary, and a factor with a source.</p>
        <p><strong>Technically sound model answer.</strong> {answer}</p>
        <p><strong>Mathematical or computational justification.</strong> The classroom numbers are in the snapshot. Repeat the formula before you repeat the total.</p>
        <p><strong>Common weak answer.</strong> Naming a material as always lower carbon.</p>
        <p><strong>Challenging follow-up.</strong> {follow}</p>
        <p><strong>Expected defence.</strong> State the functional unit, the modules, and the check that can reject a lower number.</p>"""
    return title, body


def build_bodies() -> dict[str, dict[str, str]]:
    v00 = viva(
        "Why is carbon per kilogram not enough to compare two structural systems?",
        "The examiner wants the functional unit, not a material slogan.",
        f"Concrete at {n('concrete_per_kg', 4)} kgCO2e/kg is lower than steel at {n('steel_per_kg', 1)} kgCO2e/kg, and the steel member A-to-C of {n('steel_a_to_c', 2)} kgCO2e is lower than the concrete member at {n('rc_a_to_c', 2)} kgCO2e. Both statements use synthetic factors. Only the second answers the member.",
        "Halve the steel span and keep the concrete span. Which comparison did you just break?",
    )
    v02 = viva(
        "What is the difference between a declared unit and a functional unit?",
        "The examiner wants the unit on the factor kept apart from the unit of the decision.",
        "A declared unit is the basis of a factor, such as 1 kg or 1 m3. The functional unit here is one 6 m member carrying 20 kN/m plus self-weight for 50 years and passing the classroom checks. Scaling a declared unit does not create that function.",
        "The declared unit changes from 1 kg to 1 tonne. Which totals change, and which decision should not?",
    )
    v06 = viva(
        "What is the difference between A1-A3 and whole-life carbon?",
        "The examiner wants the modules named.",
        f"Steel A1-A3 is {n('steel_a1a3', 1)} kgCO2e. The reported A-to-C sum is {n('steel_a_to_c', 2)} kgCO2e and still omits operational energy, a split of C1 to C4, and Module D. A1-A3 is not that wider account, and the wider account here is still not a building LCA.",
        "Add a large equal operational term to both members. What happens to the difference, and what happens to the percentage gap?",
    )
    v09 = viva(
        "Why should Module D be reported separately?",
        "The examiner wants to know whether a credit was subtracted in silence.",
        f"Steel Module D is {n('steel_d', 2)} kgCO2e. Folding it would report {n('steel_if_d_folded', 2)} kgCO2e. The course reports {n('steel_a_to_c', 2)} kgCO2e and keeps D beside it. A benefit beyond the boundary is not a negative life inside the boundary.",
        "Someone adds D into the total and the total becomes smaller than A1-A3. What must you ask before you accept it?",
    )
    v20 = viva(
        "How would you defend the comparison to a structural engineering professor?",
        "The examiner wants the decision, the refusal, and the limit.",
        f"Both reference members pass the classroom checks. Steel A-to-C is lower under the synthetic factors at 80 km and at 800 km. The light section at {n('light_a_to_c', 2)} kgCO2e is lower still and fails stress and deflection, so it is not the design. The ranking reverses if the steel factor rises past {n('break_even_steel_factor', 3)} kgCO2e/kg. No EPD was opened, and this is not a building LCA.",
        "The professor replaces both synthetic factors with two EPDs that use different PCR and different years. What part of the defence survives?",
    )
    common_py = "academy_lca.classroom.snapshot returns the same dictionary the check uses."
    rows = {
        "00": dict(stand="A low-carbon kilogram is not yet a low-carbon structure. Safety, durability, and function stay in the decision.",
                   objectives="<ul><li>Separate environmental impact, carbon, resource use, durability, and structural safety.</li><li>Refuse a material ranking that has no functional unit.</li></ul>",
                   intuition=f"<p>A kilogram of the teaching concrete carries {n('concrete_per_kg', 4)} kgCO2e. A kilogram of the teaching steel carries {n('steel_per_kg', 1)}. The concrete kilogram looks better. The members that do the same job do not follow that order.</p><p>Durability and safety are not carbon. A section that fails a stress check is not a sustainable design, however small its inventory.</p>",
                   technical="<p>Impact is not one number. For this course the reported indicator is a teaching fossil GWP, written kgCO2e, and it is not EN 15804 GWP-total. Resource use, toxicity, and land use are outside the sum.</p><p>The comparison that matches the question is member A-to-C, after a pass-fail structural check. Per-kilogram GWP is a different question.</p>",
                   engineering="<p>The functional unit is one simply supported member, span 6 m, live load 20 kN/m plus self-weight, classroom stress and deflection limits, study period 50 years. Nothing here is a code combination.</p>",
                   worked=f"<p>Synthetic concrete per kilogram {n('concrete_per_kg', 4)}. Synthetic steel per kilogram {n('steel_per_kg', 1)}. Member A-to-C: steel {n('steel_a_to_c', 2)} kgCO2e, reinforced concrete {n('rc_a_to_c', 2)} kgCO2e. The per-kilogram order and the member order disagree. Both factors are synthetic.</p>",
                   python=common_py, lab="functional.html", lab_name="Functional-unit explorer",
                   practice="<ol><li>State the functional unit in one sentence that includes span, load, and period.</li><li>Say which ranking would change if the steel member needed fire protection that the inventory omits.</li></ol>",
                   check=check("concrete_per_kg", "Synthetic concrete factor in kgCO2e per kg.", "1e-6", "4", "member", [
                       ("member", "The member ranking.", "The functional unit is the member, and the two rankings disagree."),
                       ("kilogram", "The per-kilogram ranking.", "That ranking answers a different question."),
                       ("either", "Either ranking, they always agree.", "They disagree for these synthetic factors."),
                   ]),
                   mistakes="<ul><li>Treating kgCO2e/kg as a structural result.</li><li>Calling a synthetic factor an industry average.</li></ul>",
                   viva_title=v00[0], viva=v00[1],
                   research="<p>ShellBench reports an A1-A3 screening count per square metre of floor. That is not this member, and this course does not rerun it. See <a href=\"../applications.html\">applications.html</a>.</p>",
                   summary=f"<p>Sustainable structural design keeps function and safety in the same sentence as carbon. Here the member order is not the kilogram order, and the light section at {n('light_a1a3', 1)} kgCO2e of A1-A3 is not acceptable.</p>"),
        "01": dict(stand="Cradle-to-gate, cradle-to-site, cradle-to-grave, and beyond the boundary are different accounts.",
                   objectives="<ul><li>Name the life cycle of a product, a building, and a member.</li><li>Keep a beyond-boundary credit out of the grave total.</li></ul>",
                   intuition="<p>A product leaves a factory, moves, is built in, is maintained, and is taken down. Stopping at the factory gate is a real account. It is not the whole story, and adding a recycling credit into that story changes the story.</p>",
                   technical="<p>Cradle-to-gate stops at the factory. Cradle-to-site adds transport. Cradle-to-grave adds construction, use, and end of life. Beyond the boundary is Module D. This course reports A to C and places D beside it.</p>",
                   engineering="<p>The teaching member is not a building. Operational energy of a building is a different system. Do not borrow a building total and call it this beam.</p>",
                   worked=f"<p>Steel A-to-C is {n('steel_a_to_c', 2)} kgCO2e. Module D is {n('steel_d', 2)} kgCO2e. The grave account does not include that credit.</p>",
                   python=common_py, lab="modules.html", lab_name="Module breakdown",
                   practice="<ol><li>Say which modules a cradle-to-gate number cannot contain.</li><li>Explain why a building operational bill is not B4.</li></ol>",
                   check=check("steel_d", "Steel Module D in kgCO2e. Keep the sign.", "1e-2", "2", "beside", [
                       ("beside", "Report D beside A to C.", "The credit is outside the reported sum."),
                       ("inside", "Subtract D and publish one negative-looking total.", "That hides the boundary."),
                       ("drop", "Drop D and also drop C without saying so.", "An omission has to be stated."),
                   ]),
                   mistakes="<ul><li>Calling A1-A3 a whole-life result.</li><li>Subtracting D because the cell is negative.</li></ul>",
                   viva_title="Which boundary is cradle-to-gate?",
                   viva=viva("Which boundary is cradle-to-gate?", "The examiner wants the gate named.", "Cradle-to-gate is the product stage, A1-A3 in the module language used on EPDs. Transport to the teaching site is already outside it.", "The factory buys recycled scrap. Does that automatically make the result cradle-to-grave?")[1],
                   research="<p>The diagrid function docstring that was read assesses A1-A3 and a specified single-event repair. That is not a grave account of a building. This course does not rerun it.</p>",
                   summary="<p>Name where the account stops. A gate, a site, a grave, and a credit beyond the grave are four statements.</p>"),
    }
    # The remaining lessons are filled by the same shape below.
    extra = _rest(common_py, v02, v06, v09, v20)
    rows.update(extra)
    return rows


def _rest(common_py: str, v02, v06, v09, v20) -> dict:
    def block(**kwargs):
        return kwargs

    return {
        "02": block(stand="A declared unit scales a factor. A functional unit defines the job.",
                    objectives="<ul><li>Distinguish declared unit, functional unit, reference service life, and study period.</li><li>Refuse a comparison of 1 kg of steel with 1 kg of concrete as a structural alternative.</li></ul>",
                    intuition="<p>One kilogram of steel and one kilogram of concrete do not span 6 m. The job is the span, the load, the supports, the deflection limit, and the years.</p>",
                    technical=f"<p>Declared unit of the steel factor: 1 kg. Declared unit of the concrete factor: 1 m3. Functional unit: one member, 6 m, 20 kN/m live plus self-weight, 50 years. Reference service life of the coating is 25 years, so the study period contains {n('replacements_coating', 0)} replacement.</p>",
                    engineering="<p>Functional equivalence also needs strength and serviceability. The classroom limits are not code allowables. They are still the gate for this comparison.</p>",
                    worked=f"<p>Study period {n('study_years', 0)} years. Span {n('span_m', 0)} m. A 1 kg comparison never reaches those two numbers.</p>",
                    python=common_py, lab="functional.html", lab_name="Functional-unit explorer",
                    practice="<ol><li>Write the declared unit of SYN-CONC-A1A3.</li><li>Write the functional unit without using the word carbon.</li></ol>",
                    check=check("span_m", "Span of the functional unit, in metres.", "1e-9", "0", "job", [
                        ("job", "The 6 m member and its checks.", "That is the functional unit."),
                        ("kg", "One kilogram.", "That is a declared unit."),
                        ("building", "The whole building for 50 years.", "This inventory is one member."),
                    ]),
                    mistakes="<ul><li>Comparing declared units as if they were alternatives.</li><li>Letting the study period differ between the two members.</li></ul>",
                    viva_title=v02[0], viva=v02[1],
                    research="<p>ShellBench's functional reading on the homepage is per square metre of floor, A1-A3, one slab per building. A different function. This course does not rerun that count.</p>",
                    summary="<p>If the function changes, the ranking is allowed to change. Say the function before you say the winner.</p>"),
        "03": block(stand="A boundary is a list of what is inside. Change the list and the ranking can change.",
                    objectives="<ul><li>Draw a boundary and name the exclusions.</li><li>Show a ranking that reverses when the question changes from per kilogram to per member.</li></ul>",
                    intuition="<p>Cut-off and allocation decide which burdens stay with this product. This course does not apply a hidden allocation rule. It states a small process list and refuses anything not on the list.</p>",
                    technical=f"<p>Inside: A1-A3, A4, an A5 waste allowance, B4 for the steel coating, and one C term. Outside: operational energy, formwork, connections, fire protection, a split of C1 to C4, and Module D. The per-kilogram order and the member order already disagree, so ranking_reversed is {n('ranking_reversed', 0)}.</p>",
                    engineering="<p>A cut-off that drops a heavy protective layer can reverse a real project. Here the reversal on display is the kilogram versus the member. Distance out to 800 km does not reverse this pair.</p>",
                    worked=f"<p>At 80 km, steel {n('steel_a_to_c', 2)} and concrete {n('rc_a_to_c', 2)}. At 800 km, steel {n('steel_a_to_c_800km', 2)} and concrete {n('rc_a_to_c_800km', 2)}. Steel stays lower. The kilogram comparison still points the other way.</p>",
                    python=common_py, lab="boundary.html", lab_name="Boundary explorer",
                    practice="<ol><li>List three processes this inventory excludes.</li><li>Say whether excluding them is conservative for the steel member. The honest answer may be that you cannot tell.</li></ol>",
                    check=check("ranking_reversed", "1 if the per-kilogram order and the member order disagree, else 0.", "1e-9", "0", "reversal", [
                        ("reversal", "The two questions disagree.", "Concrete is lower per kilogram. Steel is lower per member."),
                        ("same", "Both questions pick concrete.", "The member total does not."),
                        ("distance", "Hauling 800 km reverses the member ranking.", "It does not, for these factors."),
                    ]),
                    mistakes="<ul><li>Drawing a boundary after you have seen which option wins.</li><li>Calling an exclusion zero without a sentence.</li></ul>",
                    viva_title="How can a boundary change reverse a ranking?",
                    viva=viva("How can a boundary change reverse a ranking?", "The examiner wants an example, not a slogan.", "The synthetic per-kilogram order prefers concrete. The member A-to-C order prefers steel. Same factors, different boundary of the question.", "Add a fire board only to the steel member, with no factor in this dataset. What do you refuse to conclude?")[1],
                    research="<p>The ribs report states an A1-A3 concrete factor and says equal volume is equal carbon inside that boundary. Reinforcement is excluded there. This course does not copy 0.120 into the capstone.</p>",
                    summary="<p>Write the boundary before the ranking. A reversal is a finding about the boundary, not a nuisance.</p>"),
        "04": block(stand="An EPD is a product declaration under stated rules. It is not a building result.",
                    objectives="<ul><li>Read the identifier, operator, PCR, declared unit, geography, validity, indicator, and modules.</li><li>Refuse to treat a missing EPD as a generic truth.</li></ul>",
                    intuition="<p>Two steel EPDs can differ because the mill, the scrap share, the electricity, and the year differ. A single steel factor is a claim that those differences do not matter. This course does not make that claim.</p>",
                    technical="<p>EN 15804:2012+A2:2019 is the core PCR still cited by public abstracts of EN 15978:2026. The full text was not read. It is paywalled. An EPD that covers A1-A3 cannot be added to a whole-life total without the missing modules.</p>",
                    engineering="<p>No product EPD PDF was opened for the capstone. The factors are synthetic and labelled. A programme operator, a validity date, and a geography are therefore unspecified on purpose.</p>",
                    worked=f"<p>SYN-STEEL-A1A3 is {n('steel_per_kg', 1)} kgCO2e/kg, modules A1-A3, synthetic, geography unspecified. That sentence is the EPD-shaped record. It is not an EPD.</p>",
                    python="academy_lca.epd lists the fields and converts a per-tonne factor by dividing by 1000.",
                    lab="epd.html", lab_name="Declared-unit converter",
                    practice="<ol><li>List six fields you would refuse to skip on a real EPD.</li><li>Say what you do if the validity date has passed.</li></ol>",
                    check=check("steel_per_kg", "Teaching steel factor in kgCO2e/kg.", "1e-9", "1", "notepd", [
                        ("notepd", "A synthetic factor, not an EPD.", "The source text says synthetic."),
                        ("epd", "A current EPD for all structural steel.", "No such document was opened."),
                        ("building", "A building LCA result.", "A product factor is not a building."),
                    ]),
                    mistakes="<ul><li>Mixing GWP-total with a fossil-only indicator and not saying so.</li><li>Using an EPD from another country as if the grid were the same.</li></ul>",
                    viva_title="What makes an EPD suitable or unsuitable for a particular project?",
                    viva=viva("What makes an EPD suitable or unsuitable for a particular project?", "The examiner wants representativeness.", "Geography, technology, date, PCR, declared unit, and modules have to match the project question. A mismatch can still be used as a sensitivity, if it is labelled.", "Two EPDs for reinforcement differ by a factor of two. Which number do you put in the base case?")[1],
                    research="<p>The diagrid file assigns 1.55 kgCO2e/kg. The lines read do not name an EPD. That absence is part of the reading.</p>",
                    summary="<p>Read the EPD as a bounded product statement. Do not promote it to a building, and do not invent one when the PDF was not opened.</p>"),
        "05": block(stand="GWP is a sum of quantity times a compatible factor. Units that do not match are a refusal, not a rounding.",
                    objectives="<ul><li>Compute a line only when the units make kgCO2e.</li><li>Catch a double count and a factor-of-1000 error.</li></ul>",
                    intuition="<p>Multiplying a cubic metre by a per-kilogram factor is not conservative. It is a different physical claim. The code raises.</p>",
                    technical="<p>GWP equals the sum of Q_i times EF_i. Pairs that close are kg with kgCO2e/kg, m3 with kgCO2e/m3, and kg times km with kgCO2e per kg-km. A per-tonne factor divides by 1000 to become per kilogram. A negative factor is refused unless it is Module D.</p>",
                    engineering=f"<p>Steel A1-A3 is mass times 2. Concrete A1-A3 is volume times 350 plus bar mass times 1.5. Adding those lines is legitimate. Adding them again as a per-kilogram average would double count.</p>",
                    worked=f"<p>Steel mass {n('steel_mass_kg', 2)} kg times 2 gives A1-A3 {n('steel_a1a3', 1)} kgCO2e, which is {n('steel_a1a3', 1)} / 1000 tonnes.</p>",
                    python="academy_lca.units.product refuses a mismatched pair and a negative ordinary factor.",
                    lab="a1a3.html", lab_name="A1-A3 calculator",
                    practice="<ol><li>Convert 2000 kgCO2e/t to kgCO2e/kg by hand.</li><li>Explain why the concrete volume must not also be multiplied by the per-kilogram concrete equivalent.</li></ol>",
                    check=check("steel_a1a3", "Steel A1-A3 in kgCO2e.", "1e-2", "1", "once", [
                        ("once", "Count the steel mass once.", "A second per-kilogram pass would double it."),
                        ("twice", "Add the line and the same mass again for safety.", "That is a double count."),
                        ("m3", "Multiply the steel mass by the concrete per-cubic-metre factor.", "The units do not match."),
                    ]),
                    mistakes="<ul><li>Forgetting the 1000 between tonnes and kilograms.</li><li>Adding Module D inside the ordinary sum.</li></ul>",
                    viva_title="When is a generic emission factor acceptable?",
                    viva=viva("When is a generic emission factor acceptable?", "The examiner wants the decision the factor is fit for.", "A labelled generic or synthetic factor can teach a method or screen a ranking when the gap is large compared with the uncertainty. It cannot support a product claim or a code submission.", "The gap between the two members is smaller than the range you believe the factors could take. What sentence is still allowed?")[1],
                    research="<p>ShellBench records HRB400 as 2340 kgCO2e/t in its CSV. Dividing by 1000 is a unit change, not permission to drop that number into this capstone.</p>",
                    summary="<p>Write the unit on both sides of the multiplication. If they do not close, stop.</p>"),
        "06": block(stand="A1 to A3 is raw material, transport to the manufacturer, and manufacturing. It is not the building.",
                    objectives="<ul><li>Build a traceable inventory of placed material.</li><li>Keep A1-A3 distinct from A to C.</li></ul>",
                    intuition="<p>The factory total is the part an EPD most often states. Designers still have to haul, waste, maintain, and remove the member.</p>",
                    technical=f"<p>Steel A1-A3 = 7850 kg/m3 times 0.0045 m2 times 6 m times 2 kgCO2e/kg = {n('steel_a1a3', 1)} kgCO2e. Concrete A1-A3 = 1.08 m3 times 350 plus bar mass times 1.5 = {n('rc_a1a3', 2)} kgCO2e.</p>",
                    engineering="<p>The inventory uses placed quantities. Waste is A5, not a silent inflation of A1-A3. Manufacturing route is unspecified, so one steel factor is a teaching choice.</p>",
                    worked=f"<p>A1-A3 steel {n('steel_a1a3', 1)}. A-to-C steel {n('steel_a_to_c', 2)}. The difference is transport, waste, coating replacement, and end of life, not a second copy of the mill.</p>",
                    python=common_py, lab="a1a3.html", lab_name="A1-A3 calculator",
                    practice="<ol><li>Recompute the steel mass from density, area, and span.</li><li>Say which module would change if the mill electricity changed and the site did not.</li></ol>",
                    check=check("steel_a1a3", "Steel A1-A3 in kgCO2e.", "1e-2", "1", "gate", [
                        ("gate", "Product stage only.", "A1-A3 stops at the gate."),
                        ("whole", "The whole-life total.", "A-to-C is larger and still not a building."),
                        ("d", "A1-A3 minus Module D.", "D is not in A1-A3."),
                    ]),
                    mistakes="<ul><li>Publishing A1-A3 under the heading whole-life carbon.</li><li>Using one steel factor for rebar, plate, and stainless steel.</li></ul>",
                    viva_title=v06[0], viva=v06[1],
                    research="<p>Course 12 uses 1.55 kgCO2e/kg for one teaching beam, the same assigned number as the diagrid file. Course 13 uses a different synthetic 2.0 so the two courses are not one inventory.</p>",
                    summary="<p>A1-A3 is necessary and not sufficient. Report it under its own name.</p>"),
        "07": block(stand="A4 is the haul. A5 in this course is a waste allowance, not a measured site energy.",
                    objectives="<ul><li>Compute transport from mass, distance, and a per kilogram-kilometre factor.</li><li>State the waste fraction as an assumption.</li></ul>",
                    intuition="<p>A heavier member pays more to move. That can matter, and for this pair it does not overturn the A-to-C order even at 800 km.</p>",
                    technical=f"<p>A4 = hauled mass times distance times 0.00012. Hauled mass is placed mass times 1.02 for steel and 1.05 for concrete and bar. Steel A4 at 80 km is {n('steel_a4', 4)} kgCO2e. A5 is the waste fraction times A1-A3: steel {n('steel_a5', 3)}, concrete member {n('rc_a5', 3)}.</p>",
                    engineering="<p>The 0.00012 factor is 120 gCO2e per tonne-kilometre, synthetic, with no vehicle and no load factor. Do not cite it as a freight database.</p>",
                    worked=f"<p>Steel A4 {n('steel_a4', 4)} kgCO2e. Concrete-member A4 {n('rc_a4', 3)} kgCO2e. The concrete member moves more mass, so its A4 is larger.</p>",
                    python="academy_lca.transport.a4 multiplies mass, distance, and the teaching factor.",
                    lab="transport.html", lab_name="Transport explorer",
                    practice="<ol><li>Recompute steel A4 from 216.189 kg, 80 km, and 0.00012.</li><li>Say what A5 is not: it is not formwork, not crane fuel, and not a measured waste ticket.</li></ol>",
                    check=check("steel_a4", "Steel A4 at 80 km, in kgCO2e.", "1e-4", "4", "allowance", [
                        ("allowance", "A waste fraction times A1-A3, labelled as an allowance.", "That is the A5 model."),
                        ("ticket", "A measured skip ticket.", "No ticket is in the course."),
                        ("energy", "Building operational energy.", "That would be a B6 question, and it is absent."),
                    ]),
                    mistakes="<ul><li>Hauling the placed mass and also hauling the waste mass without saying which convention you used.</li><li>Treating A4 as negligible without the distance.</li></ul>",
                    viva_title="What has to be stated before an A4 number is believed?",
                    viva=viva("What has to be stated before an A4 number is believed?", "The examiner wants distance, mass, and the factor's boundary.", "Mass, distance, the factor, its unit, and whether waste is on the truck. A missing load factor is a limitation, not a hidden precision.", "The return trip is empty. Does your factor already include that, or did you assume it away?")[1],
                    research="<p>None of the research checkouts was used as the transport factor. The capstone rate is synthetic.</p>",
                    summary="<p>Transport and waste are small here beside A1-A3, and they are still part of the account because the boundary says so.</p>"),
        "08": block(stand="Replacement is a count of extra products. Operational energy is a different module.",
                    objectives="<ul><li>Compute replacements from a study period and a service life.</li><li>Keep B4 apart from B6.</li></ul>",
                    intuition="<p>A coating that lasts 25 years is bought again once in a 50 year study. The member itself is not replaced. The building's heating is not that purchase.</p>",
                    technical=f"<p>Replacements = max(0, ceil(study / service) - 1). For 50 and 25 the count is {n('replacements_coating', 0)}. B4 = count times 8 kg times 4 kgCO2e/kg = {n('steel_b4', 1)} kgCO2e. The concrete member has no coating, so its B4 is {n('rc_b4', 0)}.</p>",
                    engineering="<p>Maintenance, repair, refurbishment, operational energy, and operational water are the neighbouring B modules in public summaries of EN 15804. This inventory only justifies B4, and only for the coating. The full standard text was not read.</p>",
                    worked=f"<p>One replacement, {n('steel_b4', 1)} kgCO2e. If the coating life were 10 years the count would be 4. That scenario is a sensitivity, not the base case.</p>",
                    python="academy_lca.replacement.replacements implements the count.",
                    lab="replacement.html", lab_name="Replacement calculator",
                    practice="<ol><li>Compute replacements for a 50 year study and a 60 year service life.</li><li>Explain why that count is not B6.</li></ol>",
                    check=check("replacements_coating", "Coating replacements in 50 years when the life is 25 years.", "1e-9", "0", "b4", [
                        ("b4", "A product bought again.", "B4 is replacement."),
                        ("b6", "Operational energy of the building.", "No energy model is in the inventory."),
                        ("a1", "A second copy of the steel member's A1-A3.", "The coating is not the member."),
                    ]),
                    mistakes="<ul><li>Replacing the structure because a coating expired.</li><li>Using a service life shorter than the study and forgetting the count.</li></ul>",
                    viva_title="How should service life and replacement be handled?",
                    viva=viva("How should service life and replacement be handled?", "The examiner wants the count and the thing that is replaced.", "State the study period, the service life, and which component is replaced. The formula ceil(study/service) - 1 counts extra purchases after the first.", "The concrete cover is ignored and the bars are assumed to last 50 years. What evidence would make you add a repair?")[1],
                    research="<p>The diagrid repair term that the docstring names is a single event, not this coating cycle. It is not copied here.</p>",
                    summary="<p>B4 counts extra products. If you have not named the product, you do not have B4.</p>"),
        "09": block(stand="End of life is inside C. A benefit to the next product is Module D and stays outside the sum.",
                    objectives="<ul><li>Report C and D as different numbers.</li><li>Refuse a silent subtraction that makes the life look negative.</li></ul>",
                    intuition="<p>Recycling can avoid a future burden. That avoidance belongs to the next system unless the boundary says otherwise. Putting it inside this member's total spends the credit twice if the next product also claims recycled content.</p>",
                    technical=f"<p>C uses 0.02 kgCO2e/kg on the placed mass, one process, not C1 to C4. Steel C is {n('steel_c', 3)}. Steel D is mass times -0.4 = {n('steel_d', 2)}. Concrete has no D factor in the set. Bar D is {n('rc_d', 2)}. The folded steel number {n('steel_if_d_folded', 2)} is stored and is not the result.</p>",
                    engineering="<p>Deconstruction, transport, processing, disposal, reuse, and recovery are different processes. This course lumps C because it has no split data. The lump is labelled.</p>",
                    worked=f"<p>Reported steel A-to-C {n('steel_a_to_c', 2)}. If D were folded, {n('steel_if_d_folded', 2)}. The difference is the credit. Publishing only the folded number hides it.</p>",
                    python="academy_lca.carbon.module_d accepts a negative factor. line() refuses a D factor.",
                    lab="end-of-life.html", lab_name="End-of-life explorer",
                    practice="<ol><li>Show that A-to-C plus D equals the folded number for steel.</li><li>Say why concrete D is omitted rather than set to zero in silence. The omission is stated. A zero would be a different claim.</li></ol>",
                    check=check("steel_d", "Steel Module D in kgCO2e.", "1e-2", "2", "separate", [
                        ("separate", "Keep D out of the reported sum.", "The snapshot stores both numbers."),
                        ("subtract", "Subtract it and call the result whole-life carbon.", "That spends a beyond-boundary credit."),
                        ("c4", "Call the single C term a measured C1 to C4 split.", "The split was not calculated."),
                    ]),
                    mistakes="<ul><li>Letting a negative total go unexplained.</li><li>Claiming C1, C2, C3, and C4 when only one factor exists.</li></ul>",
                    viva_title=v09[0], viva=v09[1],
                    research="<p>The diagrid glulam file assigns a fossil factor 0.512 and a separate biogenic value. The biogenic term is not folded into this course, and glulam is not in the capstone.</p>",
                    summary="<p>C is a burden in this account. D is a separate statement about a later system.</p>"),
        "10": block(stand="A bill of materials is geometry, density, and a waste rule. It is not a carbon factor.",
                    objectives="<ul><li>Compute steel mass, concrete volume, and bar mass.</li><li>Keep waste out of the placed quantity until A5.</li></ul>",
                    intuition="<p>Carbon inherits every mistake in the quantity. A 10 percent quantity error is a 10 percent A1-A3 error when the factor is fixed.</p>",
                    technical=f"<p>Steel mass = 7850 times area times span = {n('steel_mass_kg', 2)} kg. Concrete volume = 0.30 times 0.60 times 6 = {n('rc_volume_m3', 2)} m3. Bar mass = 7850 times 0.0018 times 6 = {n('rc_bar_kg', 2)} kg. Self-weight uses g = 9.80665 m/s2.</p>",
                    engineering="<p>The steel member is not a catalogue section. Area, second moment, and extreme-fibre distance are stated separately so the comparison is not an obviously solid block.</p>",
                    worked=f"<p>Placed steel {n('steel_mass_kg', 2)} kg. Hauled steel is 2 percent more. The bill should show both, or it should say which one it is.</p>",
                    python="academy_lca.quantities holds the mass and volume functions.",
                    lab="quantities.html", lab_name="Quantity calculator",
                    practice="<ol><li>Recompute the concrete volume from the three dimensions.</li><li>Explain why bar mass uses the steel density and not the concrete density.</li></ol>",
                    check=check("steel_mass_kg", "Placed steel mass in kilograms.", "1e-6", "2", "placed", [
                        ("placed", "The mass in the member.", "Waste is extra and is named in A5."),
                        ("hauled", "The hauled mass, without saying so.", "216.189 kg is the haul, not the placed mass."),
                        ("carbon", "The mass already in kgCO2e.", "Mass and carbon are different units."),
                    ]),
                    mistakes="<ul><li>Using nominal density for a material the EPD already states per declared unit, and scaling twice.</li><li>Forgetting reinforcement in a concrete volume.</li></ul>",
                    viva_title="Where does a quantity error enter the carbon total?",
                    viva=viva("Where does a quantity error enter the carbon total?", "The examiner wants the proportional path.", "A relative error in mass passes straight into A1-A3, A4, A5, C, and D for that material. It does not pass into a coating whose mass was stated separately.", "The model exports net volume and the site wastes 5 percent. Which number is A1-A3?")[1],
                    research="<p>ShellForm reads ShellBench factors and does not copy them into its own tree. Quantities and factors stay in different files there too. This course does not rerun ShellForm.</p>",
                    summary="<p>Write placed mass and wasted mass as two lines. Carbon comes after that, not instead of it.</p>"),
        "11": block(stand="A reinforced-concrete inventory is concrete plus steel bars, with a cracked section if deflection is part of the function.",
                    objectives="<ul><li>Assemble concrete volume and bar mass.</li><li>Check classroom concrete stress, bar stress, and deflection before comparing carbon.</li></ul>",
                    intuition="<p>The concrete does most of the compression and the bars do the tension once the section is cracked. Ignoring the bars saves carbon on paper and fails the member.</p>",
                    technical=f"<p>Transformed modular ratio n = 200/30. Cracked k comes from the usual quadratic. Concrete stress is {n('rc_concrete_stress_MPa', 3)} MPa against 15. Bar stress is {n('rc_bar_stress_MPa', 3)} MPa against 220. Deflection is {n('rc_deflection_m', 5)} m against {n('deflection_limit_m', 3)} m. Tension stiffening is ignored.</p>",
                    engineering="<p>Grade, cement content, and formwork are not in the factor. The factor is synthetic and the grade is unspecified. This is not a Eurocode or GB check: no partial factors, no phi, no clause.</p>",
                    worked=f"<p>Volume {n('rc_volume_m3', 2)} m3, bars {n('rc_bar_kg', 2)} kg, A1-A3 {n('rc_a1a3', 2)} kgCO2e, A-to-C {n('rc_a_to_c', 2)} kgCO2e. Feasible flag {n('rc_feasible', 0)}.</p>",
                    python="academy_lca.structural.rc_response evaluates the cracked section.",
                    lab="inventory.html", lab_name="Inventory explorer",
                    practice="<ol><li>Identify which stress is closer to its classroom limit.</li><li>Say what adding formwork would do to the comparison if you have no formwork factor. You would widen the boundary and mark the data missing.</li></ol>",
                    check=check("rc_bar_stress_MPa", "Bar stress in MPa.", "1e-2", "2", "cracked", [
                        ("cracked", "A cracked transformed section, tension stiffening ignored.", "That is the model."),
                        ("gross", "The gross uncracked inertia.", "Deflection would then be too stiff for this course."),
                        ("code", "A confirmed code capacity.", "No clause was checked."),
                    ]),
                    mistakes="<ul><li>Reporting only the concrete volume.</li><li>Using gross inertia for a cracked serviceability story.</li></ul>",
                    viva_title="What would you need before calling this a concrete design?",
                    viva=viva("What would you need before calling this a concrete design?", "The examiner wants the missing checks.", "A stated code, a grade, cover, bar layout, shear, anchorage, and a factor with a real EPD or a stated generic source. The classroom stresses are not those checks.", "Cement content is unknown. Can you still rank two mixes?")[1],
                    research="<p>The ribs report uses 0.120 kgCO2e/kg for a C32/40 description and excludes reinforcement. This concrete member includes bars and does not use 0.120.</p>",
                    summary="<p>Concrete carbon without the bars is an incomplete member. The cracked check is what lets the carbon be compared at all.</p>"),
        "12": block(stand="Structural steel does not have one carbon factor. This course uses one synthetic factor and says so.",
                    objectives="<ul><li>Inventory a steel member defined by area, inertia, and fibre distance.</li><li>Include fabrication only where a number exists. Here, a coating. Not connections.</li></ul>",
                    intuition="<p>Plate, rebar, hollow sections, and stainless steel are different products. A course that uses one factor is teaching arithmetic, not the market.</p>",
                    technical=f"<p>Stress = M y / I = {n('steel_stress_MPa', 3)} MPa, limit 120. Deflection = 5 w L^4 / (384 E I) = {n('steel_deflection_m', 5)} m, limit {n('deflection_limit_m', 3)} m. Coating B4 is {n('steel_b4', 1)} kgCO2e. Connections, fire boards, and welds are absent.</p>",
                    engineering="<p>Composite action is discussed and not calculated. There is no slab on this steel member. Calling it a composite beam would add concrete that is not in the inventory.</p>",
                    worked=f"<p>Mass {n('steel_mass_kg', 2)} kg. A-to-C {n('steel_a_to_c', 2)} kgCO2e. Feasible flag {n('steel_feasible', 0)}.</p>",
                    python="academy_lca.structural.steel_response evaluates bending and deflection.",
                    lab="equivalence.html", lab_name="Equivalence explorer",
                    practice="<ol><li>Name two steel products that should not share this factor on a real job.</li><li>Say whether the coating mass is inside the 211.95 kg. It is not.</li></ol>",
                    check=check("steel_stress_MPa", "Reference steel stress in MPa.", "1e-2", "2", "one", [
                        ("one", "One synthetic route, unspecified.", "The factor record says unspecified technology."),
                        ("all", "All structural steel on the market.", "That claim is not supported."),
                        ("composite", "A composite beam with a concrete slab.", "No slab is in this inventory."),
                    ]),
                    mistakes="<ul><li>Assuming every steel EPD is the blast-furnace route, or that none is.</li><li>Hiding fire protection because it spoils a ranking.</li></ul>",
                    viva_title="Why is one steel factor not enough on a real project?",
                    viva=viva("Why is one steel factor not enough on a real project?", "The examiner wants the route and the product.", "Route, recycled content, section type, fabrication, coating, and fire protection can move the factor by more than the gap this course is teaching. The break-even factor shows how far 2.0 can move before the ranking flips.", "A hollow section EPD is 30 percent lower and the connection mass is unknown. What do you publish?")[1],
                    research="<p>Diagrid STEEL_FACTOR is 1.55 with no EPD in the lines read. Course 12 uses that number for a different beam. Course 13 does not import it.</p>",
                    summary="<p>Report the steel product you actually mean. A universal steel factor is a modelling choice, and this one is synthetic.</p>"),
        "13": block(stand="Timber and FRP are not a moral ranking. Biogenic carbon and durability can dominate the sentence.",
                    objectives="<ul><li>Keep biogenic carbon apart from a fossil factor.</li><li>Refuse a hierarchy of materials with no function and no end-of-life story.</li></ul>",
                    intuition="<p>A negative biogenic number can make a product look like a sink. If the carbon returns at end of life, the sink was a loan. Folding the loan into A1-A3 is the same mistake as folding Module D.</p>",
                    technical="<p>The diagrid file assigns glulam fossil 0.512 kgCO2e/kg and a separate biogenic value. This course quotes both and uses neither. No FRP factor was opened, so none is invented. Resin, fibre, and a short service life can erase a light mass.</p>",
                    engineering="<p>Durability, moisture, fire, and connection steel decide whether a timber member is the same function. A lighter member that needs a steel shoe and a thicker fire layer is a different inventory.</p>",
                    worked=f"<p>The capstone has no timber line. Study period remains {n('study_years', 0)} years. A 30 year timber service life would add replacements the steel and concrete members do not have. That count is not calculated here because the timber alternative was not defined.</p>",
                    python="research_quotes returns the glulam pair with used_in_capstone false.",
                    lab="boundary.html", lab_name="Boundary explorer",
                    practice="<ol><li>Explain why a negative biogenic line is not automatically Module D, and also not automatically A1-A3.</li><li>Say what data an FRP beam would need before it entered this comparison.</li></ol>",
                    check=check("study_years", "Reference study period in years.", "1e-9", "0", "nofactor", [
                        ("nofactor", "No FRP factor, so no FRP ranking.", "A missing factor is not zero."),
                        ("zero", "Treat unknown FRP carbon as zero.", "Zero would invent a sink."),
                        ("timber", "Rank glulam using only the fossil 0.512 and ignore biogenic carbon.", "The file stores them apart."),
                    ]),
                    mistakes="<ul><li>Publishing a material league table.</li><li>Netting biogenic carbon and then also claiming a Module D storage benefit.</li></ul>",
                    viva_title="How can a design with greater material mass have lower whole-life impact?",
                    viva=viva("How can a design with greater material mass have lower whole-life impact?", "The examiner wants replacement, durability, or a factor gap.", "A heavier member can avoid replacements, protection, or a high-factor material. Mass is not the objective. The objective is the sum over the study period for the same function.", "The heavier member lasts 50 years and the lighter one is replaced twice. Which masses enter B4?")[1],
                    research="<p>Glulam fossil 0.512 and biogenic -0.98 are file assignments at diagrid commit 1f648409c1c8. They are not capstone factors.</p>",
                    summary="<p>Alternative materials need a function, a service life, and a boundary for biogenic carbon. A missing factor is not a victory.</p>"),
        "14": block(stand="Two systems are alternatives only when the function matches, including the checks they can fail.",
                    objectives="<ul><li>Hold span, load, supports, deflection limit, and study period fixed.</li><li>Reject a lighter infeasible section.</li></ul>",
                    intuition="<p>The light steel section uses less carbon and does not do the job. Choosing it is not sustainable engineering. It is an unchecked minimum.</p>",
                    technical=f"<p>Light section: area 0.002 m2, I = 4e-5 m4, y = 0.15 m. Stress {n('light_stress_MPa', 2)} MPa, deflection {n('light_deflection_m', 4)} m, feasible flag {n('light_feasible', 0)}. A-to-C {n('light_a_to_c', 2)} kgCO2e, below the reference steel. chosen_is_steel is {n('chosen_is_steel', 0)} because the feasible set excludes it.</p>",
                    engineering="<p>The shared deflection limit is L/250. Stress limits differ by material because the classroom model says so, not because a code was confirmed. Fire, vibration, and acoustic performance are not checked. A pass here is not those passes.</p>",
                    worked=f"<p>Reference steel feasible. Reference concrete feasible. Light steel not feasible. Lowest A-to-C in the feasible pair is steel at {n('steel_a_to_c', 2)} kgCO2e.</p>",
                    python="academy_lca.structural_systems.prefer drops every record whose feasible flag is false.",
                    lab="equivalence.html", lab_name="Equivalence explorer",
                    practice="<ol><li>State the checks the two reference members share and the checks that differ.</li><li>Explain why a lighter floor build-up can add fire board and still lose.</li></ol>",
                    check=check("light_feasible", "1 if the light section passes both classroom checks, else 0.", "1e-9", "0", "reject", [
                        ("reject", "Reject it.", "Infeasible carbon is not a design."),
                        ("pick", "Pick it because the carbon is lower.", "The objective is not free of the constraints."),
                        ("code", "Accept it as a code-compliant minimum.", "No code was applied."),
                    ]),
                    mistakes="<ul><li>Calling the infeasible point a verified design.</li><li>Changing the span of one option and keeping the conclusion.</li></ul>",
                    viva_title="What has to match before two structures are alternatives?",
                    viva=viva("What has to match before two structures are alternatives?", "The examiner wants the function, not the material names.", "Span, load, supports, strength, serviceability, durability, fire where it governs, and the study period. A shared diagram is not yet a shared function.", "The steel member needs a fire board you have no factor for. Do you still publish a winner?")[1],
                    research="<p>Course 12 shows the same refusal on a different beam: a non-dominated infeasible point is not a feasible design. This course uses that lesson and does not rerun the surrogate.</p>",
                    summary="<p>Equivalence is a gate. Carbon is compared after the gate, not instead of it.</p>"),
        "15": block(stand="Data quality is geography, technology, time, and method. A synthetic label is a quality statement.",
                    objectives="<ul><li>Classify measured, EPD, generic, and synthetic numbers.</li><li>Keep research quotes out of the capstone arithmetic.</li></ul>",
                    intuition="<p>A factor can be numerically precise and still be the wrong mill, the wrong year, or a number copied from a README. Precision is not representativeness.</p>",
                    technical="<p>The teaching factors are synthetic. ShellBench C30 is 295 kgCO2e/m3 from a CSV that cites GB/T 51366-2019 Appendix D via a third-party copy. This course did not open that PDF. C40 at 340 is an interpolation in that CSV, not a table row. Diagrid 1.55 has no EPD in the lines read.</p>",
                    engineering=f"<p>The break-even steel factor is {n('break_even_steel_factor', 3)} kgCO2e/kg. A real EPD anywhere between 2.0 and that value could shrink or remove the ranking. That is the quality question, not a second decimal place.</p>",
                    worked="<p>used_in_capstone is false on every research quote. The capstone factor ids all start with SYN-.</p>",
                    python="academy_lca.factors.research_quotes and teaching_factors are separate tables.",
                    lab="sensitivity.html", lab_name="Break-even explorer",
                    practice="<ol><li>Classify 2.0, 1.55, and 295 without using them as one dataset.</li><li>Say what temporal representativeness means for an EPD that expired last year.</li></ol>",
                    check=check("break_even_steel_factor", "Steel A1-A3 factor, in kgCO2e/kg, that matches the concrete member at 80 km.", "1e-3", "3", "labelled", [
                        ("labelled", "Keep the synthetic label and the research quotes apart.", "They are different evidence."),
                        ("mix", "Average 2.0 with 1.55 and call it an EPD.", "That erases both sources."),
                        ("precise", "Report three extra digits and drop the label.", "Digits do not create representativeness."),
                    ]),
                    mistakes="<ul><li>Mixing a fossil indicator with GWP-total.</li><li>Treating a README number as an independently checked LCA.</li></ul>",
                    viva_title="When is a generic emission factor acceptable?",
                    viva=viva("When is a generic emission factor acceptable?", "The examiner wants the decision and the gap.", "Accept a generic factor for a screening or a lesson when the boundary is stated and the conclusion is tested against a range. Do not accept it as the product's declaration.", "The two generic factors come from different decades and different grids. What do you put in the base case?")[1],
                    research="<p>Each quote in data/research_quotes.json names a file and a commit. None of those repositories is modified by this course.</p>",
                    summary="<p>Say what kind of number you have. Synthetic, generic, EPD, and measured are not synonyms.</p>"),
        "16": block(stand="Report a distribution. A mean hides the overlap that should stop a confident ranking.",
                    objectives="<ul><li>Propagate factor uncertainty with a seeded generator.</li><li>State which inputs are correlated and which are independent by assumption.</li></ul>",
                    intuition="<p>If steel and bar factors move together because they share a grid, independent draws understate the spread of the sum. The course assumes a correlation. It does not measure one.</p>",
                    technical=f"<p>NumPy draws lognormal shocks, median 1, sigma 0.15, on the teaching medians 2.0 and 1.5. Concrete is a separate draw and is not added into that pair. Seed 13 repeats. The browser laboratory uses mulberry32 and must not be quoted as those quantiles. Distance in the snapshot is {n('distance_km', 0)} km and is not a Monte Carlo input.</p>",
                    engineering="<p>Quantity uncertainty, transport uncertainty, and end-of-life scenario uncertainty are real and not all sampled. The reported interval is only the factor shock that the script names.</p>",
                    worked="<p>project/results.json holds p05, p50, and p95 for the correlated steel-and-bar product and a separate concrete interval. Overlap of those intervals is not, by itself, the overlap of the two member totals.</p>",
                    python="academy_lca.monte_carlo.correlated_steel_and_bar rejects rho outside -0.999 to 0.999.",
                    lab="monte-carlo.html", lab_name="Uncertainty laboratory",
                    practice="<ol><li>Explain why the same seed gives the same quantiles.</li><li>Say what goes wrong if every factor is treated as independent when the mills share a grid.</li></ol>",
                    check=check("distance_km", "Base-case haul in kilometres. This check is not a quantile.", "1e-9", "0", "seed", [
                        ("seed", "A seeded NumPy draw, with correlation stated as an assumption.", "That is the Python result."),
                        ("browser", "The browser histogram, quoted as the same quantiles.", "The generators differ."),
                        ("meanonly", "Only the mean, because the mean is the design.", "The tails are the point of the draw."),
                    ]),
                    mistakes="<ul><li>Reporting only the average.</li><li>Claiming the browser and NumPy intervals are one result.</li></ul>",
                    viva_title="What happens when uncertainty ranges overlap?",
                    viva=viva("What happens when uncertainty ranges overlap?", "The examiner wants the ranking demoted.", "An overlap means the base-case order is not identified once the stated uncertainty is admitted. You can still report the base case, the interval, and the assumption. You cannot report a confident winner.", "The intervals overlap on A1-A3 and not on A-to-C. Which statement do you defend?")[1],
                    research="<p>No research repository was resampled. The Monte Carlo is a teaching draw on synthetic medians.</p>",
                    summary="<p>A seeded interval, a stated correlation, and a separate treatment of what was not sampled: that is the uncertainty report.</p>"),
        "17": block(stand="Sensitivity asks which assumption moves the ranking. A break-even is the value where the ranking ties.",
                    objectives="<ul><li>Separate a dominant term from a small one.</li><li>Compute the steel factor that ties the concrete member.</li></ul>",
                    intuition="<p>If the conclusion dies when a factor moves by less than its uncertainty, the conclusion was the factor. Say that.</p>",
                    technical=f"<p>A1-A3 and the waste allowance scale with the steel factor. Transport, coating, and C do not. The tie at 80 km is {n('break_even_steel_factor', 3)} kgCO2e/kg. The teaching factor is 2. At 800 km the member order still prefers steel: {n('steel_a_to_c_800km', 2)} against {n('rc_a_to_c_800km', 2)}.</p>",
                    engineering="<p>Scenarios worth writing down: factor, distance, coating life, waste fraction, and whether D is folded. Folding D is reported as a non-result. It does not become the base case when it helps the story.</p>",
                    worked=f"<p>Base steel A-to-C {n('steel_a_to_c', 2)}. The gap to concrete is about {float(VALUES['rc_a_to_c']) - float(VALUES['steel_a_to_c']):.2f} kgCO2e. Most of the steel total is still A1-A3 plus the small waste uplift, then the coating.</p>",
                    python="academy_lca.sensitivity.break_even_distance is the linear distance tie. The factor tie is classroom.break_even_steel_factor.",
                    lab="sensitivity.html", lab_name="Break-even explorer",
                    practice="<ol><li>Identify the largest steel module in the base case.</li><li>Explain why a longer haul punishes the concrete member more.</li></ol>",
                    check=check("break_even_steel_factor", "Break-even steel factor in kgCO2e/kg.", "1e-3", "3", "tie", [
                        ("tie", "The factor where A-to-C matches, with D excluded.", "That is the break-even."),
                        ("market", "The true market factor.", "2.0 and the break-even are both teaching numbers."),
                        ("distance", "The distance that reverses the base case.", "800 km does not reverse it."),
                    ]),
                    mistakes="<ul><li>Varying two assumptions and attributing the change to one of them.</li><li>Choosing the scenario that wins and calling it the base case.</li></ul>",
                    viva_title="Which assumption would you test first?",
                    viva=viva("Which assumption would you test first?", "The examiner wants the dominant, decision-relevant term.", "Test the steel and concrete factors first, because A1-A3 dominates and the break-even sits close enough to matter. Distance is visible and, in this pair, not the reversal.", "Coating life falls to 10 years. Does that enter A1-A3 or B4?")[1],
                    research="<p>The ShellBench interpolation of C40 is itself a sensitivity to grade. It stays in the quote table.</p>",
                    summary="<p>A ranking without a break-even is a single point. Show the point where it would die.</p>"),
        "18": block(stand="Carbon can be an objective. It cannot repeal a structural constraint.",
                    objectives="<ul><li>Connect this inventory to the feasible-set lesson in Course 12.</li><li>Refuse a carbon minimum that fails stress or deflection.</li></ul>",
                    intuition="<p>Course 12 sorted points and then had to separate dominance from feasibility. The same split applies here. A lower carbon figure is an objective value. Feasibility is a different test.</p>",
                    technical=f"<p>Minimise A-to-C subject to the classroom inequalities. The light section has objective {n('light_a_to_c', 2)} kgCO2e and stress {n('light_stress_MPa', 1)} MPa. It is optimal only on a problem that deleted the constraints. That problem is not this one.</p>",
                    engineering="<p>Trade-offs still inside the feasible set include deflection margin, stress margin, coating mass, and the uncertainty of the factor. Cost is not in the dataset. Do not invent a cost to complete a triangle.</p>",
                    worked=f"<p>Feasible steel {n('steel_a_to_c', 2)} kgCO2e at {n('steel_stress_MPa', 2)} MPa. Feasible concrete {n('rc_a_to_c', 2)} kgCO2e. Infeasible light section rejected. This is not an NSGA-II run and not a code optimisation.</p>",
                    python="prefer() implements the feasible filter. Course 12 remains the surrogate course.",
                    lab="tradeoff.html", lab_name="Carbon and performance laboratory",
                    practice="<ol><li>Write the objective and one inequality in words.</li><li>Say why a Pareto point that fails deflection is not reported as a design.</li></ol>",
                    check=check("light_stress_MPa", "Light-section bending stress in MPa.", "1e-1", "1", "constraint", [
                        ("constraint", "The stress limit removes the point.", "Feasibility is not dominance."),
                        ("objective", "Stress is only another carbon term.", "They have different units and different roles."),
                        ("code", "The limit is a confirmed allowable.", "It is a classroom number."),
                    ]),
                    mistakes="<ul><li>Optimising carbon on an analysis model that cannot see the failing mode.</li><li>Importing a Course 12 surrogate prediction as this inventory.</li></ul>",
                    viva_title="How does structural safety constrain carbon optimisation?",
                    viva=viva("How does structural safety constrain carbon optimisation?", "The examiner wants the feasible set.", "Safety and serviceability are constraints or separate objectives with their own evidence. A carbon search that leaves that set has not produced an engineering solution, even if the carbon is smaller.", "The constraint is uncertain. What replaces a hard g(x) at most 0?")[1],
                    research="<p>Course 12's constrained beam is a different section and a different factor. Read it as the optimisation lesson. Do not add the two carbon numbers.</p>",
                    summary="<p>The carbon objective is free to move only inside the checks. Outside that set the number is a warning, not a design.</p>"),
        "19": block(stand="A research carbon number is only as large as its file, its boundary, and its factor source.",
                    objectives="<ul><li>Read a study for function, quantities, factor, boundary, and exclusions.</li><li>Refuse to treat an A1-A3 optimisation as a whole-life result.</li></ul>",
                    intuition="<p>A README total is a claim about a script. Open the script. If the factor has no citation, the citation is missing. Do not repair it from memory.</p>",
                    technical="<p>ShellBench at e3a724f69782 stores C30 295, an interpolated C40 340, and HRB400 2340 kgCO2e/t for an A1-A3 screening count. ShellForm at 063352b3a0a0 reads those factors and does not copy them. Diagrid at 1f648409c1c8 assigns steel 1.55, glulam fossil 0.512, biogenic -0.98, and NiTi 28, and the function that was read covers A1-A3 plus a single-event repair. The diaphragm brief at 32c8121eb29e says the whole-building carbon search is not that repository. The ribs report at d2f850ea59ec uses 0.120 kgCO2e/kg, A1-A3, reinforcement excluded, and asks the author to confirm.</p>",
                    engineering="<p>Minimising A1-A3 material carbon does not minimise whole-life impact. Replacements, transport, operational energy, and end of life can reorder the designs. Uncertainty in the factor can make two A1-A3 optima indistinguishable.</p>",
                    worked=f"<p>None of those values enters the capstone. The capstone ranking_reversed flag is {n('ranking_reversed', 0)} on synthetic factors only.</p>",
                    python="research_quotes records the file, the commit, and used_in_capstone false.",
                    lab="boundary.html", lab_name="Boundary explorer",
                    practice="<ol><li>For one study, name the functional unit and one exclusion.</li><li>Explain why a lower A1-A3 optimum can lose once B and C are added.</li></ol>",
                    check=check("ranking_reversed", "1 if the teaching per-kilogram order disagrees with the member order.", "1e-9", "0", "file", [
                        ("file", "Quote a research number only with its file, and do not mix it into this ranking.", "The tables are separate."),
                        ("import", "Replace 2.0 with 1.55 because both are steel.", "The products, boundaries, and sources differ."),
                        ("whole", "Call the ShellBench count a whole-life building LCA.", "The homepage already says it is not a life-cycle total."),
                    ]),
                    mistakes="<ul><li>Averaging research factors into the teaching set.</li><li>Rerunning a campaign in order to decorate a lesson.</li></ul>",
                    viva_title="What would you check before quoting a carbon result from a repository?",
                    viva=viva("What would you check before quoting a carbon result from a repository?", "The examiner wants the file, not the abstract.", "File, commit, formula, factor source, unit, functional unit, modules, and exclusions. A number without those is a rumour.", "The README and the function disagree. Which one do you cite, and what do you say about the other?")[1],
                    research="<p>The source map is <a href=\"../verification/SOURCE_MAP.md\">verification/SOURCE_MAP.md</a>. This course does not rerun ShellBench, ShellForm, the diagrid search, the diaphragm model, or the ribs study.</p>",
                    summary="<p>Read the boundary that produced the number. An A1-A3 optimum is allowed to be a good A1-A3 result and a poor whole-life result.</p>"),
        "20": block(stand="Defend a transparent comparison. Do not defend a universal winner.",
                    objectives="<ul><li>Assemble quantities, modules, checks, sensitivity, and uncertainty.</li><li>State which sentences survive a change of factor.</li></ul>",
                    intuition="<p>The professor asks what would change your mind. The break-even factor is that answer. The infeasible light section is the answer to the cheaper-looking alternative.</p>",
                    technical=f"<p>Function: one 6 m simply supported member, 20 kN/m live plus self-weight, 50 years, classroom checks. Steel A-to-C {n('steel_a_to_c', 3)} kgCO2e. Concrete A-to-C {n('rc_a_to_c', 3)} kgCO2e. Both feasible. D is not in either total. The steel factor tie is {n('break_even_steel_factor', 3)} kgCO2e/kg. Factors are synthetic.</p>",
                    engineering="<p>Robust inside this model: the light section fails; per-kilogram order disagrees with member order; 800 km does not reverse the member order; D must stay separate. Not robust: the identity of the winner if a real EPD moves the steel factor past the break-even, or if fire protection, connections, or operational energy are added.</p>",
                    worked=f"<p>The report is <a href=\"../project/REPORT.md\">project/REPORT.md</a>. The matrix is <a href=\"../verification/MATRIX.md\">verification/MATRIX.md</a>. The rubric is <a href=\"../project/RUBRIC.md\">project/RUBRIC.md</a>. A mark on this page is not a certificate and not evidence that a building LCA was done.</p>",
                    python="project/run_project.py writes results.json, the plots, and the report.",
                    lab="tradeoff.html", lab_name="Performance laboratory",
                    practice="<ol><li>Write the decision in four sentences: function, boundary, winner under the stated factors, and the assumption that would reverse it.</li><li>List the data you would need before calling the result a building-level LCA.</li></ol>",
                    check=check("steel_a_to_c", "Reference steel A-to-C in kgCO2e. Do not fold Module D.", "1e-2", "2", "defend", [
                        ("defend", "Steel is lower among the two feasible members, under synthetic factors, and is not a universal preference.", "That is the decision."),
                        ("always", "Steel is always lower carbon than concrete.", "The break-even shows that this is false as a universal claim."),
                        ("light", "The light section wins because its carbon is lower.", "It fails the checks."),
                    ]),
                    mistakes="<ul><li>Dropping the synthetic label in the conclusion slide.</li><li>Subtracting D to widen the gap.</li></ul>",
                    viva_title=v20[0], viva=v20[1],
                    research="<p><a href=\"../applications.html\">applications.html</a> keeps the classroom model apart from the source studies. The classroom model is this member. The source implementation is the named file at the named commit. This course does not rerun those studies. It is not open as a professional building-LCA programme.</p>",
                    summary="<p>The defensible sentence is conditional. Under this function, this boundary, and these labelled factors, the feasible steel member is lower, and a factor past the break-even would change that.</p>"),
    }


BODIES: dict[str, dict[str, str]] = {}


def lab_controls(kind: str) -> str:
    blocks = {
        "functional": """
        <label>Steel mass, kg <input id="steel-kg" type="number" min="50" max="800" value="211.95" step="0.05"></label>
        <label>Steel mass slider <input id="steel-kg-range" type="range" min="50" max="800" value="211.95" step="0.05" data-sync="steel-kg"></label>
        <label>Concrete mass, kg <input id="concrete-kg" type="number" min="200" max="5000" value="2592" step="1"></label>
        <label>Concrete mass slider <input id="concrete-kg-range" type="range" min="200" max="5000" value="2592" step="1" data-sync="concrete-kg"></label>""",
        "boundary": """
        <label>Boundary <select id="boundary"><option value="member">Member A to C</option><option value="gate">A1-A3 only</option><option value="kilogram">Per kilogram</option><option value="folded">A to C plus D, not the result</option></select></label>
        <label>Distance, km <input id="distance" type="range" min="0" max="2000" value="80" step="10"></label>""",
        "modules": """<label>Distance, km <input id="distance" type="range" min="0" max="2000" value="80" step="10"></label>""",
        "epd": """
        <label>Declared factor, kgCO2e per tonne <input id="per-tonne" type="number" min="1" max="20000" value="2000" step="1"></label>
        <label>Quantity, tonnes <input id="tonnes" type="number" min="0.001" max="100" value="0.21195" step="0.00001"></label>""",
        "quantities": """
        <label>Breadth, m <input id="breadth" type="number" min="0.1" max="1" value="0.3" step="0.01"></label>
        <label>Depth, m <input id="depth" type="number" min="0.1" max="1.5" value="0.6" step="0.01"></label>
        <label>Bar area, m2 <input id="bars" type="number" min="0.0001" max="0.01" value="0.0018" step="0.0001"></label>
        <label>Steel area, m2 <input id="area" type="number" min="0.0005" max="0.02" value="0.0045" step="0.0001"></label>""",
        "a1a3": """
        <label>Quantity in the factor's declared unit <input id="quantity" type="number" min="0" max="5000" value="211.95" step="0.01"></label>
        <label>Factor, kgCO2e per declared unit <input id="factor" type="number" min="0" max="5000" value="2" step="0.01"></label>""",
        "transport": """
        <label>Hauled mass, kg <input id="mass" type="number" min="0" max="20000" value="216.189" step="0.001"></label>
        <label>Distance, km <input id="distance" type="range" min="0" max="2000" value="80" step="10"></label>""",
        "replacement": """
        <label>Study period, years <input id="study" type="number" min="1" max="200" value="50" step="1"></label>
        <label>Coating service life, years <input id="service" type="number" min="1" max="100" value="25" step="1"></label>
        <label>Coating mass, kg <input id="coating" type="number" min="0" max="100" value="8" step="0.1"></label>""",
        "end-of-life": """<label>Placed mass, kg <input id="mass" type="number" min="0" max="5000" value="211.95" step="0.01"></label>""",
        "inventory": """
        <label>Steel area, m2 <input id="area" type="number" min="0.0005" max="0.02" value="0.0045" step="0.0001"></label>
        <label>Concrete breadth, m <input id="breadth" type="number" min="0.1" max="1" value="0.3" step="0.01"></label>
        <label>Concrete depth, m <input id="depth" type="number" min="0.1" max="1.5" value="0.6" step="0.01"></label>
        <label>Bar area, m2 <input id="bars" type="number" min="0.0001" max="0.01" value="0.0018" step="0.0001"></label>""",
        "equivalence": """
        <label>Steel area, m2 <input id="area" type="number" min="0.0005" max="0.02" value="0.0045" step="0.0001"></label>
        <label>Second moment, m4 <input id="inertia" type="number" min="0.000005" max="0.001" value="0.00012" step="0.000005"></label>
        <label>Extreme fibre, m <input id="fibre" type="number" min="0.05" max="0.5" value="0.15" step="0.01"></label>""",
        "monte-carlo": """
        <label>Draws <input id="draws" type="range" min="20" max="400" value="200" step="1"></label>
        <label>Sigma <input id="sigma" type="range" min="0.02" max="0.5" value="0.15" step="0.01"></label>""",
        "sensitivity": """
        <label>Steel factor, kgCO2e/kg <input id="factor" type="range" min="0.5" max="4" value="2" step="0.01"></label>
        <label>Distance, km <input id="distance" type="range" min="0" max="2000" value="80" step="10"></label>""",
        "tradeoff": """<label>Rectangular depth, m <input id="depth" type="range" min="0.08" max="0.4" value="0.3" step="0.01"></label>""",
    }
    return blocks[kind]


def article(number: int, title: str, intention: str, prereq: str, answer: str, maths: str, weak: str, follow: str, defence: str) -> str:
    return f"""<article class="question">
      <h2>Question {number}. {title}</h2>
      <p><strong>Examiner's intention.</strong> {intention}</p>
      <p><strong>Prerequisites.</strong> {prereq}</p>
      <p><strong>Technically sound model answer.</strong> {answer}</p>
      <p><strong>Mathematical or computational justification.</strong> {maths}</p>
      <p><strong>Common weak answer.</strong> {weak}</p>
      <p><strong>Challenging follow-up.</strong> {follow}</p>
      <p><strong>Expected defence.</strong> {defence}</p>
    </article>"""


def question_bank() -> str:
    rows = [
        ("Why is carbon per kilogram not enough to compare two structural systems?", "The examiner wants the function.", "A member and a factor.", "The kilogram order and the member order answer different questions. Here they disagree.", "Concrete per kilogram is lower. Member A-to-C for steel is lower. Both use synthetic factors.", "Steel is always worse because 2 is larger than 0.15.", "Add fire protection only to the steel member, with no factor. What can you still conclude?", "State the functional unit before the ranking."),
        ("How does a functional unit change an LCA conclusion?", "The examiner wants a changed job.", "Declared unit and function.", "Change the span, the load, or the study period and the quantities change. The old ranking is not portable.", "Mass scales with span for a prismatic member. Replacement count changes when the study period crosses a service life.", "Saying the material ranking is independent of the job.", "Compare one metre of member instead of one member. Which totals scale, and which might not?", "Rewrite the function and recompute before you keep the winner."),
        ("What is the difference between A1-A3 and whole-life carbon?", "The examiner wants the modules.", "A1-A3 and A to C.", "A1-A3 stops at the factory gate. Whole-life carbon, properly argued, includes the later modules the goal requires. This course's A-to-C sum is still not a building whole-life result.", "Steel A1-A3 is 423.9 kgCO2e and A-to-C is larger. Operational energy is absent.", "Using the two phrases as synonyms.", "Add an equal operational term to both. What happens to the difference and to the percentage?", "Name the modules in the number you are defending."),
        ("Why should Module D be reported separately?", "The examiner wants the credit kept visible.", "A negative factor.", "D is a benefit beyond the boundary. Folding it can double-count recycled content and can manufacture a low total.", "Steel D is negative. The reported sum excludes it. The folded value is stored and labelled.", "Subtracting D because the spreadsheet cell is negative.", "The folded total is lower than A1-A3. What question do you ask?", "Show both numbers and say which one is the result."),
        ("What makes an EPD suitable or unsuitable for a particular project?", "The examiner wants representativeness.", "An EPD field list.", "Operator, PCR, declared unit, geography, technology, date, indicator, and modules must fit the project. A mismatch can be a sensitivity. It cannot be silent.", "No product EPD was opened for the capstone, so no EPD is suitable yet. The factors are synthetic.", "Any steel EPD will do for any steel member.", "The EPD expired two years ago and the mill has changed its electricity contract. What do you do?", "List the mismatch before you use the number."),
        ("When is a generic emission factor acceptable?", "The examiner wants the decision the factor can support.", "Data quality labels.", "A generic or synthetic factor can teach a method or screen a gap that is large next to the uncertainty. It cannot be a product claim.", "The break-even steel factor shows how far 2.0 can move.", "Always, because generic is conservative.", "The gap is smaller than the range of the two generic sources. What sentence remains?", "Say generic, and show the range."),
        ("How can a design with greater material mass have lower whole-life impact?", "The examiner wants time and replacement.", "B4 and service life.", "A heavier member can avoid replacements, protection, or a high factor. Mass is not the objective.", "The coating is 8 kg and can matter more than a small mass change if it is replaced often.", "Heavier always means higher carbon.", "The light member is replaced twice and the heavy member is not. Which masses enter B4?", "Name the component that is replaced."),
        ("How should service life and replacement be handled?", "The examiner wants the count.", "A study period.", "State the study period, the service life, and the component. Replacements are ceil(study/service) minus 1.", "50 and 25 give one coating replacement. The member itself is not replaced.", "Replacing the beam because the paint expired.", "Service life is uncertain by 10 years. Which count changes?", "Show the count and the product that is bought again."),
        ("How does structural safety constrain carbon optimisation?", "The examiner wants the feasible set.", "A constraint.", "A lower carbon point that fails stress or deflection is not a solution of the constrained problem.", "The light section is lower carbon and infeasible. prefer() drops it.", "The smallest carbon is the design.", "The stress limit itself is uncertain. What kind of constraint replaces a hard cut?", "Write the objective and the inequality."),
        ("What is the difference between a declared unit and a functional unit?", "The examiner wants both units.", "EPD language.", "The declared unit is the basis of the factor. The functional unit is the job. Scaling one kilogram up to the member is a model, not a relabelling.", "Steel is per kilogram. Concrete is per cubic metre. The job is one 6 m member.", "Treating 1 kg of each material as the alternatives.", "The declared unit changes from 1 kg to 1 tonne. Which decision should not change?", "Write both units in the same sentence."),
        ("How would you handle conflicting EPD datasets?", "The examiner wants a base case and a range.", "Two factors.", "Do not average them into a false precision. Pick a base case for a stated reason and run the other as a scenario. If the winner changes, say so.", "The break-even is the tool that tells you whether the conflict matters.", "Averaging two EPDs from different years and different grids.", "One EPD includes Module D and the other stops at A1-A3. Can you subtract them?", "Align modules before you compare."),
        ("What happens when uncertainty ranges overlap?", "The examiner wants the ranking demoted.", "A quantile.", "The base-case order is not identified under that uncertainty. Report the base case, the interval, and the assumption. Do not report a confident winner.", "The correlated draw and the concrete draw are separate. Overlap of those two is not automatically overlap of the member totals.", "The mean is lower, so the design is lower.", "The intervals overlap on A1-A3 and not on A-to-C. Which claim do you keep?", "Show the interval next to the decision."),
        ("How would you defend the comparison to a structural engineering professor?", "The examiner wants the limit of the claim.", "The whole course.", "Both reference members pass the classroom checks. Under the synthetic factors, steel A-to-C is lower at 80 km and at 800 km. The light section is lower and fails. The ranking dies past the break-even factor. This is not a building LCA and not a market claim.", "Quote the snapshot, the feasible flags, and the break-even.", "Steel is greener.", "The professor substitutes two real EPDs with different PCR. What survives?", "Lead with the function, the boundary, and the refusal."),
        ("What data would be required before calling the result a building-level LCA?", "The examiner wants the missing system.", "EN 15978's public abstract, not the paywalled text.", "A building and its site, a life-cycle model, EPDs or generic data used under stated rules, operational energy and water where they belong, and a report of every module. One member with synthetic factors is not that.", "EN 15978:2026 abstracts describe a building assessment. The full text was not read.", "Adding floor area to the member total.", "You have every product EPD and no energy model. Is the building assessment complete?", "List the missing modules before you use the name."),
        ("What is a product EPD?", "The examiner wants a product, not a building.", "PCR.", "A declaration for a product, on a declared unit, under product category rules, for stated modules. It is an input to a building assessment, not the assessment.", "EN 15804:2012+A2:2019 is the core PCR cited by the EN 15978:2026 abstracts. The full text was not read.", "Calling the EPD the building's carbon.", "The EPD is A1-A3 only. Which building modules are still empty?", "Keep the product boundary on the page."),
        ("What is a whole-life carbon assessment in the RICS sense?", "The examiner wants the document identified.", "The public RICS pages.", "The RICS Whole life carbon assessment for the built environment, second edition, is a professional standard for whole-life carbon, in effect from 1 July 2024, with the first edition in 2017. It is not itself an ISO LCA and not a product EPD. This course does not perform one.", "The public RICS pages say the second edition replaced the first and took full effect on 1 July 2024.", "Saying the Academy has completed a RICS assessment.", "Which modules would a RICS assessment demand that this member inventory does not have?", "Name the edition and the thing this course is not."),
        ("Why is ISO 14040 not a calculation recipe for this beam?", "The examiner wants principles kept apart from a sum.", "The ISO catalogue.", "ISO 14040:2006 plus Amendment 1:2020 states principles and a framework. ISO 14044:2006 with Amendments 1:2017 and 2:2020 states requirements and guidelines. The full texts were not read. They do not supply this course's factors.", "The catalogue pages were read. The paywalled bodies were not.", "Quoting a clause number from memory.", "Where does goal and scope sit relative to the inventory?", "Say what you read and what you did not."),
        ("What does EN 15978:2026 add that a product EPD does not?", "The examiner wants the building scale.", "A public abstract.", "Public abstracts say it assesses a building and its site over the whole life cycle, using EPD modules from EN 15804:2012+A2:2019 and generic data according to EN 15941. That is a building method. This course is a member screen.", "NSAI lists it as current with a published date of 25-03-2026. EVS lists valid from 04.05.2026. Those dates are not collapsed into one invented day.", "Treating the member total as an EN 15978 result.", "The abstract requires results for a building. You have one beam. What do you call the beam result?", "Use the standard's name only for the scope it states."),
        ("Why can 800 km of transport fail to reverse this ranking?", "The examiner wants the masses.", "A4.", "The concrete member is heavier, so extra distance increases its A4 more than the steel A4. The fixed gap does not close.", "At 800 km steel A-to-C remains lower in the snapshot.", "Any long haul reverses a material ranking.", "Which member's A4 grows faster, and why?", "Show both totals at the new distance."),
        ("What is double counting in this inventory?", "The examiner wants a repeated line.", "Units.", "Counting the steel mass in A1-A3 and again as a second per-kilogram pass, or counting recycled content in A1 and again in D.", "product() refuses a unit mismatch. It does not refuse a repeated legitimate line. The analyst has to.", "Adding a contingency factor on carbon and on mass.", "The EPD already includes fabrication and you add a fabrication factor. Where is the double count?", "Point at the two lines that describe one process."),
        ("Why is the concrete grade unspecified a limitation?", "The examiner wants the factor's technology field.", "A synthetic record.", "Cement content and grade move a real concrete factor. The teaching factor says unspecified grade. The number cannot be read as C30 or C40.", "ShellBench's 295 and 340 stay in the quote table and out of the sum.", "Calling 350 kgCO2e/m3 a C40 EPD.", "You are given a cement content. What else do you still need?", "Read the technology field aloud."),
        ("What does the cracked section change?", "The examiner wants inertia.", "Transformed section.", "Cracked inertia ignores concrete in tension and uses the bars. Gross inertia would understate deflection and misstate stresses. Tension stiffening is also ignored, which is conservative for deflection in this model and still not a code check.", "n = 200/30. k comes from the quadratic in rho_n.", "Using gross I because it is simpler.", "Cover increases and the effective depth falls. Which stress moves first?", "Say which inertia the deflection uses."),
        ("Why is the light section not the optimum?", "The examiner wants feasibility.", "An inequality.", "Its carbon is lower and its stress and deflection fail the classroom limits. Objective dominance is not feasibility.", "Stress is about 340 MPa against 120. Deflection exceeds L/250.", "Calling it optimal on an unconstrained problem and forgetting to say so.", "Relax only the deflection limit. Is the section then acceptable?", "Separate the objective value from the flags."),
        ("What is allocation doing in a recycled steel factor?", "The examiner wants the burden split.", "A boundary.", "Allocation decides how the burden of a shared process is split between the product that supplies scrap and the product that uses it. Getting both the credit and the low recycled factor spends the benefit twice.", "This course does not apply a hidden allocation. D is explicit and outside the sum.", "Ignoring allocation because the EPD already printed one number.", "The next product's EPD is also recycled content. Who owns the credit?", "Say whether D and recycled content are both claimed."),
        ("How should a cut-off be reported?", "The examiner wants the omission.", "A process list.", "Name the process and the reason it is out. Do not replace the omission with zero unless zero is a measured result.", "Formwork, connections, and fire protection are omitted. Their carbon is not entered as zero in the table.", "Leaving a blank cell that a reader sums as zero.", "The cut-off is 1 percent of mass and the factor is very high. Is the mass rule enough?", "Write the exclusion in the boundary paragraph."),
        ("What is the difference between screening and a building LCA?", "The examiner wants the claim size.", "ShellBench.", "A screening can rank options under a short boundary. A building LCA has a building functional unit and a life-cycle model. ShellBench's stored count is an A1-A3 screen per square metre. This member study is a different screen.", "The homepage says the count is not a life-cycle total.", "Upgrading a screen because the percentage looks precise.", "You add B6 from a different building. Is the screen now an LCA?", "Keep the word that matches the boundary."),
        ("Why are the browser quantiles not the project quantiles?", "The examiner wants the generator.", "Two codes.", "NumPy's Generator draws the project interval. The page uses mulberry32 and an algebraic normal approximation. Same seed does not mean the same sample.", "The laboratory text says it is not the NumPy quantile.", "Copying the browser p95 into the report.", "You need the project interval in a viva. Where do you read it?", "Name the file and the generator."),
        ("What correlation is assumed, and what is not?", "The examiner wants the assumption.", "rho.", "Steel and bar shocks share rho = 0.6 in the reported draw. That rho is not measured. Concrete is drawn separately and not added into the pair.", "Raising rho widens the sum when both coefficients are positive, for this construction.", "Saying every input was correlated because the word appears once.", "The grid changes and the mills do not share it. What happens to rho?", "Call rho an assumption in the same sentence as the interval."),
        ("How do you keep research quotes out of a teaching ranking?", "The examiner wants the flag.", "Two tables.", "A different file, a different product, and used_in_capstone false. The ranking uses only SYN- factors.", "1.55, 295, 340, 2340 kgCO2e/t, 0.120, and 28 are quotes.", "Averaging a quote with 2.0 to be fair.", "A reviewer asks you to use the diagrid factor. What sentence has to change?", "Show the two tables."),
        ("What did the ribs report actually claim?", "The examiner wants the file sentence.", "The report line.", "At commit d2f850ea59ec the report says carbon is A1-A3 only, so equal volume is equal carbon, using 0.120 kgCO2e/kg for a C32/40 description with 25 percent GGBS, reinforcement excluded, source named as IStructE 2022 Table 2.3. The book was not opened. The report asks the author to confirm.", "Equal volume is equal carbon only inside that A1-A3 boundary.", "Importing 0.120 as this course's concrete factor.", "Reinforcement is added. Is equal volume still equal carbon?", "Quote the exclusion with the factor."),
        ("What did the diagrid carbon function claim?", "The examiner wants the docstring.", "carbon_lca.py.", "The function that was read assesses A1-A3 and a specified single-event repair. Steel 1.55, glulam fossil 0.512, and a separate biogenic value are assignments. The lines read do not name an EPD.", "Commit 1f648409c1c8. This course does not rerun the search.", "Calling that function a whole-life building LCA.", "Biogenic carbon is negative. May you add it to the fossil factor without a sentence?", "Read the docstring back."),
        ("Why is an A1-A3 optimum not a whole-life optimum?", "The examiner wants a later module.", "B and C.", "Later modules can reorder options. A minimum of mill carbon ignores replacement, transport, and end of life.", "The coating is only on the steel member. A study that stops at A1-A3 misses it.", "Saying the largest term always decides the life.", "B4 grows until it exceeds the A1-A3 gap. What happens to the winner?", "Show one module that the optimum never saw."),
        ("How should operational energy be treated next to embodied carbon?", "The examiner wants B6 kept out until it exists.", "A building.", "Operational energy is a use-stage term for the building, not a property of the member factor. This inventory has none. Adding a borrowed bill from another project mixes functional units.", "No B6 line is in the snapshot.", "Calling the coating replacement operational energy.", "Both members serve a building with the same energy bill. Does the embodied ranking change?", "Say whether B6 is in the boundary."),
        ("What is a reference study period?", "The examiner wants the clock.", "50 years.", "The period over which replacements and the function are counted. It is not the age of the EPD and not automatically the reference service life of each component.", "The course uses 50 years for both members.", "Using the coating life as the study period without saying so.", "The client asks for 100 years. Which counts change?", "Write the period next to the function."),
        ("Why is waste in A5 rather than inside A1-A3?", "The examiner wants the lines separable.", "A fraction.", "The placed mass is the member. The wasted mass is a construction loss. Putting both in A1-A3 hides the site assumption.", "Steel waste is 2 percent of A1-A3. Concrete and bar waste are 5 percent.", "Inflating the quantity and also applying the fraction.", "The fabricator wastes the steel and the site wastes none. Which fraction do you keep?", "Show placed and wasted as two lines."),
        ("What would a connection allowance do?", "The examiner wants a missing mass.", "An exclusion.", "Bolts, plates, and welds add steel mass and can add a different factor. They are omitted. The omission is not a claim that connections are carbon-free.", "No connection mass is in the snapshot.", "Saying the member mass includes connections because real beams have them.", "The connection factor is higher than 2.0. Which way does the steel total move?", "Name the missing mass."),
        ("How do you read a negative total?", "The examiner wants the sign explained.", "Module D.", "A negative reported A-to-C sum would mean the boundary produced a net removal, which these positive modules do not. A negative D is a credit, reported beside the sum.", "Folding D still leaves the steel total positive in this dataset. That fact is not a reason to fold it.", "Publishing a negative number with no module label.", "Which module is allowed to be negative here, and which sum is not?", "Point at D."),
        ("What is functional equivalence failing to include?", "The examiner wants honesty.", "Fire and vibration.", "Fire, vibration, acoustics, and durability are not checked. Two members can pass the classroom beam checks and still not be equivalent in a building.", "The shared checks are span, load, supports, and L/250, plus material stress limits that are not code allowables.", "Claiming full equivalence from a bending check.", "The steel member needs a fire board. Do you keep the winner?", "List the unchecked performances."),
        ("Why pin the Python dependencies?", "The examiner wants a repeatable run.", "requirements.txt.", "NumPy, SciPy, pandas, Matplotlib, and pytest are the stack. SciPy checks a lognormal quantile. pandas writes the factor table. The page does not import them.", "A seeded draw is repeatable only on a stated library.", "Saying the browser calculated the SciPy quantile.", "A later NumPy changes a quantile in the last digit. What do you compare?", "Name the file that pins the stack."),
        ("What does a completion mark mean?", "The examiner wants the limit of the button.", "The storage key.", "academy-course-13 records a local mark. It is not a grade, not a certificate, and not evidence of professional competence.", "The key is separate from other course keys and from academy-learn-v1.", "Treating a full path of marks as a licence to sign an LCA.", "The mark is copied to another browser. Did the competence move?", "Say where the mark lives."),
        ("How would a change of indicator change the comparison?", "The examiner wants GWP identified.", "The factor record.", "The teaching indicator is a fossil GWP, not EN 15804 GWP-total. A biogenic or land-use indicator can reorder timber options. This comparison never claimed those indicators.", "The factor field says it is not GWP-total.", "Calling every GWP the same.", "You are handed GWP-biogenic for timber and GWP-fossil for steel. May you subtract them?", "Match the indicator before the arithmetic."),
        ("What is the role of the break-even distance helper?", "The examiner wants the linear model.", "Two rates.", "If two options have fixed terms and per-kilometre rates, the distance that ties them is a division. Equal rates have no tie. In this pair the factor break-even is the one that binds, not the distance.", "break_even_distance returns None when the rates match.", "Reporting a negative distance as a site that exists.", "The rates are equal and the fixed terms differ. What is the ranking at every distance?", "Say whether a tie exists."),
        ("What does Course 13 not claim?", "The examiner wants the scope of the course.", "The homepage.", "Course 13 opens the first part: a functional unit, a boundary, and a synthetic member comparison. A building LCA programme, a finished whole-life method, and Pathways 10 to 12 are not opened by that.", "The page says available now.", "Saying the Academy now teaches professional carbon assessment.", "Which sentence on the homepage would become false if you called the path finished?", "Point at the unfinished modules."),
        ("How do you defend a number you did not measure?", "The examiner wants the label.", "Synthetic.", "Label it synthetic, show the formula, show the check, and state the decision it cannot support. A labelled teaching number can still be the right classroom tool.", "Every SYN- source text contains the word synthetic.", "Dropping the label in the final slide.", "A client asks for the number without the label. What do you refuse?", "Keep the label on the result."),
        ("What remains robust if the steel factor moves a little?", "The examiner wants the stable sentences.", "The break-even.", "The infeasible light section, the separation of D, the per-kilogram reversal, and the refusal to call this a building LCA do not depend on 2.0 sitting below the break-even. The identity of the winner does.", "The break-even is above 2.", "Everything is robust because the code ran.", "The factor moves past the break-even. Which sentences do you delete?", "Split robust claims from fragile ones."),
        ("What would you put in a limitations register?", "The examiner wants omissions.", "The report.", "Synthetic factors, no EPD, no code check, no fire protection, no connections, no formwork, lumped C, no concrete Module D, no operational energy, correlation assumed, browser generator different.", "LIMITATIONS.md lists them.", "A footnote that says results may vary.", "Which single omission is most likely to move a real steel-concrete decision?", "Name the omission next to the decision it threatens."),
    ]
    if len(rows) < 45:
        raise SystemExit(f"only {len(rows)} questions")
    return "\n".join(article(i + 1, *row) for i, row in enumerate(rows))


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


def write_lessons() -> None:
    for index, (idn, file, title) in enumerate(LESSONS):
        body = lesson_page(index)
        html = page(f"Lesson {idn}. {title}", body, "../css/course.css", "../../../src/style.css")
        reject(ROOT / "lessons" / file, html)


def write_labs() -> None:
    for file, kind, title, stand in LABS:
        body = f"""<body class="course" data-lab="{kind}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 13</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Laboratory</p>
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      <p class="callout">This page does not run Python. The page does not run OpenSees. The page does not run OpenLCA or Brightway. The factors are synthetic teaching values unless a control says you typed them.</p>
      <div class="controls">{lab_controls(kind)}</div>
      <svg id="plot" class="svg-lab" viewBox="0 0 640 280" role="img" aria-label="Calculated bars"></svg>
      <p id="readout" class="step-readout" aria-live="polite"></p>
      <p><a href="../index.html">Back to the course</a></p>
    </article>
  </main>
  <script type="module" src="../js/labs.js"></script>
</body>
"""
        reject(ROOT / "labs" / file, page(title, body, "../css/course.css", "../../../src/style.css"))


def write_front() -> None:
    links = "\n".join(f'<li><a href="lessons/{file}">{idn}. {title}</a></li>' for idn, file, title in LESSONS)
    labs = "\n".join(f'<li><a href="labs/{file}">{title}</a></li>' for file, _, title, _ in LABS)
    index = f"""<body class="course wide" data-lesson="index">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">Course 13</a>
    <p class="progress" id="progress">Progress stays in this browser. A mark is not a certificate.</p>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 13</p>
      <h1>Sustainable Engineering and Carbon Assessment</h1>
      <p class="stand">From material quantities and environmental product declarations to life-cycle assessment and low-carbon structural design.</p>
      <p class="status" data-state="now">Available now</p>
      <p>This course assumes Courses 01 to 12. The browser pages compute a teaching inventory in JavaScript. This page does not run Python, OpenSees, OpenLCA, or Brightway. A script runs only when you execute it. The factors are synthetic. They are not EPDs and not a market ranking of steel and concrete.</p>
      <p>Course 13 opens the first part of Pathway 09, Sustainable engineering and carbon assessment. The pathway is available now. A whole-life carbon assessment of a building, and a professional building LCA programme, are not what this course is. Pathway 10 is opened in part by Course 14. Pathways 11 and 12 are available now as Courses 15 and 16. It is not open as a completed sustainability path.</p>
      <h2>Prerequisites</h2>
      <p>Statics, a beam check, and the Course 12 distinction between a lower objective and a feasible design. No prior LCA practice is assumed.</p>
      <h2>Learning outcomes</h2>
      <ul>
        <li>Define a functional unit, a study period, and a system boundary.</li>
        <li>Read an EPD's fields and refuse a product declaration as a building result.</li>
        <li>Compute a module sum with compatible units and a labelled factor.</li>
        <li>Keep Module D out of the A-to-C total.</li>
        <li>Reject an infeasible lower-carbon section.</li>
        <li>Defend which conclusions survive a change of factor.</li>
      </ul>
      <h2>How a lesson is organised</h2>
      <p>Intuition, then a derivation with units, then a numerical check. The evidence standard is <a href="verification/EVIDENCE.md">verification/EVIDENCE.md</a>. The matrix is <a href="verification/MATRIX.md">verification/MATRIX.md</a>. The source map is <a href="verification/SOURCE_MAP.md">verification/SOURCE_MAP.md</a>. Standards are in <a href="verification/STANDARDS.md">verification/STANDARDS.md</a>. A passing check is not a certificate.</p>
      <h2>Lessons</h2>
      <ol>
        {links}
      </ol>
      <h2>Laboratories</h2>
      <p>These pages are JavaScript. The page does not run Python, OpenSees, OpenLCA, or Brightway.</p>
      <ul>
        {labs}
      </ul>
      <h2>Assessment</h2>
      <ul>
        <li><a href="assessment.html">Written assessment and worked answers</a></li>
        <li><a href="questions.html">Oral questions</a></li>
        <li><a href="project/RUBRIC.md">Capstone rubric</a></li>
        <li><a href="applications.html">Research sources</a></li>
      </ul>
    </article>
  </main>
  <footer>
    <div class="sheet">
      <a href="../../index.html">Academy</a>
      <p>Educational text CC BY 4.0. Code MIT. Syed Nafiz Reja Hasib.</p>
    </div>
  </footer>
  <script type="module" src="js/course.js"></script>
</body>
"""
    reject(ROOT / "index.html", page("Sustainable Engineering and Carbon Assessment", index, "css/course.css", "../../src/style.css"))
    questions = f"""<body class="course wide">
  <main id="main"><article class="sheet">
    <p class="kicker">Oral defence</p>
    <h1>Questions</h1>
    <p class="stand">Forty-six questions for a defence of a structural carbon comparison. They are not a certificate.</p>
    <p>This page does not run Python. Each question states the examiner's intention, the prerequisites, a technically sound model answer, the mathematical or computational justification, a common weak answer, a follow-up, and the expected defence.</p>
    {question_bank()}
    <p><a href="index.html">Course index</a></p>
  </article></main>
</body>"""
    reject(ROOT / "questions.html", page("Course 13 questions", questions, "css/course.css", "../../src/style.css"))
    applications = """<body class="course wide">
  <main id="main"><article class="sheet">
    <p class="kicker">Sources</p>
    <h1>Research readings</h1>
    <p>This page does not run Python. This course does not rerun the research repositories. Pathway 09 is available now. It is not open as a completed carbon-assessment programme.</p>
    <h2>Classroom model</h2>
    <p>One simply supported member, span 6 m, live load 20 kN/m plus self-weight, 50 years, synthetic factors, classroom stress and deflection checks. Not a code check. Not a catalogue section.</p>
    <h2>Source implementation</h2>
    <p>ShellBench at e3a724f69782, file data/carbon_factors.csv. C30 is 295 kgCO2e/m3. C40 is 340 and is an interpolation. HRB400 is 2340 kgCO2e/t. The CSV cites GB/T 51366-2019 Appendix D from a third-party copy. That PDF was not opened here. The count is an A1-A3 screen, not a life-cycle total.</p>
    <p>ShellForm at 063352b3a0a0 reads those factors and does not copy them. This course does not rerun the form-finding.</p>
    <p>Diagrid at 1f648409c1c8, file src/diagrid_opt/carbon_lca.py. The function docstring that was read assesses A1-A3 and a specified single-event repair. Assigned values include steel 1.55, glulam fossil 0.512, a separate biogenic value, and NiTi 28. The lines read do not name an EPD.</p>
    <p>Diaphragm at 32c8121eb29e says the whole-building carbon search is not that repository. No inventory was taken from it.</p>
    <p>Ribs at d2f850ea59ec, file report/report.md. The report uses 0.120 kgCO2e/kg for an A1-A3 statement, reinforcement excluded, and names IStructE (2022) Table 2.3. The book was not opened. The report asks the author to confirm. Equal volume is equal carbon only inside that stated boundary.</p>
    <p>ShellLab at 1375fb3b4bce was recorded and was not used as a carbon inventory.</p>
    <p>None of these numbers is a capstone factor. The capstone uses only the synthetic teaching set.</p>
    <p><a href="verification/SOURCE_MAP.md">Source map</a></p>
  </article></main>
</body>"""
    reject(ROOT / "applications.html", page("Course 13 sources", applications, "css/course.css", "../../src/style.css"))
    assessment = f"""<body class="course wide">
  <main id="main"><article class="sheet">
    <h1>Written assessment</h1>
    <p>This page does not run Python. Worked answers use the synthetic teaching inventory. They are not a certificate.</p>
    <h2>Question A</h2>
    <p>Why is the per-kilogram order not the member order?</p>
    <p><strong>Worked answer.</strong> Concrete is {n('concrete_per_kg', 4)} kgCO2e/kg and steel is {n('steel_per_kg', 1)} kgCO2e/kg. The member A-to-C values are {n('steel_a_to_c', 2)} and {n('rc_a_to_c', 2)} kgCO2e. The member with more mass can still be lower when the factors and the function differ. Both factors are synthetic.</p>
    <h2>Question B</h2>
    <p>Compute steel A1-A3 from the placed mass and the factor 2.</p>
    <p><strong>Worked answer.</strong> Mass {n('steel_mass_kg', 2)} kg times 2 = {n('steel_a1a3', 1)} kgCO2e. That is A1-A3, not A-to-C, and not a result with Module D folded in.</p>
    <h2>Question C</h2>
    <p>The light section has lower carbon. Is it the design?</p>
    <p><strong>Worked answer.</strong> No. Feasible flag {n('light_feasible', 0)}. Stress {n('light_stress_MPa', 1)} MPa. A lower objective outside the feasible set is not an engineering solution.</p>
    <h2>Question D</h2>
    <p>What would you need before calling this a building-level LCA?</p>
    <p><strong>Worked answer.</strong> A building functional unit, a life-cycle model of the building and site, factors with stated provenance for every included module, operational energy if the goal includes it, and a report that does not hide exclusions. This member screen does not become that document by changing its title.</p>
  </article></main>
</body>"""
    reject(ROOT / "assessment.html", page("Course 13 assessment", assessment, "css/course.css", "../../src/style.css"))


def write_docs() -> None:
    docs = {
        "verification/STANDARDS.md": """# Standards and references

Full texts of the ISO and CEN standards below were not read. They are paywalled. The notes use public catalogue pages and abstracts only. No clause text is reproduced.

## ISO 14040:2006 and Amendment 1:2020

Life-cycle assessment, principles and framework. The ISO catalogue lists Amendment 1 as published in 2020-09 and as applying to ISO 14040:2006. The public browsing platform shows informative definitions, including life cycle and system boundary, and states that the full content is not public. This course uses those ideas in ordinary engineering language. It does not claim to apply the standard.

## ISO 14044:2006, Amendment 1:2017, and Amendment 2:2020

Requirements and guidelines. The catalogue status was checked as the current amended 2006 document. ISO 14071:2024 is a critical-review document, not a replacement of 14044. ISO 14001 is an environmental-management system standard, not an LCA method. The full text was not read.

## EN 15804:2012+A2:2019

Core rules for construction-product environmental declarations. EVS lists the amended document as valid from 16.12.2019. Public abstracts of EN 15978:2026 still cite it as the source of EPD information modules. The full text was not read. A product EPD under these rules is not a building result.

## EN 15978:2026

Assessment of environmental performance of buildings. It supersedes EN 15978:2011. NSAI lists EN 15978:2026 as current, with a published date shown as 25-03-2026. EVS lists EVS-EN 15978:2026 as valid from 04.05.2026. The iteh catalogue page states a publication date of 04 Nov 2025. Those public dates are not collapsed into one invented day. The abstracts say the document assesses a building and its site over the whole life cycle, using EPD modules from EN 15804:2012+A2:2019 and generic data according to EN 15941. The full text was not read. This course does not perform that assessment.

## RICS whole life carbon assessment, second edition

The public RICS standard page describes Whole life carbon assessment for the built environment, second edition, in full effect from 1 July 2024. A RICS journal page of 18 October 2023 says the second edition was published the previous month and is effective from 1 July 2024. A RICS news page of 4 July 2024 says the second edition came into full effect on 1 July 2024 and replaced the first edition, which was 2017. It is a whole-life carbon assessment method for built assets. It is not a product EPD and not itself an ISO life-cycle assessment. This course does not carry out that assessment.

## What the names mean here

A product EPD declares a product. A building-level LCA assesses a building. A whole-life carbon assessment, in the RICS sense, is that profession's method for built assets. An embodied-carbon screen, such as the ShellBench count or this member inventory, stops at the modules it names. An operational-energy assessment is a use-stage calculation this course does not contain.
""",
        "verification/SOURCE_MAP.md": """# Source map

Research repositories were read and not modified. None of their factors enters the capstone ranking.

| Checkout | Commit | What was read | Boundary named by the source | Used in capstone |
| --- | --- | --- | --- | --- |
| C:\\\\Users\\\\ASUS\\\\ShellBench | e3a724f69782 | data/carbon_factors.csv | A1-A3 screening factors. C40 is an interpolation. Official GB/T PDF not opened. | No |
| C:\\\\Users\\\\ASUS\\\\ShellForm | 063352b3a0a0 | The project reads ShellBench in place and does not copy the factor file. | Inherits the ShellBench screen. Not rerun. | No |
| C:\\\\Users\\\\ASUS\\\\diagrid-seismic-opt\\\\diagrid-seismic-opt | 1f648409c1c8 | src/diagrid_opt/carbon_lca.py | Docstring: A1-A3 and a specified single-event repair. No EPD named in the lines read. | No |
| C:\\\\Users\\\\ASUS\\\\diaphragm-rom-seismic | 32c8121eb29e | The brief states that whole-building carbon optimisation is not this repository. | Not an inventory. | No |
| C:\\\\Users\\\\ASUS\\\\ComputationalEngineering\\\\P2_ribs_vs_thickness | d2f850ea59ec | report/report.md | A1-A3 only, 0.120 kgCO2e/kg, reinforcement excluded. Book not opened. | No |
| C:\\\\Users\\\\ASUS\\\\ShellLab | 1375fb3b4bce | Commit recorded. No carbon inventory used. | None. | No |

Course 12's beam uses 1.55 kgCO2e/kg for a different section and a different load. It is not added to this inventory.
""",
        "verification/MATRIX.md": """# Verification matrix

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
""",
        "verification/EVIDENCE.md": """# Evidence standard

A lesson number is accepted when the same formula in Python and in js/lca.js agrees within the stated tolerance, the unit pair closes, and the factor's source label is still attached.

The structural checks are classroom limits. They are not code allowables. A carbon total is not evidence that a member is safe.

Synthetic factors are evidence about the arithmetic, not about the market. Research quotes are evidence about a file at a commit, not about this comparison.
""",
        "verification/LIMITATIONS.md": """# Limitations

- No product EPD was opened. Capstone factors are synthetic.
- The indicator is a teaching fossil GWP, not EN 15804 GWP-total.
- ISO 14040, ISO 14044, EN 15804, and EN 15978 full texts were not read.
- The members are not catalogue sections and not code checks.
- Fire protection, connections, formwork, vibration, and acoustics are omitted.
- A5 is a waste allowance, not a measured site energy.
- C is one lumped process, not C1 to C4.
- Concrete has no Module D factor. None was invented.
- Operational energy and water are absent.
- The steel-bar correlation is assumed. Concrete is sampled apart and not added to that pair.
- The browser generator is not NumPy.
- Distance does not reverse this pair. A different factor can.
- Research inventories were not rerun and were not copied into the ranking.
- A local completion mark is not professional competence.
""",
        "project/RUBRIC.md": """# Capstone rubric

The oral and written defence is judged on the argument, not on a smaller carbon number.

| Part | Passes when |
| --- | --- |
| Function | Span, load, supports, checks, and 50 years are stated, and they match for both options. |
| Boundary | Included modules and exclusions are listed. Module D is not inside the reported sum. |
| Factors | Every factor has a unit, a module, and a synthetic or source label. |
| Quantities | Placed mass and wasted mass are distinguishable. |
| Structure | An infeasible lower-carbon section is rejected in words. |
| Sensitivity | The steel-factor break-even, or an equally explicit reversal, is given. |
| Uncertainty | A mean is not the only reported uncertainty statement. Correlation is called an assumption. |
| Claim | The winner is conditional. No universal steel-versus-concrete sentence appears. |
| Building LCA | The result is not named as a building LCA or a RICS whole-life assessment. |

A browser mark does not score this rubric.
""",
        "data/DICTIONARY.md": """# Data dictionary

Teaching factors live in data/factors.csv after project/run_project.py. Each row has factor_id, material, value, unit, synthetic, indicator, modules, boundary, geography, technology, year, source, declared_unit, and conversion.

Research quotes live in data/research_quotes.json. used_in_capstone is false for every row.

Snapshot keys in project/results.json are the deterministic comparison. The monte_carlo object is a seeded NumPy draw and is not reproduced by the browser.

Units: kg, m3, kgCO2e, kgCO2e/kg, kgCO2e/m3, kgCO2e per kg-km. A per-tonne factor is divided by 1000 before it multiplies a kilogram.
""",
        "exercises/RUN.md": """# How to run the files

From this course directory, with the dependencies in requirements.txt:

```
python -m pytest -q
python -I exercises/functional_unit.py
python -I exercises/inventory.py
python -I exercises/modules_check.py
python -I solutions/hand_checks.py
python -I python/check_course.py
python project/run_project.py
```

The Academy pages do not run Python. They use js/lca.js. OpenLCA, Brightway, OpenSees, and CalculiX are not used.
""",
    }
    for name, text in docs.items():
        reject(ROOT / name, text)


def write_notebooks() -> None:
    def notebook(markdown: str, code: str) -> str:
        payload = {
            "nbformat": 4,
            "nbformat_minor": 5,
            "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}},
            "cells": [
                {"cell_type": "markdown", "metadata": {}, "source": [markdown + "\n"]},
                {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": [line + "\n" for line in code.splitlines()]},
            ],
        }
        return json.dumps(payload, indent=2)

    first = notebook(
        "The Academy page does not run Python. This notebook does, on your machine. It checks the teaching inventory only. It does not run OpenSees, OpenLCA, or Brightway.",
        "import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path('python').resolve()))\nfrom academy_lca.classroom import snapshot\nvalues = snapshot()\nassert values['steel_feasible'] == 1.0\nassert values['rc_feasible'] == 1.0\nassert values['light_feasible'] == 0.0\nassert values['steel_a_to_c'] < values['rc_a_to_c']\nassert values['steel_a_to_c'] + values['steel_d'] == values['steel_if_d_folded']\nprint(values['steel_a_to_c'], values['rc_a_to_c'])",
    )
    second = notebook(
        "The Academy page does not run Python. This notebook does, on your machine. It repeats a seeded draw. The browser laboratory does not claim these quantiles. It does not run OpenLCA or Brightway.",
        "import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path('python').resolve()))\nfrom academy_lca.monte_carlo import correlated_steel_and_bar\nfrom academy_lca.classroom import break_even_steel_factor, snapshot\nvalues = snapshot()\nfirst = correlated_steel_and_bar(13, 500, values['steel_mass_kg'], values['rc_bar_kg'], 0.6)\nsecond = correlated_steel_and_bar(13, 500, values['steel_mass_kg'], values['rc_bar_kg'], 0.6)\nassert first == second\nassert break_even_steel_factor(80.0) > 2.0\nprint(first['p50'], break_even_steel_factor(80.0))",
    )
    reject(ROOT / "notebooks" / "inventory_checks.ipynb", first + "\n")
    reject(ROOT / "notebooks" / "uncertainty_checks.ipynb", second + "\n")


def main() -> None:
    global BODIES
    BODIES = build_bodies()
    missing = [idn for idn, _, _ in LESSONS if idn not in BODIES]
    if missing:
        raise SystemExit(f"missing lessons {missing}")
    for idn, body in BODIES.items():
        for key in ("stand", "objectives", "intuition", "technical", "engineering", "worked", "python", "lab", "lab_name", "practice", "check", "mistakes", "viva_title", "viva", "research", "summary"):
            if key not in body:
                raise SystemExit(f"{idn} missing {key}")
    write_lessons()
    write_labs()
    write_front()
    write_docs()
    write_notebooks()
    print("wrote course 13 pages")


if __name__ == "__main__":
    main()

