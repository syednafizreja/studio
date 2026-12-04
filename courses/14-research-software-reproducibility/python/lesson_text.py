"""Lesson and laboratory copy for Course 14."""

from viva_bank import VIVAS

LABS = [
    {"id": "repository", "file": "repository.html", "title": "Repository anatomy explorer", "stand": "Switch the parts of a small engineering project on and off. The picture shows what is missing."},
    {"id": "git", "file": "git.html", "title": "Git change inspector", "stand": "Edit a line, stage it, and commit it. The page keeps the three places apart."},
    {"id": "config", "file": "config.html", "title": "Configuration laboratory", "stand": "Change the span and the load. The moment and the deflection move. The source token does not."},
    {"id": "dependencies", "file": "dependencies.html", "title": "Dependency and environment explorer", "stand": "Compare a version constraint with a locked version."},
    {"id": "seed", "file": "seed.html", "title": "Random-seed laboratory", "stand": "Compare two seeds with the course generator, and a counter that was not seeded."},
    {"id": "hash", "file": "hash.html", "title": "File-integrity laboratory", "stand": "Hash the text. The three characters abc have a known SHA-256 digest."},
    {"id": "tests", "file": "tests.html", "title": "Test-design laboratory", "stand": "Turn on a wrong moment formula. One test still passes. The scientific test fails."},
    {"id": "invariants", "file": "invariants.html", "title": "Engineering-invariant laboratory", "stand": "Edit the two reactions. The residual is the equilibrium check."},
    {"id": "notebook", "file": "notebook.html", "title": "Notebook-to-module workflow", "stand": "Choose a stored cell, a shared function, or a command."},
    {"id": "ci", "file": "ci.html", "title": "Continuous-integration visualiser", "stand": "Stop the picture at a failed stage. A full pass is still not a safe beam."},
    {"id": "logging", "file": "logging.html", "title": "Logging and failure laboratory", "stand": "Give the span a bad value and choose how the failure is told."},
    {"id": "manifest", "file": "manifest.html", "title": "Provenance-manifest builder", "stand": "Choose what to record. A home directory or a token is refused."},
    {"id": "audit", "file": "audit.html", "title": "Reproducibility audit laboratory", "stand": "Start from an incomplete record and see which evidence is missing."},
    {"id": "capstone", "file": "capstone.html", "title": "Capstone reproducibility audit", "stand": "Check the bundle, then try to claim that the beam was validated."},
]

LAB_CONTROLS = {
    "repository": """
        <label><input id="readme" type="checkbox" checked> README.md is present</label>
        <label><input id="src" type="checkbox" checked> Source package is present</label>
        <label><input id="data" type="checkbox" checked> data/beam.json is present</label>
        <label><input id="tests" type="checkbox"> tests/ is present</label>
        <label><input id="licence" type="checkbox"> LICENSE is present</label>
        <label><input id="ci" type="checkbox"> Continuous-integration workflow is present</label>
        <label><input id="manifest" type="checkbox"> Manifest is present</label>
    """,
    "git": """
        <label>Working tree text <textarea id="edit" rows="3">M = w*L*L/8</textarea></label>
        <div class="row-buttons">
          <button type="button" id="stage">Stage the text</button>
          <button type="button" id="commit">Commit the staged text</button>
        </div>
    """,
    "config": """
        <label>Span, m <input id="span" type="number" min="1" max="20" step="0.5" value="8"></label>
        <label>Span slider <input id="span-range" type="range" min="1" max="20" step="0.5" value="8" data-sync="span"></label>
        <label>Uniform load, N/m <input id="load" type="number" min="1000" max="30000" step="500" value="12000"></label>
        <label>Load slider <input id="load-range" type="range" min="1000" max="30000" step="500" value="12000" data-sync="load"></label>
    """,
    "dependencies": """
        <label>Requested constraint <input id="spec" type="text" value="numpy&gt;=2.3"></label>
        <label>Locked version <input id="locked" type="text" value="2.1.0"></label>
    """,
    "seed": """
        <label>Seed A <input id="seed-a" type="number" min="0" max="9999" step="1" value="14"></label>
        <label>Seed B <input id="seed-b" type="number" min="0" max="9999" step="1" value="15"></label>
        <div class="row-buttons"><button type="button" id="bump-unseeded">Draw again without a seed</button></div>
    """,
    "hash": """
        <label>File text <textarea id="filebody" rows="4">abc</textarea></label>
    """,
    "tests": """
        <label><input id="bug" type="checkbox"> Use the wrong formula w L / 8</label>
    """,
    "invariants": """
        <label>Left reaction, N <input id="left" type="number" min="0" max="200000" step="1000" value="48000"></label>
        <label>Left reaction slider <input id="left-range" type="range" min="0" max="200000" step="1000" value="48000" data-sync="left"></label>
        <label>Right reaction, N <input id="right" type="number" min="0" max="200000" step="1000" value="48000"></label>
        <label>Right reaction slider <input id="right-range" type="range" min="0" max="200000" step="1000" value="48000" data-sync="right"></label>
    """,
    "notebook": """
        <label>What the reader has <select id="mode">
          <option value="cell">A number stored in a notebook cell</option>
          <option value="module">A call to the shared function</option>
          <option value="command">The command that writes results.json</option>
        </select></label>
    """,
    "ci": """
        <label>Where the picture fails <select id="failure">
          <option value="none">No failure</option>
          <option value="install">Install step</option>
          <option value="invariant">Invariant test</option>
          <option value="output">Missing output file</option>
        </select></label>
    """,
    "logging": """
        <label>Span offered to the checker, m <input id="span-bad" type="number" min="-20" max="20" step="1" value="-8"></label>
        <label>How the failure is told <select id="style">
          <option value="silent">Silent zero</option>
          <option value="vague">The word error</option>
          <option value="traceable" selected>Field, value, and rule</option>
        </select></label>
    """,
    "manifest": """
        <label><input id="rec-config" type="checkbox" checked> Configuration values</label>
        <label><input id="rec-seed" type="checkbox" checked> Seed</label>
        <label><input id="rec-output" type="checkbox" checked> Output hash slot</label>
        <label><input id="rec-clock" type="checkbox"> Clock</label>
        <label><input id="rec-home" type="checkbox"> Home directory</label>
        <label><input id="rec-token" type="checkbox"> Access token</label>
    """,
    "audit": """
        <label><input id="q-question" type="checkbox" checked> Engineering question is written</label>
        <label><input id="q-config" type="checkbox" checked> Inputs sit outside the source</label>
        <label><input id="q-seed" type="checkbox"> Seed is recorded</label>
        <label><input id="q-test" type="checkbox"> A test has an expected number</label>
        <label><input id="q-command" type="checkbox" checked> One command repeats the run</label>
        <label><input id="q-hash" type="checkbox"> Input and output hashes</label>
        <label><input id="q-limit" type="checkbox" checked> Limitations separate verification from validation</label>
    """,
    "capstone": """
        <label><input id="c-readme" type="checkbox" checked> README</label>
        <label><input id="c-config" type="checkbox" checked> Configuration</label>
        <label><input id="c-tests" type="checkbox" checked> Tests</label>
        <label><input id="c-ci" type="checkbox" checked> Continuous-integration command</label>
        <label><input id="c-manifest" type="checkbox" checked> Manifest</label>
        <label><input id="c-report" type="checkbox" checked> Report with limitations</label>
        <label><input id="claim-valid" type="checkbox"> Claim the beam is a validated structure</label>
    """,
}

CHECKS = {
    "00": {"source": "reaction_N", "tol": "0.1", "digits": "1", "label": "Left reaction of the classroom beam, in N.", "legend": "A smooth plot supports which claim by itself?", "correct": "none", "options": [
        ("none", "None of the stronger claims.", "A curve is not yet a record, a verification, or a validation."),
        ("valid", "The beam is a validated structure.", "No measurement is in the figure."),
        ("hash", "The file hash proves the formula.", "A hash identifies bytes."),
    ]},
    "01": {"source": "moment_Nm", "tol": "0.1", "digits": "1", "label": "Classroom midspan moment, in N m.", "legend": "Where should the 8 m span live?", "correct": "config", "options": [
        ("config", "In the configuration, not inside the formula.", "The formula can stay while the case changes."),
        ("both", "Copied in the formula and the notebook.", "Two copies diverge."),
        ("plot", "Only in the axis label of the plot.", "A label is not an input file."),
    ]},
    "02": {"source": "deflection_m", "tol": "1e-6", "digits": "6", "label": "Classroom downward deflection, in m.", "legend": "Which file holds the load?", "correct": "json", "options": [
        ("json", "data/beam.json.", "The package reads it. The formula does not embed 12000."),
        ("readme", "Only the README.", "The README should point at the command, not be the only copy of the load."),
        ("env", "An environment variable.", "The course does not hide scientific inputs in the environment."),
    ]},
    "03": {"source": "seed", "tol": "0", "digits": "0", "label": "Classroom seed.", "legend": "A commit identifier names what?", "correct": "snapshot", "options": [
        ("snapshot", "One recorded snapshot of tracked files.", "The working tree can still differ."),
        ("branch", "The branch name forever.", "Names move."),
        ("laptop", "The laptop that created it.", "The manifest does not store the machine."),
    ]},
    "04": {"source": "sample_count", "tol": "0", "digits": "0", "label": "Classroom sample count.", "legend": "A useful commit message does what?", "correct": "states", "options": [
        ("states", "States the scientific change.", "A reviewer can find the reason in the history."),
        ("count", "Counts the files.", "The diff already counts lines."),
        ("valid", "Declares the model validated.", "A message cannot validate a beam."),
    ]},
    "05": {"source": "load_N_per_m", "tol": "0.1", "digits": "1", "label": "Classroom uniform load, in N/m.", "legend": "Why refuse a modulus of 210?", "correct": "unit", "options": [
        ("unit", "The field is in pascals, and 210 was probably gigapascals.", "Steel is near 2.1e11 Pa."),
        ("steel", "210 GPa is not a real steel.", "The gate is about the unit, not the grade."),
        ("hash", "210 has a bad hash.", "The loader never hashes a single number that way."),
    ]},
    "06": {"source": "span_m", "tol": "0", "digits": "0", "label": "Classroom span, in m.", "legend": "A virtual environment guarantees what?", "correct": "place", "options": [
        ("place", "A separate install location for this project.", "Versions still need a lock if you care which build ran."),
        ("bits", "Bit-identical results on every computer.", "The environment does not freeze the processor."),
        ("valid", "A validated model.", "Installation is not validation."),
    ]},
    "07": {"source": "elastic_modulus_Pa", "tol": "1", "digits": "0", "label": "Classroom elastic modulus, in Pa.", "legend": "A lockfile differs from a constraint how?", "correct": "chosen", "options": [
        ("chosen", "The lock names the version that was selected.", "A constraint such as &gt;= names a range."),
        ("same", "They are two names for one file.", "A range can be satisfied by many versions."),
        ("proof", "The lock proves scientific correctness.", "It identifies a build, not a beam."),
    ]},
    "08": {"source": "first_load_N_per_m", "tol": "0.01", "digits": "3", "label": "First sampled load for seed 14, in N/m.", "legend": "A seed is enough when?", "correct": "never", "options": [
        ("never", "Never by itself. The generator and the count matter too.", "Seed 14 in another library is a different sequence."),
        ("always", "Always, for any library.", "The algorithm is part of the method."),
        ("valid", "When the tests pass.", "Tests do not turn a seed into a measurement."),
    ]},
    "09": {"source": "stress_Pa", "tol": "1", "digits": "0", "label": "Classroom extreme-fibre stress, in Pa.", "legend": "A matching SHA-256 proves what?", "correct": "bytes", "options": [
        ("bytes", "The bytes match under that hash.", "It does not prove the formula."),
        ("safe", "The beam is safe.", "Safety is not a property of a digest."),
        ("author", "Who wrote the file.", "A hash is not a signature."),
    ]},
    "10": {"source": "moment_Nm", "tol": "0.1", "digits": "1", "label": "Classroom midspan moment, in N m.", "legend": "Which test is weak?", "correct": "none", "options": [
        ("none", "A test that only checks that a number came back.", "w L / 8 still returns a number."),
        ("formula", "A test that expects w L^2 / 8.", "That is the scientific expectation."),
        ("cli", "A test that a bad span writes no results file.", "That checks a real failure path."),
    ]},
    "11": {"source": "integrated_deflection_m", "tol": "1e-6", "digits": "6", "label": "Integrated midspan deflection, in m.", "legend": "The fraction 8/525 m is what?", "correct": "closed", "options": [
        ("closed", "The closed form for these inputs.", "The integrator is a second method and is not bit-identical."),
        ("measure", "A laboratory measurement.", "No dial gauge is in the course."),
        ("code", "An allowable deflection.", "No code clause is applied."),
    ]},
    "12": {"source": "equilibrium_residual_N", "tol": "1e-6", "digits": "1", "label": "Vertical equilibrium residual, in N.", "legend": "Doubling the modulus should do what?", "correct": "half", "options": [
        ("half", "Halve the deflection and leave the moment.", "Moment is statics. Deflection uses EI."),
        ("both", "Halve both the moment and the deflection.", "E is not in the moment."),
        ("none", "Change nothing.", "The deflection depends on E."),
    ]},
    "13": {"source": "deflection_m", "tol": "1e-6", "digits": "6", "label": "Closed-form downward deflection, in m.", "legend": "A stored notebook output is dangerous because?", "correct": "stale", "options": [
        ("stale", "It can show a run that the current cells would not repeat.", "Order and leftovers matter."),
        ("always", "Notebooks cannot store numbers.", "They can, which is the hazard."),
        ("valid", "It validates the beam.", "A cell is not an experiment on a structure."),
    ]},
    "14": {"source": "reaction_N", "tol": "0.1", "digits": "1", "label": "Left reaction, in N.", "legend": "A refused negative span should produce what?", "correct": "no-file", "options": [
        ("no-file", "A non-zero status and no success file.", "Zero must not be stored as a deflection."),
        ("zero", "A results file with deflection 0.", "A later mean would treat it as a beam."),
        ("plot", "A smooth plot through the origin.", "There is no beam to plot."),
    ]},
    "15": {"source": "sample_count", "tol": "0", "digits": "0", "label": "Sample count.", "legend": "A green badge means what?", "correct": "commands", "options": [
        ("commands", "Those workflow commands exited successfully.", "Read the workflow before you quote the colour."),
        ("true", "The science is true.", "The badge does not know your question."),
        ("valid", "The structure is validated.", "Validation is not a job status."),
    ]},
    "16": {"source": "stress_Pa", "tol": "1", "digits": "0", "label": "Extreme-fibre stress, in Pa.", "legend": "The published command should match what?", "correct": "readme", "options": [
        ("readme", "The command a reader is told to run.", "Two commands are two experiments unless you explain the difference."),
        ("editor", "Whatever was last typed in an editor.", "An unrecorded session is not the method."),
        ("badge", "Only the badge colour.", "The colour has no arguments."),
    ]},
    "17": {"source": "first_load_N_per_m", "tol": "0.01", "digits": "3", "label": "First sampled load, in N/m.", "legend": "The clock belongs where?", "correct": "run", "options": [
        ("run", "In the run metadata, not in the experiment identifier.", "Two equal runs happen at different times."),
        ("id", "Inside the experiment identifier.", "The identifier would change every second."),
        ("home", "Beside the home directory.", "The home directory is not recorded."),
    ]},
    "18": {"source": "deflection_m", "tol": "1e-6", "digits": "6", "label": "Downward deflection, in m.", "legend": "A container fails to guarantee what?", "correct": "truth", "options": [
        ("truth", "That the model is true, and that the host kernel is pinned.", "An image is a user-space snapshot."),
        ("nothing", "Nothing. An image settles every question.", "It does not."),
        ("files", "That you can name the files you copied in.", "You can, and you still should."),
    ]},
    "19": {"source": "moment_Nm", "tol": "0.1", "digits": "1", "label": "Midspan moment, in N m.", "legend": "A licence and a citation differ how?", "correct": "both", "options": [
        ("both", "The licence says what you may do. The citation says how to name the work.", "Neither is a DOI unless you deposit one."),
        ("same", "They are the same paragraph.", "Permission is not attribution."),
        ("doi", "The licence creates a DOI.", "This course has no DOI."),
    ]},
    "20": {"source": "reaction_N", "tol": "0.1", "digits": "1", "label": "Left reaction, in N.", "legend": "Repeating 8/525 m on another day is what?", "correct": "repeat", "options": [
        ("repeat", "A repeat of the calculation, not a validation.", "The same formula twice is not a measurement."),
        ("valid", "Validation against a built beam.", "No built beam was measured."),
        ("code", "A design-code check.", "No clause was applied."),
    ]},
}


def _p(items: list[str]) -> str:
    return "\n".join(f"<p>{item}</p>" for item in items)


def _lesson(**kwargs):
    kwargs["technical"] = _p(kwargs["technical"])
    kwargs["engineering"] = _p(kwargs["engineering"])
    return kwargs


_FLOW = """<svg class="flow" viewBox="0 0 920 72" role="img" aria-label="Question, inputs, configuration, code, tests, execution, results, provenance, report">
<rect x="4" y="16" width="90" height="40" fill="none" stroke="#22d3ee"></rect>
<text x="49" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Question</text>
<text x="100" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="114" y="16" width="70" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="149" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Inputs</text>
<text x="190" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="202" y="16" width="110" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="257" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Configuration</text>
<text x="318" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="330" y="16" width="70" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="365" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Code</text>
<text x="406" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="418" y="16" width="70" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="453" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Tests</text>
<text x="494" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="506" y="16" width="90" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="551" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Execution</text>
<text x="602" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="614" y="16" width="80" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="654" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Results</text>
<text x="700" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="712" y="16" width="90" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="757" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Provenance</text>
<text x="808" y="40" fill="#9aa3ab" font-size="12">&gt;</text>
<rect x="820" y="16" width="80" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="860" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Report</text>
</svg>"""

_FAIL = """<svg class="flow" viewBox="0 0 760 72" role="img" aria-label="Change, test failure, diagnosis, correction, new commit, re-execution">
<rect x="4" y="16" width="80" height="40" fill="none" stroke="#c6b59a"></rect>
<text x="44" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Change</text>
<rect x="100" y="16" width="110" height="40" fill="none" stroke="#c6b59a"></rect>
<text x="155" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Test failure</text>
<rect x="226" y="16" width="100" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="276" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Diagnosis</text>
<rect x="342" y="16" width="110" height="40" fill="none" stroke="#ecebe8"></rect>
<text x="397" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Correction</text>
<rect x="468" y="16" width="120" height="40" fill="none" stroke="#22d3ee"></rect>
<text x="528" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">New commit</text>
<rect x="604" y="16" width="130" height="40" fill="none" stroke="#22d3ee"></rect>
<text x="669" y="40" fill="#ecebe8" font-size="11" text-anchor="middle">Re-execution</text>
</svg>"""

_BEAM = """<svg class="flow" viewBox="0 0 640 160" role="img" aria-label="Simply supported beam with a uniform downward load, span L, reactions w L over 2">
<line x1="40" y1="70" x2="600" y2="70" stroke="#ecebe8" stroke-width="3"></line>
<polygon points="40,70 28,98 52,98" fill="none" stroke="#22d3ee"></polygon>
<circle cx="600" cy="86" r="10" fill="none" stroke="#22d3ee"></circle>
<line x1="580" y1="98" x2="620" y2="98" stroke="#22d3ee"></line>
<path d="M80 40 l20 16 M140 40 l20 16 M200 40 l20 16 M260 40 l20 16 M320 40 l20 16 M380 40 l20 16 M440 40 l20 16 M500 40 l20 16" fill="none" stroke="#c6b59a"></path>
<text x="320" y="130" fill="#ecebe8" font-size="14" text-anchor="middle">L = 8 m, w = 12000 N/m, reactions 48000 N</text>
</svg>"""

LESSONS = [
    _lesson(
        id="00", file="00-reproducible.html", title="What makes computational research reproducible?",
        stand="A program that runs, a test that passes, a repeated command, a checked equation, a comparison with the world, and a conclusion are six different claims.",
        objectives=["Separate execution, testing, reproducibility, verification, validation, and a supported conclusion.", "State the National Academies sense of reproducibility and of replicability without treating them as one word.", "Say what this course will not certify."],
        intuition=["You can watch a script finish and still be unable to say what load it used.", "A classmate can get your figure and still not have your method, if the figure was saved from a notebook you cannot re-open in the same state.", "The wish for one reassuring word, such as reliable, is how these claims get collapsed."],
        technical=["The National Academies of Sciences, Engineering, and Medicine, in Reproducibility and Replicability in Science (2019), use reproducibility for consistent computational results from the same input data, steps, methods, code, and conditions of analysis. They use replicability for consistent results across studies that ask the same question and collect their own data. They name generalizability as a further question about other contexts. The report is at doi 10.17226/25303.", "None of those three is the statement that a structural model is valid for a purpose. Validation here means a comparison with the physical question you claimed to answer. Verification means a comparison with a known consequence of the equations. A test suite can serve verification when the expected values come from those consequences. A test suite that only checks that functions return is not even that.", "Wilson and colleagues (2014, doi 10.1371/journal.pbio.1001745) and Sandve and colleagues (2013, doi 10.1371/journal.pcbi.1003285) give working habits: version control, small changes, tests, and a record of how a number was produced. Those habits support reproducibility. They do not replace a free-body diagram."],
        engineering=["The path this course uses is question, inputs, configuration, code, tests, execution, results, provenance, report. The failure path is change, test failure, diagnosis, correction, new commit, re-execution. A green badge sits on the execution step only.", _FLOW, "The classroom object is an 8 m simply supported beam with a uniform load of 12000 N/m. It is here so that every later habit has a number with a unit. It is not a building and not the Course 12 rectangular optimiser."],
        worked=["Each reaction is w L / 2 = 12000 times 8 / 2 = 48000 N.", "The midspan sagging moment is w L^2 / 8 = 12000 times 64 / 8 = 96000 N m.", "Those two lines are statics. They do not involve a computer. A script that prints them has executed. It has not yet been tested, reproduced by someone else, or compared with a beam in a laboratory."],
        python="The package entry is <code>python/academy_repro</code>. <code>python/check_course.py</code> prints the classroom snapshot as JSON.",
        lab="audit.html", lab_name="Reproducibility audit laboratory",
        practice=["Write six sentences, one for each claim, about the 48000 N reaction. At least three of the sentences should be refusals.", "Open the audit laboratory and leave the seed and the tests switched off. Say which claim fails."],
        mistakes=["Calling a finished script a reproducible study.", "Calling a passing test a validation.", "Using reproducibility and replicability as synonyms."],
        vivas=[0, 1, 2],
        research=["A later shell study or carbon study in this Academy still needs its own record. Finishing this course does not supply that record.", "Further reading: National Academies (2019), doi 10.17226/25303, executive summary. The Turing Way, Reproducible research, https://book.the-turing-way.org/reproducible-research/reproducible-research ."],
        summary="Learn the six claims as six claims. The rest of the course builds a record for one beam and keeps saying which claim that record supports.",
    ),
    _lesson(
        id="01", file="01-script.html", title="From a script to a research software project",
        stand="A single file that sets the load and prints a moment can be the right first draft. It is a poor final record.",
        objectives=["Move a scientific input out of a formula.", "Name the smallest set of files another person needs.", "Point at one command instead of a remembered sequence."],
        intuition=["The first working script is a notebook of your own memory. The numbers are whatever you typed while you were thinking.", "The pain arrives when you change the span in the formula, forget you also typed it in a plot title, and defend the old title.", "A project is the same physics with the memory written down."],
        technical=["Treat the program as a function from declared inputs to declared outputs. Inputs are span, load, modulus, second moment, depth, seed, and sample count, with units. Outputs are reactions, moment, stress, deflection, a sample table, a report, and a manifest.", "The function should fail when an input is not in the unit the name states. That failure is part of the project. A script that swaps a bad value for a default and continues has hidden the case you think you ran.", "Sandve and colleagues ask you to keep track of how every result was produced and to avoid manual steps you cannot replay. A project is that request made concrete."],
        engineering=["Start from a file that contains both <code>w = 12000</code> and <code>M = w * L ** 2 / 8</code>. Split it. The JSON file holds w and L. The function receives them as arguments. The test holds 96000, derived in the test file. The command runs the split.", "The README then has somewhere to point. It does not need a second copy of the arithmetic."],
        worked=["Classroom span 8 m and load 12000 N/m give moment 96000 N m. After the split, changing the JSON to 10 m changes the moment to 12000 times 100 / 8 = 150000 N m without a change to the function.", "If the 8 remains inside the function, the JSON and the function disagree and the diff does not show which one you meant."],
        python="<code>academy_repro.config</code> loads the JSON. <code>academy_repro.model</code> does not contain the number 12000.",
        lab="repository.html", lab_name="Repository anatomy explorer",
        practice=["Sketch the one-file version and the split version of the moment calculation. Circle the line a reviewer would read to find the load."],
        mistakes=["Creating directories and leaving the load in the formula.", "Documenting a twelve-step session as the way to get the number.", "Printing a result and not naming the file it was written to."],
        vivas=[3, 4, 5],
        research=["This split is the one used later for a finite-element input deck or a carbon inventory: the case is data, the method is code.", "Further reading: Wilson et al. (2014), doi 10.1371/journal.pbio.1001745, on writing programs for people and making incremental changes."],
        summary="A research project is the script plus a place for inputs, a test with an expectation, and a command. The physics can stay small.",
    ),
    _lesson(
        id="02", file="02-anatomy.html", title="Anatomy of a well-structured engineering repository",
        stand="Each kind of file has a job. Mixing the jobs is how a review misses a changed load.",
        objectives=["Place code, configuration, tests, outputs, and the licence in different roles.", "Say what does not belong in the tree.", "Read this course's tree as an example, not as the only legal layout."],
        intuition=["A kitchen puts knives in one place so that a guest does not find them in the flour.", "A repository is the same idea. The guest is the reviewer who has an hour.", "A clever layout that only you can navigate has failed the guest."],
        technical=["A small engineering tree can be: README, licence, configuration and other inputs, a package, tests, a command, continuous integration at the repository root, and an output directory that the command creates. Generated files are either rebuilt by that command or stored with a note that says they were generated.", "Secrets, caches, and editor state do not belong in the record. A virtual environment directory is a cache of an install. The lock or the requirements file is the record.", "The Academy keeps this course under <code>courses/14-research-software-reproducibility/</code>. The live workflow is <code>.github/workflows/test.yml</code> at the repository root, because that is where GitHub looks. A copy of the idea sits in <code>ci/example-test.yml</code> so the lesson can point at a short file."],
        engineering=["<code>data/beam.json</code> is the case. <code>python/academy_repro/</code> is the method. <code>tests/test_repro.py</code> is the expectation. <code>project/REPORT.md</code> is the prose. <code>project/run/</code> is one generated run and can be rebuilt.", "The package refuses unknown keys. A file named like the configuration but with a typo in a field does not silently become the classroom beam."],
        worked=["If a reviewer is asked where the 210 GPa lives, the answer is <code>elastic_modulus_Pa</code> in <code>data/beam.json</code>, value 210000000000. It is not a literal in <code>model.py</code>.", "If they are asked where to look after a failure, the answer is the test name and the log line, not a screenshot of the editor."],
        python="The layout is the course directory itself. <code>exercises/RUN.md</code> is the map of commands.",
        lab="repository.html", lab_name="Repository anatomy explorer",
        practice=["In the laboratory, switch tests off and licence off. Write the sentence you would send back to the author for each missing part."],
        mistakes=["Storing the only copy of a result in a folder named temp.", "Committing an environment directory and not the lock.", "Hiding a token in a configuration file because the file is already private."],
        vivas=[6, 7, 8],
        research=["The same anatomy scales to a campaign: one configuration per case, one output directory per case, one test that a single case still matches a benchmark.", "Further reading: The Turing Way, reproducible research guide, https://book.the-turing-way.org/reproducible-research/reproducible-research ."],
        summary="Give every kind of information a place a stranger can guess. Then keep secrets and caches out of those places.",
    ),
    _lesson(
        id="03", file="03-git.html", title="Git fundamentals: commits, branches, diffs, and history",
        stand="Git stores snapshots. The working tree, the staging area, and the commit are three different places.",
        objectives=["Say what a commit contains.", "Read a diff as a set of changed lines, with a limit.", "Explain why a branch name is not a result."],
        intuition=["Saving a file in an editor updates the working tree. It does not write history.", "Staging is you pointing at the changes you mean to record. The commit is the record.", "A branch is a movable name for a commit, like a bookmark. Bookmarks are not the pages."],
        technical=["A commit has a tree of tracked files, a parent (or none, for the first commit), metadata, a message, and an identifier. <code>git status</code> tells you how the working tree and the index differ from that commit. <code>git diff</code> shows the line changes. <code>git log</code> shows the messages you will wish you had written carefully.", "The identifier is a hash of the commit object. It is not a hash of the scientific inputs alone. Our manifest stores it as <code>source_revision</code> when the command can see a repository, and stores the word unavailable otherwise. It stores <code>worktree_dirty</code> as a boolean and does not copy the file names from <code>git status</code>, because those names can be private.", "Official reference: https://git-scm.com/docs and the Pro Git book at https://git-scm.com/book/en/v2 ."],
        engineering=["The laboratory is a picture of the three places. The buttons do not run Git. The package runs Git only for the revision and the dirty flag.", "A one-line change from 12000 to 12001 in the JSON is a small diff and an 8 N m change in midspan moment, because the derivative of w L^2 / 8 with respect to w is L^2 / 8 = 8 m^2. Review the number, not the size of the diff."],
        worked=["Suppose the working tree says <code>M = w*L/8</code> and the last commit says <code>M = w*L*L/8</code>. The history still contains the right formula. The file you would run does not, until you commit or you discard the edit.", "That is why a paper must say the revision that was run, and why a dirty tree needs to be admitted."],
        python="See <code>academy_repro.provenance.source_state</code>. It does not record the status text.",
        lab="git.html", lab_name="Git change inspector",
        practice=["In the laboratory, change the text, stage it, and commit it. Then change the text again and do not stage it. Say which version a new clone would have."],
        mistakes=["Calling every save a commit.", "Trusting a branch named final.", "Reviewing a notebook diff as if it were only the formula, when it also stores outputs."],
        vivas=[9, 10, 11],
        research=["History is what lets a methods section say that the load changed on a given commit and the curvature equation did not.", "Further reading: https://git-scm.com/docs/git-commit and https://git-scm.com/docs/git-diff ."],
        summary="A commit is a snapshot with an identity. A dirty tree means the snapshot is not the whole story. Say so.",
    ),
    _lesson(
        id="04", file="04-commits.html", title="Writing meaningful commits and reviewing changes",
        stand="The message is the index to the diff. A reviewer who trusts the message and skips the diff will still need the message to be true.",
        objectives=["Write a message that states the scientific change.", "Review a numerical diff with one invariant in mind.", "Refuse a message that claims validation the diff does not contain."],
        intuition=["'Update' is what you type when you want the commit to exist. It is useless six weeks later.", "A short diff feels safe. A sign change is one character.", "Review is reading the equation, running the test, and asking whether the expected value has an origin outside the patch."],
        technical=["A useful message names the quantity and the direction of the change: the seed is now recorded, the modulus gate now rejects values entered in gigapascals, the integrator sign now matches downward-positive deflection. It does not say 'misc'.", "Review of a formula asks: does the diff match the stated equation, do the tests encode that equation independently, and did a public number move on purpose? Doubling E must halve deflection and leave moment unchanged. You can check that on paper while you read.", "If the only change is a comment, say that behaviour is unchanged. If a sample file moves because the generator changed, say that the generator changed. Do not let a tool rewrite analytical expectations to force a green suite."],
        engineering=["The failure path is the review path. A red test is a diagnosis, not an embarrassment to be overwritten.", _FAIL, "This course's own commits should be readable in that style. The message for the course states that it adds the course. It does not say that a beam was validated."],
        worked=["A bad message: 'fix beam'. A better message: 'Compare the integrated deflection with 8/525 m instead of taking the absolute value'. The second message tells a later reader which sign convention was at stake.", "A review question for that commit: does the test still use the positive downward value, and does the docstring state EI v'' = -M?"],
        python="The tests live in <code>tests/test_repro.py</code>. Read the fraction before you read the assertion.",
        lab="git.html", lab_name="Git change inspector",
        practice=["Rewrite three vague messages from a fictional history: 'stuff', 'final', and 'numbers'. Each rewrite should say what a reviewer would check."],
        mistakes=["Approving a tidy diff that changes a factor.", "Using a cleanup message to hide a unit change.", "Updating 8/525 because the code moved."],
        vivas=[12, 13, 14],
        research=["Code review is one of the practices in Wilson et al. (2014). In a computational paper it is also how coauthors share responsibility for a number.", "Further reading: https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project ."],
        summary="Write messages you can defend. Review diffs against an invariant, not against the feeling that the code looks finished.",
    ),
    _lesson(
        id="05", file="05-configuration.html", title="Separating scientific inputs, configuration, and code",
        stand="The load is a decision about the question. The formula is a decision about the model. They do not belong on the same line.",
        objectives=["Validate units at the boundary.", "Hash the parsed configuration separately from the raw file.", "Refuse a typo instead of running a default."],
        intuition=["A constant in the source feels convenient until two papers cite two different constants and the function looks the same.", "A default that fills in for a missing key feels kind until you analyse the wrong building.", "The configuration file is the place a non-programmer collaborator can read the case."],
        technical=["The schema <code>academy_repro.beam.v1</code> requires SI units and a fixed set of fields. Span must be positive and at most 200 m, because a number near 8000 was probably typed in millimetres. Modulus must lie between 1e9 and 1e12 Pa, because 210 was probably typed in gigapascals. Unknown keys are errors. Missing keys are errors.", "Canonical JSON sorts keys and uses a compact separator. Its SHA-256 is the experiment identifier. The raw file has its own SHA-256. Different whitespace, same values: the raw hashes differ and the identifier matches. That is intentional.", "The identifier does not include the clock, the path, or the source code. Those have their own fields or are omitted on purpose."],
        engineering=["<code>BeamConfig</code> is frozen. Callers cannot quietly change the span after validation.", "The CLI logs the field and returns status 2 before any results file is written. A bad file does not look like a successful beam."],
        worked=["Classroom load 12000 N/m, span 8 m, modulus 210000000000 Pa, second moment 0.0002 m^4, depth 0.3 m, seed 14, 24 samples, load log-standard deviation 0.05, modulus log-standard deviation 0.03.", "A file with modulus 210 fails. No deflection is produced. The correct repair is to write 210000000000, not to widen the gate until 210 fits."],
        python="<code>academy_repro.config.validate</code> is the gate. <code>canonical_json</code> is the text that is hashed.",
        lab="config.html", lab_name="Configuration laboratory",
        practice=["In the laboratory, move the load and watch the moment. Then explain why the source token in the readout stays put."],
        mistakes=["Keeping a second copy of the span in a plot script.", "Accepting extra JSON keys.", "Storing the only copy of the seed in a shell variable you do not record."],
        vivas=[15, 16, 17],
        research=["The same gate is what you want on a ground-motion scale factor or a carbon emission factor: a unit error should stop the study.", "Further reading: the course file <code>data/DICTIONARY.md</code> and https://docs.python.org/3/library/json.html ."],
        summary="Parse inputs at the boundary, name their units, and hash the values you actually used. Do not hash the accident of whitespace and call it a new study.",
    ),
    _lesson(
        id="06", file="06-environments.html", title="Python environments, dependencies, and version control",
        stand="An environment is where code runs. A commit is which code you meant. You need both sentences.",
        objectives=["Explain a virtual environment without claiming it pins the world.", "Record the Python version on purpose.", "Keep a test tool off the scientific execution path when it is not part of the result."],
        intuition=["Two projects can both say they use Python and still import different libraries.", "A virtual environment is a wall between installers. It is not a photograph of the processor.", "The temptation is to export every installed package, including ones the beam never imports, and call that rigour. It is noise, and it can leak paths."],
        technical=["Python's <code>venv</code> module creates an isolated install location. The official description is at https://docs.python.org/3/library/venv.html . Packages you install there are the ones import will find when that environment is active. The beam calculation imports the standard library only. pytest is installed to run tests. The manifest says <code>third_party_on_execution_path</code> is none, and names the package version of <code>academy_repro</code>.", "The Python version is recorded because formatting and floating-point details can move between versions, and because a later addition of a library will need a place to be written down. Recording it does not freeze bit identity on every machine.", "Isolated mode, <code>python -I</code>, ignores <code>PYTHONPATH</code> and does not add the current directory to the path. That is why the published command is <code>python -I python/run_cli.py</code>, which inserts its own directory and then parses arguments. The choice is documented so a reader is not surprised."],
        engineering=["Do not instruct a reader to <code>pip install</code> the world. The requirements file lists pytest. The scientific command runs without NumPy.", "If you later import NumPy, you add its version to the manifest on purpose. You do not dump <code>pip freeze</code> from a laptop that also has unrelated tools."],
        worked=["The classroom deflection does not change if a classmate has NumPy 2 installed, because the code does not import NumPy. That is a feature of a small teaching model. It would be a bug in a study that pretended to use NumPy and did not record it.", "The span in the snapshot is 8 m. That check does not need a third-party array library."],
        python="<code>academy_repro.provenance.build_manifest</code> writes the Python version from <code>sys.version</code> and the package version constant. It does not call the installer.",
        lab="dependencies.html", lab_name="Dependency and environment explorer",
        practice=["List what the beam imports. Then list what the test run installs. Keep the two lists separate."],
        mistakes=["Equating a virtual environment with a reproducible paper.", "Freezing the entire machine image into the methods section when the code uses the standard library.", "Relying on a global <code>pip install</code> that the reader does not have."],
        vivas=[18, 19, 20],
        research=["Environment records matter more as soon as a solver library enters. The habit is cheaper to learn on a beam that does not need one.", "Further reading: https://docs.python.org/3/tutorial/venv.html and https://packaging.python.org/en/latest/tutorials/installing-packages/ ."],
        summary="Say which Python you ran and which libraries the result imports. Do not confuse an install location with a proof.",
    ),
    _lesson(
        id="07", file="07-lockfiles.html", title="Lockfiles, dependency drift, and environment provenance",
        stand="A constraint says what you would accept. A lock says what you actually ran. Drift is the gap between them.",
        objectives=["Read a lower bound and a pinned version as different sentences.", "Give one mechanism for a numerical change with no commit in your own formula.", "Say what this course locks and what it deliberately does not."],
        intuition=["'At least version 2' is a promise about the future that the future can keep in many ways.", "The install you did on Tuesday is a fact. Write the fact down if Tuesday's numbers are the ones in the paper.", "A library can change a default inside a version range you already accepted."],
        technical=["A specification such as <code>pytest&gt;=8.3</code> admits many releases. A lockfile from a resolver, such as those produced by tools described in the Python packaging guides, names the chosen versions, including dependencies of dependencies. The official packaging discussion starts at https://packaging.python.org/ .", "Dependency drift means the code that runs is not the code you think you reviewed, because a dependency moved. Unlocked installs, a lock that no longer satisfies the specification, and a system numerical library are three routes.", "This course does not pretend that <code>requirements.txt</code> is a lock of a numerical stack. There is no numerical stack on the execution path. The lesson is the distinction, practised on a picture of NumPy versions in the laboratory, which does not install NumPy."],
        engineering=["The laboratory starts from a request of numpy at or above 2.3 and a lock of 2.1.0. The lock does not satisfy the request. That is the picture of drift. Changing the locked text to 2.3.1 makes the picture agree. Nothing is installed.", "If your own study uses a solver, the continuous-integration job should install from the lock and fail when the lock and the specification disagree."],
        worked=["Suppose a finite-element library changes the default quadrature between two versions that both satisfy <code>&gt;=1</code>. Moments can move slightly with no change to your element routine. The honest record is the resolved version plus a test with a tolerance you can justify. The dishonest record is the range alone and a claim of bit identity.", "For this beam the analogue is already closed: there is no such library, and the manifest says so."],
        python="The manifest field <code>dependencies</code> is hand-built. It is not the output of an installer command that might include local paths.",
        lab="dependencies.html", lab_name="Dependency and environment explorer",
        practice=["Change the locked version in the laboratory until the readout says the constraint is satisfied. Then set it back and write one sentence defining drift."],
        mistakes=["Calling every requirements file a lock.", "Ignoring a system BLAS because it is not in <code>pip freeze</code>.", "Updating a lock and not saying that results may move."],
        vivas=[21, 22, 23],
        research=["Drift is one reason two clones of the same commit can disagree. The dirty flag and the seed are the other reasons this course can demonstrate without a large solver.", "Further reading: https://packaging.python.org/en/latest/guides/writing-pyproject-toml/ ."],
        summary="Write the range and the resolved version as different facts. This course has a range for pytest and no numerical lock, because the beam does not import a numerical library.",
    ),
    _lesson(
        id="08", file="08-seeds.html", title="Deterministic computation, random seeds, and stochastic studies",
        stand="A seed repeats a sequence. It does not make an uncertain load certain, and it does not name the generator.",
        objectives=["State the generator this course uses.", "Show that the same seed repeats and a different seed moves.", "Keep the nominal beam separate from the sample mean."],
        intuition=["Without a seed, 'the mean deflection' is a number you cannot show again.", "With only a seed, a classmate using another library will generate a different file and think your result is wrong.", "The nominal 8 m beam is still there. The samples are a second question."],
        technical=["The course generator is the recurrence next = (1664525 * state + 1013904223) modulo 2^32, then Box-Muller from two uniform draws on (0, 1) using (state + 1/2) / 2^32. A factor is exp(sigma * z). Sigma is a log-standard deviation, not a coefficient of variation. The sequence is not <code>numpy.random</code> and not <code>random.Random</code>.", "Sandve and colleagues, rule on randomness in the 2013 paper (doi 10.1371/journal.pcbi.1003285), tell you to note the seeds. The generator has to travel with the seed. Both are in the manifest under the name <code>lcg-1664525-box-muller</code>.", "The same seed and count repeat <code>samples.csv</code> byte for byte, including the twelve-digit formatting. A different seed is a different draw from the same model, not a second physical beam."],
        engineering=["The deterministic deflection uses the nominal load and does not read the seed. Quoting the sample mean in place of 8/525 m answers a different question.", "The JavaScript twin uses the same integers so the page can show the same first load. The page still does not run the package. The first classroom load is 11072.768 N/m to three decimals."],
        worked=["Seed 14, 24 samples, load sigma 0.05, modulus sigma 0.03. The first load factor scales 12000 N/m down to about 11072.768 N/m. Run the command twice and the CSV matches. Change the seed to 15 and the first row moves.", "An unseeded counter in the laboratory changes because nothing was stored. That is the failure mode the JSON seed exists to prevent."],
        python="<code>academy_repro.sampling.iter_samples</code> is the sequence. The test calls it twice and compares loads.",
        lab="seed.html", lab_name="Random-seed laboratory",
        practice=["Set both seeds to 14 and read the two loads. Then press the unseeded button twice and explain why that column is not the package."],
        mistakes=["Writing 'we set a seed' and not the algorithm.", "Treating the sample mean as a measured mean or as a confidence interval.", "Using NumPy's seed and expecting this CSV."],
        vivas=[24, 25, 26],
        research=["A seismic study with a random ground-motion suite has the same duty: the suite, the seed, and the selection rule. The beam is the small version.", "Further reading: Sandve et al. (2013), doi 10.1371/journal.pcbi.1003285, and Python's <code>random</code> documentation only as a contrast: https://docs.python.org/3/library/random.html ."],
        summary="Record the seed, the generator, the distribution, and the count. Repeat the file. Do not promote the sample to a physical truth.",
    ),
    _lesson(
        id="09", file="09-hashes.html", title="Data provenance, file integrity, and cryptographic hashes",
        stand="A hash names bytes. It does not know whether the bytes are the right science.",
        objectives=["Use SHA-256 as an identity check.", "Separate a raw file hash from a canonical value hash.", "Keep the clock out of the scientific file."],
        intuition=["Copying a file through email can corrupt it. A digest tells you whether the bytes survived.", "The same tool cannot tell you whether the file was the right file to send.", "If the digest is stored inside the file it hashes, the act of storing it changes the file. Order matters."],
        technical=["SHA-256 is specified in FIPS 180-4, https://csrc.nist.gov/publications/detail/fips/180/4/final . The digest of the three characters abc is ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad. The laboratory checks that vector. One changed character changes the digest.", "We hash the raw input file, the canonical configuration, and each output file. The experiment identifier is the canonical hash. Whitespace-only edits move the raw hash and not the identifier. The manifest is written after the outputs, and it is not an input to its own output hashes.", "A timestamp in the result file would make two equal runs look different. The timestamp lives under <code>run</code>. A hash is not a signature and not an author."],
        engineering=["The stress 72 MPa can be hashed after it is written. The hash will not notice if 72 MPa was the wrong question. Verification notices that, by comparing M c / I with 96000 times 0.15 divided by 0.0002.", "Do not hash a directory listing that includes the home path. Hash the named files."],
        worked=["Take the text abc. Confirm the digest above. Add a newline. The digest changes. The beam did not become more true.", "Take two JSON files with the same classroom values and different indentation. Expect different raw hashes and one experiment identifier."],
        python="<code>academy_repro.provenance.sha256_bytes</code> wraps <code>hashlib.sha256</code>. The browser laboratory uses the browser's SHA-256. They implement the same function. The page does not call hashlib.",
        lab="hash.html", lab_name="File-integrity laboratory",
        practice=["Change one character in the laboratory and confirm the digest moves. Put the text back to abc and confirm the known vector."],
        mistakes=["Saying the hash proves the paper.", "Hashing the manifest into the manifest.", "Calling a hash a signature."],
        vivas=[27, 28, 29],
        research=["Integrity checks are what let a supplement and a repository claim to be the same bytes. They are the first step, not the last.", "Further reading: FIPS 180-4 as above, and Sandve et al. on keeping track of how a result was produced."],
        summary="Hash the inputs and the outputs. Know which bytes you hashed. Do not promote the digest into a proof of the beam.",
    ),
    _lesson(
        id="10", file="10-tests.html", title="Testing fundamentals: unit, integration, and regression tests",
        stand="A test is a question that is allowed to fail. The interesting part is which question you asked.",
        objectives=["Distinguish a unit check, an integration check, and a regression check.", "Reject a test that only checks that a number appeared.", "See how a regression test can preserve a bug."],
        intuition=["A green count of tests feels like progress. Ten tests that cannot fail are not progress.", "You already know this from structures: 'the program printed a moment' is not 'the moment balances'.", "Saving yesterday's answer is useful after you trust yesterday. It is harmful before that."],
        technical=["A unit test targets one behaviour, such as <code>ConfigError</code> on a negative span. An integration test runs the command and looks for the four files, or for their absence on failure. A regression test compares with a previously accepted artefact. A verification test compares with a value derived from the equations in the test itself.", "pytest discovers functions named <code>test_</code> and reports failures with the assertion. The documentation is at https://docs.pytest.org/en/stable/ . A failure is the point of the tool. A suite that is edited automatically until it passes has thrown the point away.", "The weak test <code>assert result is not None</code> accepts the wrong formula w L / 8. The laboratory shows that split."],
        engineering=["Status 0 and four files is the integration check for a good configuration. Status 2, the field name in the log, and no results file is the integration check for a bad one.", "The analytical tests are not regressions against last month's JSON. They build 96000 and 8/525 themselves."],
        worked=["Wrong formula: moment = w L / 8 = 12000 times 8 / 8 = 12000 N m. Correct formula: 96000 N m. Both are numbers. Only one matches equilibrium.", "A regression file that stored 12000 N m would lock the bug in. The review question is where the 12000 came from."],
        python="<code>tests/test_repro.py</code> is the suite. Run it with <code>python -m pytest</code> from the course directory.",
        lab="tests.html", lab_name="Test-design laboratory",
        practice=["Tick the wrong formula. Read which sentence passes. Write the assertion you would have wanted."],
        mistakes=["Counting tests.", "Calling every test a unit test.", "Refreshing expected values in CI without a person."],
        vivas=[30, 31, 32],
        research=["A solver's test suite is part of the method. Quote what it covers, not only that it is green.", "Further reading: https://docs.pytest.org/en/stable/explanation/anatomy.html and Wilson et al. (2014) on planning for mistakes."],
        summary="Ask a question that the wrong beam fails. Name whether the expected answer came from physics or from last time.",
    ),
    _lesson(
        id="11", file="11-invariants.html", title="Engineering tests: analytical benchmarks and numerical invariants",
        stand="The benchmark is a number you can derive. The invariant is a relation that survives a change of span.",
        objectives=["Derive the reactions, the moment, and the midspan deflection.", "State the sign convention once and use it.", "Compare a second numerical method without pretending it is a measurement."],
        intuition=["If you only test the 8 m case, a formula that secretly contains the number 8 can pass.", "An invariant such as 'both reactions sum to the total load' is harder to fake for every span.", "Two methods that share a bug will agree. Independence is the care you take with the second method."],
        technical=["The beam is simply supported. x starts at the left support. w is positive downward, in N/m. A reaction is positive upward. Moment is positive when it sags. Deflection v is positive downward.", "Vertical equilibrium and symmetry give reactions w L / 2 each. Then M(x) = (w L / 2) x - w x^2 / 2. So M(0) = M(L) = 0 and M(L/2) = w L^2 / 8. Elasticity has not been used.", "With v positive downward, a sagging shape has negative curvature, as with the second derivative of sin(pi x / L). The equation is EI v'' = -M. Integrate twice and choose the two constants so that v(0) = v(L) = 0. The midspan value is 5 w L^4 / (384 EI), positive downward. Substitute w = 12000, L = 8, E = 210000000000, I = 2/10000 as exact fractions. The value is 8/525 m.", "The integrator accumulates -M/EI with the trapezoidal rule from a zero left slope, then adds the straight line that makes v(L) zero. It does not contain the text 5/384. At 800 panels it is within 1e-6 m of 8/525 m and it is not the same float as the closed form. Agreement is a check of the arithmetic. It is not a dial-gauge reading.", _BEAM],
        engineering=["Stress uses a further assumption: the extreme fibre is at half of the stated depth, and I is an input rather than b d^3 / 12. Sigma = 96000 times 0.15 / 0.0002 = 72000000 Pa = 72 MPa. That is not an allowable stress and not a capacity.", "Self-weight is omitted. Shear deformation is omitted. Small slopes are assumed. The report says these sentences so a reader does not invent a richer model."],
        worked=["Reactions 48000 N and 48000 N. Residual 0 N. Moment 96000 N m. Deflection 8/525 m, which is 0.015238095 m to the digits of that float. Stress 72 MPa.", "Double the modulus in a second configuration. The moment stays 96000 N m. The deflection halves. That is linearity, and it is the metamorphic check in the next lesson."],
        python="<code>midspan_deflection_closed_m</code> is the closed form. <code>midspan_deflection_integrated_m</code> is the trapezoidal check. The fraction is in the test, not imported from the model.",
        lab="invariants.html", lab_name="Engineering-invariant laboratory",
        practice=["Move one reaction away from 48000 N and read the residual. Put it back. Then compute w L^2 / 8 by hand for a 4 m span at the same load and compare the idea with the code later."],
        mistakes=["Testing only the classroom numbers and missing a hard-coded span.", "Taking the absolute value of deflection so that a sign error passes.", "Calling 72 MPa a pass against a code you did not open."],
        vivas=[33, 34, 35],
        research=["Every later finite-element course in this Academy is doing a harder version of this page: an independent solution, an invariant, and a frank list of what was not modelled.", "Further reading: the derivation above is the reference used here. A structural-analysis text states the same simply supported uniform-load results. No page number is cited because a specific edition was not opened for this lesson."],
        summary="Derive the statics, integrate the curvature, and keep a second method. Write the assumptions that the numbers do not check.",
    ),
    _lesson(
        id="12", file="12-metamorphic.html", title="Property-based and metamorphic testing for numerical models",
        stand="You do not need a new closed form for every input if you know a relation between two runs.",
        objectives=["State a metamorphic relation for this beam.", "Say which bugs a relation cannot see.", "Run a property over several spans without a new library."],
        intuition=["If everything doubles when the load doubles, you have learned something even when you do not know the deflection of either case.", "If both cases are wrong by the same factor, the relation still holds. That is the hole in the method.", "A benchmark plugs the hole. The relation covers the cases you did not benchmark."],
        technical=["A metamorphic test compares two executions. For this linear beam: doubling w doubles M and v; doubling EI halves v and leaves M; M(x) = M(L - x); the shear at the two ends sums to zero because they are equal and opposite. Chen and colleagues introduced metamorphic testing for programs where an oracle is hard. This course uses the idea and does not cite a page we did not open. The relations above are derived from the previous lesson.", "A property-based test draws many admissible inputs and checks one property. A loop over spans of 4, 6, 8, and 10 m can check zero end moments. Hypothesis, documented at https://hypothesis.readthedocs.io/en/latest/ , is a library that generates those inputs. It is not imported here, so the loop stays visible and the course stays on the standard library.", "A property that is a copy of the buggy line will not save you. Prefer relations that come from equilibrium or from linearity, not from the same helper the code uses."],
        engineering=["The package test doubles the modulus through the validator, so the doubled value still has to pass the unit gate. A test that bypasses validation can check a beam the program would refuse.", "The residual left + right - w L is zero for every positive span in this model because of how the reactions are defined. That makes it a weak invariant against a bug in the reaction formula if the test uses the same formula. Compute the total load as w times L in the test, and the reactions from the function, so the two sides are not the same expression typed twice. The course test also checks the numbers 48000 and 48000 for the classroom case."],
        worked=["Base deflection 8/525 m. At twice the modulus the closed form gives 4/525 m. Moment stays 96000 N m.", "At twice the load, moment is 192000 N m and deflection is 16/525 m. A code change that adds a constant to the moment fails the second check and might pass a test that only looks at the shape of a plot."],
        python="See <code>test_doubling_modulus_halves_deflection_and_doubling_load_doubles_moment</code> in the test file.",
        lab="invariants.html", lab_name="Engineering-invariant laboratory",
        practice=["Set the two reactions equal but not equal to 48000 N. The symmetry line can pass while equilibrium fails. Write that down as the reason you want more than one property."],
        mistakes=["One example called a property.", "A relation copied from the implementation.", "Dropping the analytical benchmark because the relations passed."],
        vivas=[36, 37, 38],
        research=["Contact, plasticity, and optimisation are where oracles get scarce and these relations earn their place. They still do not validate the constitutive model.", "Further reading: https://hypothesis.readthedocs.io/en/latest/ and the invariants in the previous lesson."],
        summary="Check relations across runs, and keep one benchmark that a shared factor cannot satisfy by accident.",
    ),
    _lesson(
        id="13", file="13-notebooks.html", title="Reproducible notebooks and separation of exploration from production code",
        stand="A notebook is a good place to think. It is a bad place to hide the only copy of a formula.",
        objectives=["Explain execution order and stored outputs.", "Call the package instead of pasting the formula.", "Keep a command that does not need the notebook."],
        intuition=["The number on the screen may belong to a cell you deleted.", "A reader who opens the file and does not run it is reading a diary, not a method.", "Two copies of a formula feel safe until one of them is fixed."],
        technical=["Jupyter stores outputs and execution counts in the file. The documentation is at https://docs.jupyter.org/en/latest/ . Out-of-order execution means the kernel state can depend on a cell that is no longer the one above. A stored output remains when the source changes, until someone runs the cell again.", "The discipline used here: the module owns the formula, the notebook imports the module, each notebook's code runs from the top in a fresh process, paths are relative to the course directory, and there is no network. The site test executes the code cells with <code>python -I</code>. That is a stricter reading than a person clicking cells, and it is the one we claim.", "The command <code>python -I python/run_cli.py</code> writes the files even if nobody opens a notebook. The notebook is a view."],
        engineering=["Three notebooks are in <code>notebooks/</code>. One runs the nominal beam. One compares two runs and their manifests. One changes a load in memory and shows that a previously written result file does not know.", "They say, in the prose, that the Academy page does not run Python. The notebooks themselves do, on your machine."],
        worked=["Importing <code>midspan_deflection_closed_m</code> and printing it gives the same 8/525 m as the test. Typing 0.015238 into a markdown cell does not.", "If a later edit fixes the integrator and the notebook still shows an old image, the image is stale. Regenerating is part of the method, or the image should not be cited."],
        python="The notebooks insert <code>python/</code> on <code>sys.path</code> and import <code>academy_repro</code>. They do not copy the curvature loop.",
        lab="notebook.html", lab_name="Notebook-to-module workflow",
        practice=["Switch the laboratory among the three modes and write who can repeat the number in each mode."],
        mistakes=["Maintaining the formula in the cell and in the module.", "Committing outputs you cannot regenerate and then citing them.", "Depending on a variable set in a cell you tell the reader to skip."],
        vivas=[39, 40, 41],
        research=["Exploration notebooks are still valuable. The line is whether the reported number has a single implementation and a command.", "Further reading: https://docs.jupyter.org/en/latest/use/nbformat.html on what the file stores."],
        summary="Think in the notebook if you want. Report from the module and the command. Execute the notebook from a clean process before you trust it.",
    ),
    _lesson(
        id="14", file="14-logging.html", title="Logging, diagnostics, exceptions, and failure transparency",
        stand="A failed analysis is a result about the input. It is not a deflection of zero.",
        objectives=["Name the field, the value, and the rule when you refuse an input.", "Keep success files from appearing after a refusal.", "See why a vague message cannot be tested or debugged."],
        intuition=["Zero is a normal number in a table. A reader will average it.", "The word 'error' tells you that the author noticed and does not tell you what to fix.", "A good message is the one you want at midnight when the span was in millimetres."],
        technical=["<code>ConfigError</code> carries the field name. The CLI logs <code>level field: message</code> and returns 2. The logger format does not include the path of the source file, so a home directory does not leak through the log prefix. The scientific values in the message, such as a negative span, are not secrets.", "Logging is not a second hidden return channel. The test reads the status and the log text. If you catch every exception and print 'error', the test can only check that some failure happened.", "In a campaign, store an explicit failure record with the input and the reason, and exclude it from means. Do not drop the row and do not store a zero displacement. The same rule is what you would want for a nonlinear analysis that did not converge."],
        engineering=["The laboratory offers a negative span under three styles. Only the traceable style names <code>span_m</code> and withholds a deflection.", "A previous success file in the output directory is a trap. The careful pattern is a fresh directory per run, or writing the success files only at the end. The test points a failure at a new directory and expects no <code>results.json</code>."],
        worked=["Span -8 m. Message begins with <code>span_m</code> and says the value must be positive. Status 2. No results file.", "Span 8 m. Status 0. Files appear. The contrast is the test."],
        python="<code>academy_repro.cli.main</code> is the branch. <code>ConfigError</code> is the type.",
        lab="logging.html", lab_name="Logging and failure laboratory",
        practice=["Select each style for span -8. Write the one you would want in a paper's supplement, and the one you would refuse to average."],
        mistakes=["Returning zero.", "A bare except that hides the field.", "Quoting yesterday's results.json after today's run failed."],
        vivas=[42, 43, 44],
        research=["Transparent failure is part of honesty in a large parametric study. The unpublished crashes are part of the method.", "Further reading: https://docs.python.org/3/library/logging.html and https://docs.python.org/3/tutorial/errors.html ."],
        summary="Stop, name the field, and do not write a fake beam. Test the absence of the success file.",
    ),
    _lesson(
        id="15", file="15-ci.html", title="Continuous integration with GitHub Actions",
        stand="A workflow runs commands on a clean machine. A green mark means those commands exited successfully. It does not mean the science is true.",
        objectives=["Read a workflow as a list of commands.", "See why the README and the workflow should share a command.", "Interpret a failed stage without treating later stages as passed."],
        intuition=["A badge is a summary of a log. The log is the evidence.", "If the paper's command and the robot's command differ, you have two experiments and a story about one of them.", "Re-running until the colour changes, without reading, is how a flaky check becomes a habit."],
        technical=["GitHub Actions looks for YAML files in <code>.github/workflows</code>. The documentation is at https://docs.github.com/en/actions . A job checks out the commit, installs tools, and runs commands. The Academy file <code>.github/workflows/test.yml</code> installs the course requirements and runs <code>node --test</code>, which runs this course's pytest.", "The short example <code>ci/example-test.yml</code> is the lesson's picture of that idea. GitHub does not run it from the course folder. The root file is the one that runs. Saying otherwise would be a false environment.", "The picture in the laboratory paints checkout, install, invariants, and outputs. A failure stops the story. Later stages are skipped, not passed. A picture with no failure still says that a pass is not a safe beam."],
        engineering=["Quote the command, the commit, and the scope of the tests. Do not quote only the colour.", _FAIL, "A failed install means the beam code never ran. A failed invariant means it ran and an expectation failed. Those are different repairs."],
        worked=["The course command a person runs is <code>python -I python/run_cli.py --config data/beam.json --outdir project/run</code>. The workflow runs the tests, which call that command on a temporary directory. Both are described. They are not a secret third script.", "If the invariant stage fails because 8/525 m moved, do not edit the fraction to match. Read the diff."],
        python="The integration is the root workflow plus <code>tests/test_repro.py</code>. There is no second hidden checker.",
        lab="ci.html", lab_name="Continuous-integration visualiser",
        practice=["Set the laboratory to an install failure and then to an invariant failure. Say what you would open in each case."],
        mistakes=["A badge on a slide as proof.", "A workflow that only installs the package.", "Marking skipped stages as passed."],
        vivas=[45, 46, 47],
        research=["Continuous integration is a Wilson-style habit made automatic. The scientific content is still the tests you chose to run.", "Further reading: https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions ."],
        summary="Automate the command you already trust. Read failures as failures. Do not promote the badge.",
    ),
    _lesson(
        id="16", file="16-packaging.html", title="Packaging Python research software and building a command-line interface",
        stand="A package is how the notebook, the test, and the command share one implementation. A command is how a stranger starts it.",
        objectives=["Point at one function for the deflection.", "Document one entry point and its status codes.", "Keep the output directory an argument."],
        intuition=["If the test imports a different copy of the formula than the notebook, you will eventually defend the wrong one.", "A command with no arguments forces every reader to edit the file. That edit becomes part of the method and is rarely recorded.", "Status codes are how a workflow learns success without reading your prose."],
        technical=["<code>pyproject.toml</code> names the package <code>academy-repro</code>, version 0.1.0, with no third-party dependencies. The packaging specification for that file is discussed at https://packaging.python.org/en/latest/guides/writing-pyproject-toml/ . The course also keeps <code>pytest.ini</code> so <code>python -m pytest</code> finds the package on <code>python/</code>.", "The parser accepts <code>--config</code>, <code>--outdir</code>, and an optional <code>--repo-root</code> used only to ask Git for a revision. Status 0 means the files were written. Status 2 means the configuration was refused. The launcher <code>python/run_cli.py</code> is the isolated-mode entry because <code>python -I -m</code> would not see the package.", "A console script name is declared for a normal install. The published teaching command does not require that install, so a clean machine can run the file directly."],
        engineering=["Outputs go to the directory the caller names. Tests use a temporary directory. A reader can use <code>project/run</code>. Overwriting a cited run is a provenance event. Prefer a new directory if you need to keep the old bytes.", "The report, the CSV, the JSON, and the manifest are the four artefacts. Partial writing is avoided by computing the result first and then writing. A crash mid-write is still possible. A fresh directory limits the damage."],
        worked=["From the course directory the command writes the classroom beam: moment 96000 N m, deflection 8/525 m, seed 14.", "The same parser rejects span -1 and writes nothing. That pair is the practical assessment."],
        python="<code>python/academy_repro/cli.py</code> and <code>python/run_cli.py</code>. The module <code>__main__.py</code> supports <code>python -m academy_repro</code> when the package is already on the path.",
        lab="manifest.html", lab_name="Provenance-manifest builder",
        practice=["Run the command into a temporary directory if you are on your own machine. If you are only on this page, use the manifest laboratory to see which fields a run record needs, and say which ones the command is responsible for filling."],
        mistakes=["Twelve manual steps in the README.", "A hard-coded output path in a home directory.", "Two packages that each contain a slightly different moment formula."],
        vivas=[48, 49, 50],
        research=["Packaging is what lets a later course import a checked beam instead of pasting it. This package stays educational and is not a general solver.", "Further reading: https://packaging.python.org/en/latest/tutorials/packaging-projects/ ."],
        summary="One implementation, one command, explicit status codes, and an output directory the caller chooses.",
    ),
    _lesson(
        id="17", file="17-manifest.html", title="Experiment metadata, provenance manifests, and result traceability",
        stand="The manifest is the index of a run. The report is the prose. The result file is the science. They are not one blob.",
        objectives=["List what the manifest records and what it refuses.", "Explain why the clock changes the manifest and not the result.", "Trace a number from the report back to a configuration hash."],
        intuition=["A folder of plots without a note is a puzzle.", "Putting everything in one JSON, including the time and the home path, makes every rerun look like new science.", "A reviewer should be able to start from a sentence in the report and land on the input file."],
        technical=["The manifest kind is <code>academy_repro.manifest.v1</code>. It stores the experiment identifier, the canonical configuration hash, the raw input hash under the file name only, the source revision, the dirty flag, the Python version, the dependency note, the entry point, the seed, the sample count, the generator name, and the output hashes. The clock is under <code>run.started_utc</code> with microseconds so two real runs differ.", "Limits are written in the file: a hash proves byte identity under SHA-256 and does not prove correctness, validity, or identical results on every processor. The timestamp is not part of the identifier.", "Privacy: the builder fills a dictionary. It does not read environment variables. A test sets a sentinel token and a check against the home directory string. Absolute paths are not stored."],
        engineering=["results.json has no clock. REPORT.md has no clock. Two immediate runs match on those bytes and differ in the manifest timestamp. The other manifest fields match, including hashes of those stable files.", "If the input hash changes and the identifier does not, the bytes changed and the parsed values did not. If the identifier changes, the case changed. If the output hash changes and the identifier does not, look at code, formatting, or environment."],
        worked=["Classroom identifier is the SHA-256 of the canonical classroom JSON. You do not need to memorise the hex. You need to know which function computes it and that the load is inside it.", "First sampled load 11072.768 N/m is in the sample file and is not a separate hidden state. The seed 14 is both in the JSON and in the manifest."],
        python="<code>academy_repro.experiment.execute</code> writes the four files in order and hashes the first three into the fourth.",
        lab="manifest.html", lab_name="Provenance-manifest builder",
        practice=["Tick the clock and read the warning. Tick the token and read the refusal. Untick it."],
        mistakes=["Dumping the environment.", "Hashing the manifest into the experiment identifier.", "Storing a home path so you can find the file on one laptop."],
        vivas=[51, 52, 53],
        research=["Traceability is what a methods section promises. The manifest is the machine-readable part of that promise for this beam.", "Further reading: Sandve et al. (2013) and The Turing Way section on capturing computational environments, linked from https://book.the-turing-way.org/reproducible-research/reproducible-research ."],
        summary="Record the case, the code revision, the generator, the command, and the output identities. Keep the clock and the secrets out of the scientific identity.",
    ),
    _lesson(
        id="18", file="18-containers.html", title="Containers and portable computational environments",
        stand="A container pins a user-space snapshot. It does not pin the truth of a model, and this course does not ship one.",
        objectives=["Say when an image helps.", "Say what an image does not freeze.", "Refuse a decorative Dockerfile that nobody builds."],
        intuition=["'It worked on my machine' is an environment problem. A container is one answer when the environment is actually complicated.", "An empty answer is another kind of failure: a Dockerfile that is not the command anyone runs.", "Hardware and kernels still exist outside the image."],
        technical=["Docker's own introduction describes a container as a runnable instance of an image, with its own filesystem and a shared host kernel: https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/ . A tag such as <code>latest</code> can move. An image digest identifies one image more nearly the way a commit identifies one tree. A rebuild can still change if a base layer moves.", "The image does not contain data you forgot to copy, and it does not prove the equations. A beam solver inside an image can be perfectly repeatable and perfectly wrong.", "This package imports the standard library only. Adding an image would not pin a numerical library the run does not use. The manifest's dependency sentence is the environment record we actually claim. The lesson teaches the limit so that a later study does not confuse an image with validation."],
        engineering=["If you add a compiled solver later, pin the solver version, say whether an image is required, and keep the tests. Do not add Docker because a syllabus used the word.", "Host-specific performance and parallel reductions can still move last bits. Agree a tolerance when that matters, and still keep inputs exact."],
        worked=["The classroom deflection is 8/525 m on this Python process. A container with the same CPython and the same source should match the closed form to the same float. We do not claim an image digest, because we did not build an image. Inventing one would be worse than the omission.", "A tag you did not pin is not part of the worked example."],
        python="There is no Dockerfile in the course. <code>ENVIRONMENT.md</code> says why.",
        lab="dependencies.html", lab_name="Dependency and environment explorer",
        practice=["Write two sentences: one study that would justify a container, and one claim a container of this beam would still not support."],
        mistakes=["<code>FROM python:latest</code> described as a frozen environment.", "An image with no tests inside the method.", "Claiming the image makes the paper reproducible in every sense of the word."],
        vivas=[54, 55, 56],
        research=["Portable environments are a tool for the reproducibility claim. They are silent on replicability and on validation.", "Further reading: the Docker concept page above. Do not cite an image we did not build."],
        summary="Use a container when the user space is part of the method and you can publish the build. Say what it does not cover. Do not add one for decoration.",
    ),
    _lesson(
        id="19", file="19-archive.html", title="Releases, archival, licensing, citation, and long-term preservation",
        stand="A branch name is a place to look today. An archive is a snapshot a stranger can still open later. A licence is not a citation.",
        objectives=["Separate permission, attribution, and preservation.", "Say what to deposit with a computational paper.", "Refuse an invented DOI."],
        intuition=["A repository can be renamed or deleted. A link to <code>main</code> is not a promise.", "People can follow the licence and still fail to name your work. People can name your work and still lack permission. Those are different failures.", "The PDF alone is not the calculation."],
        technical=["The code in this Academy is MIT. The educational text is CC BY 4.0, Syed Nafiz Reja Hasib. The licence says what a person may do. A citation says how to name the source. <code>CITATION.cff</code> at the repository root is the site citation. This course does not add a DOI. Inventing one would be a false reference.", "A deposit such as Zenodo or Software Heritage can keep a snapshot and can issue an identifier. This course has not made that deposit. The honest sentence is that the snapshot lives in the Git commit you read, which can move out from under a branch name. See https://citation-file-format.github.io/ and https://www.softwareheritage.org/ for the mechanisms, not for a claim about this lesson.", "FAIR, Wilkinson et al. (2016), doi 10.1038/sdata.2016.18, asks that data be findable, accessible, interoperable, and reusable. Those aims help a stranger. They do not mean the computation was reproduced or the model was valid. A missing command fails reuse even if the files are findable."],
        engineering=["The smallest supplement is the command, the configuration, the commit, the environment note, and the limitations. This course's configuration is one JSON file. Omit secrets and omit caches that the command rebuilds. Include the outputs you discuss or say that the command rebuilds them.", "A release tag can help people talk about a version. It still needs the tests and the report. A tag is not validation."],
        worked=["You may say: the classroom moment is 96000 N m at commit &lt;identifier&gt;, produced by the command in <code>exercises/RUN.md</code>, under MIT for the code. You may not say: the result is deposited at doi 10.xxxx/xxxx. That DOI is not real.", "You may say the beam was not validated. You may not say the licence makes it a standard."],
        python="No archive client is called. The package does not phone home.",
        lab="audit.html", lab_name="Reproducibility audit laboratory",
        practice=["In the audit laboratory, switch the limitation off and read the gap. Then write a citation sentence for the beam that includes no DOI."],
        mistakes=["Archiving only the PDF.", "Treating the licence as a bibliographic reference.", "Linking a moving branch as the method of a paper."],
        vivas=[57, 58, 59],
        research=["Long-term preservation is how a computational mechanics paper stays answerable after the laptop is gone. The habits in this course are the content of that deposit.", "Further reading: Wilkinson et al. (2016), doi 10.1038/sdata.2016.18, and https://citation-file-format.github.io/ ."],
        summary="Say what people may do, how to name the work, and which snapshot you mean. Do not invent a DOI or confuse a licence with a validation.",
    ),
    _lesson(
        id="20", file="20-capstone.html", title="Integrated capstone: build and audit a reproducible engineering experiment",
        stand="The bundle for this beam is the assessment. Repeating the number is not a claim that a structure was validated.",
        objectives=["Assemble the required deliverables.", "Defend three claims at the right strength.", "Use the rubric without treating a browser mark as the defence."],
        intuition=["The end of a course is when it is most tempting to over-claim.", "A supervisor can open a repository. They cannot open the feeling that you worked hard.", "The audit is a list of evidence, not a score for effort."],
        technical=["The deliverables are the README path in the course index, the package, <code>data/beam.json</code>, <code>ENVIRONMENT.md</code>, the command, the tests and <code>exercises/RUN.md</code>, the root continuous-integration workflow, <code>results.json</code> and <code>samples.csv</code>, <code>MANIFEST.json</code>, <code>project/REPORT.md</code>, <code>project/CHECKLIST.md</code>, and the limitations in the report. The rubric in <code>project/RUBRIC.md</code> is the marking guide.", "Reproducibility: another person can run the command and match the nominal result and, with the same seed and generator, the sample file. Verification: the tests compare with equilibrium and with 8/525 m, and the integrator is a second method. Validation: not done. There is no measurement and no design clause.", "A nonlinear campaign would add one configuration per case, explicit failures, solver version, and tolerances. It would not add a new kind of honesty. The beam is small so the honesty can be seen."],
        engineering=["Run the command twice. Compare result bytes and manifest clocks. Change only the seed and say which files must move. Then read the report's limitation section and strike any sentence that calls the beam a real structure. There should be nothing to strike if the report is doing its job.", "The capstone laboratory lets you uncheck a deliverable or switch on a false validation claim. The picture fails the claim even when every file is checked."],
        worked=["Nominal: reactions 48000 N, moment 96000 N m, stress 72 MPa, deflection 8/525 m downward. Seed 14. Generator as named. Python version as recorded in the manifest of the run you just made, not as a number memorised from this sentence.", "The mark key <code>academy-course-14</code> records that you pressed a button in this browser. The defence is the repository."],
        python="The documented command writes <code>project/run</code>. <code>project/run_project.py</code> calls the same function into a temporary directory so a test can repeat it without keeping the clock.",
        lab="capstone.html", lab_name="Capstone reproducibility audit",
        practice=["Complete the written and practical notes on the assessment page. Then answer, in a paragraph, what you would show a supervisor instead of a course mark."],
        mistakes=["A certification sentence.", "Replacing the closed form with the sample mean in the abstract.", "A green badge as the last slide."],
        vivas=[60, 61, 62],
        research=["You are now equipped to ask these questions of a shell model, a carbon inventory, or a seismic campaign. You are not equipped to skip them. <a href=\"../applications.html\">applications.html</a> names the studies this course does not rerun.", "Further reading: the report, the checklist, and National Academies (2019), doi 10.17226/25303."],
        summary="Ship the bundle. Name the three claims at the right strength. Leave validation open, because nothing in the bundle measured a beam.",
    ),
]
