"""Write the Course 08 pages from the lesson records.

Run from anywhere. The numbers in the pages are named by the checks.
This script does not run CalculiX or OpenSeesPy.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSON_DIR = ROOT / "lessons"
LAB_DIR = ROOT / "labs"

TITLES = [
    ("00", "00-software.html", "From FEM theory to engineering software"),
    ("01", "01-workflow.html", "The complete simulation workflow"),
    ("02", "02-elements.html", "Element selection and model idealisation"),
    ("03", "03-materials.html", "Materials, sections and boundary conditions"),
    ("04", "04-calculix.html", "Installing and understanding CalculiX"),
    ("05", "05-input.html", "CalculiX input files from first principles"),
    ("06", "06-static.html", "Linear static analysis"),
    ("07", "07-beam-truss.html", "Beam and truss modelling"),
    ("08", "08-continuum-shell.html", "Continuum and shell modelling foundations"),
    ("09", "09-buckling.html", "Buckling and eigenvalue analysis"),
    ("10", "10-nonlinear.html", "Geometric and material nonlinearity"),
    ("11", "11-output.html", "CalculiX output and a result viewer"),
    ("12", "12-opensees.html", "The OpenSeesPy modelling framework"),
    ("13", "13-systems.html", "Building structural systems"),
    ("14", "14-nonlinear-material.html", "Materials and nonlinear structural response"),
    ("15", "15-diagnostics.html", "Static analysis and model diagnostics"),
    ("16", "16-modal.html", "Eigenvalue and modal analysis"),
    ("17", "17-transient.html", "Introductory transient analysis"),
    ("18", "18-project.html", "Integrated computational simulation project"),
]

LABS = [
    ("workflow", "Solver workflow explorer", "The bar extension is computed at the end of the chain. Earlier stages do not invent it."),
    ("elements", "Element selection laboratory", "A hanger and a cantilever use the same force and a different theory."),
    ("deck", "CalculiX input-deck explorer", "The deck is read. It is not solved in the browser."),
    ("truss", "Static bar and truss simulation", "Member forces come from the plane-truss stiffness."),
    ("beam", "Beam simulation and reaction recovery", "Two Euler elements recover the 8 kN and 4 kN reactions."),
    ("shell", "Mesh and shell idealisation explorer", "Axial extension and bending deflection are different models."),
    ("buckle", "Linear buckling eigenvalue explorer", "The Euler load uses pi squared E I over L squared."),
    ("nonlinear", "Nonlinear convergence explorer", "The scalar Newton residual is computed, not copied."),
    ("fields", "Result interpretation exercise", "The stress number is the check. A colour is not."),
    ("builder", "OpenSeesPy model-builder laboratory", "The page assembles the teaching frame. It does not call OpenSees."),
    ("hysteresis", "OpenSeesPy material hysteresis explorer", "The path is the kinematic bilinear rule with ratio b."),
    ("modal", "Modal and transient response laboratory", "Frequency and the Newmark step are computed here."),
]


def nav(current):
    items = []
    for number, filename, title in TITLES:
        current_attr = ' aria-current="page"' if number == current else ""
        items.append(f'<li><a href="{filename}" data-id="{number}" title="{title}"{current_attr}>{number}</a></li>')
    return "\n".join(items)


def page(number, filename, title, stand, body, next_file):
    nxt = f'<p class="pager"><a href="{next_file}">Next lesson</a></p>' if next_file else "<p>This is the last lesson in the course.</p>"
    return f"""<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Lesson {number}. {title}</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="../../../src/style.css">
  <link rel="stylesheet" href="../css/course.css">
</head>
<body class="course" data-lesson="{number}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 08</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
    <nav aria-label="Lessons"><ol class="path">{nav(number)}</ol></nav>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Lesson {number}</p>
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      <p class="callout">This page does not run Python. Checks use the JavaScript twin of <code>python/check_course.py</code>. The page does not run CalculiX or OpenSeesPy. A mark stored under <code>academy-course-08</code> is not a certificate.</p>
      <ul class="lesson-jump">
        <li><a href="#objectives">Objectives</a></li>
        <li><a href="#intuition">Intuition</a></li>
        <li><a href="#technical">Derivation</a></li>
        <li><a href="#engineering">Engineering</a></li>
        <li><a href="#worked">Worked example</a></li>
        <li><a href="#viva">Viva</a></li>
      </ul>
      {body}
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
</html>
"""


def paras(items):
    return "\n".join(f"<p>{item}</p>" if not item.startswith("<") else item for item in items)


def bullets(items):
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def check(source, prompt, tol, digits):
    return f"""<form class="check" data-check="numeric" data-source="{source}" data-tol="{tol}" data-digits="{digits}">
        <label>{prompt}
          <input name="answer" inputmode="decimal">
        </label>
        <button type="submit">Check</button>
        <p class="check-result" role="status"></p>
      </form>"""


def choice(correct, legend, options):
    labels = []
    for value, label, why in options:
        labels.append(f'<label><input type="radio" name="answer" value="{value}" data-why="{why}"> {label}</label>')
    return f"""<form class="check" data-check="choice" data-correct="{correct}">
        <fieldset>
          <legend>{legend}</legend>
          {''.join(labels)}
        </fieldset>
        <button type="submit">Check</button>
        <p class="check-result" role="status"></p>
      </form>"""


def viva(intention, prior, answer, equation, weak, follow, defence):
    return f"""<details>
        <summary>{intention}</summary>
        <p><strong>Examiner's intention.</strong> {intention}</p>
        <p><strong>Prerequisites.</strong> {prior}</p>
        <p><strong>Technically sound model answer.</strong> {answer}</p>
        <p><strong>Relevant mathematical or software explanation.</strong> {equation}</p>
        <p><strong>Common weak answer.</strong> {weak}</p>
        <p><strong>Challenging follow-up.</strong> {follow}</p>
        <p><strong>Expected defence.</strong> {defence}</p>
      </details>"""


def lesson(number, sections):
    return "\n".join([
        "<h2 id=\"objectives\">Learning objectives</h2>",
        bullets(sections["objectives"]),
        "<h2 id=\"previous\">Required previous knowledge</h2>",
        f"<p>{sections['previous']}</p>",
        "<h2 id=\"intuition\">Intuition</h2>",
        paras(sections["intuition"]),
        "<h2 id=\"technical\">Mathematical derivation</h2>",
        paras(sections["technical"]),
        "<h2 id=\"engineering\">Engineering and computational application</h2>",
        paras(sections["engineering"]),
        "<h2 id=\"worked\">Worked example</h2>",
        paras(sections["worked"]),
        "<h2 id=\"python\">Python</h2>",
        f"<p>{sections['python']}</p>",
        "<h2 id=\"experiment\">Interactive experiment</h2>",
        f"<p>{sections['experiment']}</p>",
        "<h2 id=\"practice\">Practice</h2>",
        "<ol>" + "".join(f"<li>{item}</li>" for item in sections["practice"]) + "</ol>",
        "<h2 id=\"verification\">Verification check</h2>",
        sections["verification"],
        "<h2 id=\"mistakes\">Common mistakes</h2>",
        bullets(sections["mistakes"]),
        "<h2 id=\"viva\">Viva questions</h2>",
        sections["viva"],
        "<h2 id=\"research\">Where this skill is used</h2>",
        f"<p>{sections['research']}</p>",
        "<h2 id=\"summary\">Summary</h2>",
        f"<p>{sections['summary']}</p>",
        "<h2 id=\"next\">Next</h2>",
        f"<p>{sections['next']}</p>",
        "<p><button type=\"button\" id=\"mark-complete\">Mark this lesson in this browser</button></p>",
        "<p>That mark stays in this browser under the key <code>academy-course-08</code>. It is not sent anywhere. It is not a grade and not a certificate.</p>",
    ])


# Lesson bodies. Each one names the model it actually calculates.
BODIES = []


def add(**kwargs):
    BODIES.append(kwargs)


add(
    stand="Course 07 built a solver you can read. Production software hides that solver behind an input file.",
    objectives=["Name the stages from a mesh to a checked displacement.", "Separate an educational stiffness routine from CalculiX and from OpenSeesPy.", "Say what a converged run still does not establish."],
    previous="Courses 01 to 07. You can form a bar stiffness, assemble it, impose a support, and recover a reaction. You have not been assumed to know CalculiX or OpenSeesPy.",
    intuition=["Course 07 kept the element matrices in view. A production solver still builds those matrices, but the input is a deck or a script and the output is a file of fields.", "The need for that software is practical. A frame, a shell, a contact face, or a time history is too large to assemble by hand. The theory does not become optional because the assembly is hidden.", "Verification asks whether the discrete model was solved as written. Validation asks whether that model is the physical structure. A green residual answers only the first question."],
    technical=["A linear static solve is K u = F after the supports have removed the rigid modes. K comes from element stiffness, transformed and assembled. F comes from consistent or concentrated loads. The solver factors K or iterates. Post-processing recovers strain and stress from u.", "<pre class=\"eq\">K u = F, then epsilon = B u_e, then sigma = D epsilon</pre>", "Course 07 wrote B and D for a bar, a truss, a beam, and a constant-strain triangle. CalculiX and OpenSees use their own element libraries. Matching a number is fair only when the idealisation matches."],
    engineering=["Pre-processing defines geometry, mesh, materials, sections, loads, and supports. The analysis procedure selects static, buckling, frequency, or transient. The linear solver is one part of that procedure. Post-processing reads displacements, reactions, and stresses.", "An educational code and a production code can share a theory and still differ in quadrature, shear deformation, stress output location, and default constraints. Those differences are part of the result."],
    worked=["The Course 05 bar is the reference. Length 2 m, area 500 mm squared, modulus 200 GPa, axial force 40 kN. Extension P L / (E A) = 0.8 mm. Stress P / A = 80 MPa. The support force on the bar is 40 kN opposite the pull.", "Course 07 recovers that extension with two linear bars. A CalculiX T3D2 deck of the same axial idealisation is checked against the same closed form in pytest, when ccx is installed. The browser does not pretend to be that run."],
    python='<a href="../exercises/workflow.py">workflow.py</a> prints the extension and the stress from the shared functions. Read <a href="../ENVIRONMENT.md">ENVIRONMENT.md</a> before installing a solver.',
    experiment='<a href="../labs/workflow.html">The workflow laboratory</a> computes the same extension in JavaScript. It does not run Python and it does not run CalculiX.',
    practice=["List the six decisions that still have to be made after a Course 06 mesh exists.", "Compute 0.8 mm from P, L, E, and A on paper.", "Write one sentence that separates a residual from a measured displacement."],
    verification=check("bar_extension_m", "What is the analytical extension of the 40 kN bar, in metres?", "1e-12", "4") + choice("hidden", "Course 07 and CalculiX both print 0.8 mm on this bar. What has been shown?", [("hidden", "The axial idealisations agree with the closed form. A shell design has not been validated.", "Agreement on this bar is a verification of that idealisation."), ("shell", "The Course 06 shell is safe.", "That shell was not given a material or a load in Course 06, and it is not this bar."), ("code", "A building code check has passed.", "No code clause was evaluated.")]),
    mistakes=["Treating a solver logo as a verification.", "Comparing a beam element that includes shear with an Euler beam and calling the gap a bug before naming the theories.", "Reading a colour plot before reading the number and the units."],
    viva=viva("Whether production software is being treated as a different theory or as a hidden one.", "Course 07 bar and the meaning of K u = F.", "The software builds a discrete model from the input, solves it, and writes fields. The 0.8 mm bar is the check when the idealisation is the same axial bar.", "u = P L / (E A).", "Saying the commercial solver is simply more accurate.", "Which extra restraint does a 3D truss need before its axial answer can be compared with a 1D bar?", "The transverse rigid modes must be restrained. Those restraints are not in the 1D unknown list."),
    research="Later studies in this Academy run solvers on frames and shells. This lesson does not run those studies and does not transfer this bar result to them.",
    summary="Engineering software is a hidden finite element program with a defined input, a chosen element, a numerical procedure, and an output that still has to be checked. The uniform bar remains the first check.",
    next="Lesson 01 walks one problem from the physical bar to the verified displacement.",
)

add(
    stand="One bar, followed from the object on the bench to a number you can defend.",
    objectives=["State the idealisation before the mesh.", "Name degrees of freedom, supports, and units.", "Interpret a displacement only after equilibrium is checked."],
    previous="Lesson 00 and the Course 05 bar. You can compute P L / (E A).",
    intuition=["The physical bar is steel, with a grip and a load. The idealisation keeps axis, area, modulus, and a static axial force. It drops temperature, plasticity, and buckling.", "Units have to be one system. This course uses metres, newtons, and pascals. A millimetre model with a pascal modulus is a different problem.", "Mesh compatibility means elements meet at the nodes they claim to share. A gap or a duplicate node changes the model."],
    technical=["The strong form on 0 to L is dN/dx + q = 0, N = E A du/dx, with u(0) = 0 and N(L) = P for the end-loaded bar. The essential condition fixes displacement. The natural condition states force.", "<pre class=\"eq\">u(x) = P x / (E A), N = P, sigma = P / A</pre>", "Output interpretation: nodal u is the unknown that was solved. Stress is recovered. A reaction is K u minus the applied load on that degree of freedom."],
    engineering=["The workflow is physical problem, idealisation, geometry, mesh, material, supports, loads, procedure, solve, post-process, verify. Skipping idealisation makes the later files look complete while the question is still open.", "A model can be solvable and still be the wrong structure. Fixing every node makes K invertible. It also removes the motion you meant to compute."],
    worked=["Geometry: nodes at 0 and 2 m. One truss element, or two bars as in Course 07. Material: E = 200 GPa, A = 500 mm squared. Support: u(0) = 0. Load: 40 kN at the tip. Procedure: linear static.", "The displacement at the tip is 0.0008 m. The reaction at the fixed end is -40000 N if positive means the positive x direction on the bar. Sum of axial forces is zero. That equilibrium check is part of the result."],
    python='<a href="../exercises/equilibrium.py">equilibrium.py</a> prints the tip displacement and the reaction that closes equilibrium.',
    experiment='<a href="../labs/workflow.html">The workflow laboratory</a> shows the same bar and refuses to print a stress before the material exists in the story.',
    practice=["Write the unit of every number in the worked example.", "State which boundary condition is essential.", "Explain why a duplicate node at the tip would change the force path."],
    verification=check("bar_stress_pa", "What is the axial stress, in pascals?", "1", "4") + choice("essential", "Which statement is the essential boundary condition on this bar?", [("essential", "u(0) = 0.", "Displacement is prescribed."), ("natural", "N(L) = P.", "That one is natural."), ("both", "Both are essential.", "A natural condition states a force.")]),
    mistakes=["Mixing millimetres and pascals.", "Calling a restraint that only cures a singular matrix a physical support.", "Reporting stress from a model whose reactions do not balance the load."],
    viva=viva("Whether the student can walk the whole chain without skipping the idealisation.", "The bar closed form.", "The model is a prismatic linear-elastic bar, fixed at one end, pulled by 40 kN. The tip moves 0.8 mm and the stress is 80 MPa. Equilibrium of the free body closes.", "sigma = P / A = 80 MPa.", "Starting the answer from a button in a graphical interface.", "What would a transverse restraint on a 3D truss mean for this comparison?", "It removes a rigid mode the 1D theory does not have. The axial answer can then be compared."),
    research="A later shell or frame study is a different idealisation. Citing this bar does not verify that study.",
    summary="The workflow is a chain of decisions. The bar makes every decision visible because the closed form is known.",
    next="Lesson 02 asks which element is allowed to carry which deformation.",
)

add(
    stand="The element is the theory you are willing to live with.",
    objectives=["Match bar, truss, beam, continuum, shell, and solid elements to the deformation they include.", "Reject an element that cannot carry the load you applied.", "Keep the Course 07 elements distinct from CalculiX element names."],
    previous="Lessons 00 and 01, and the Course 07 element list: bar, truss, Euler beam, constant-strain triangle.",
    intuition=["A truss member carries axial force. A beam adds bending, and in some theories shear. A shell adds membrane and bending in a surface. A solid fills a volume. A plane-stress triangle is a 2D continuum, not a shell.", "Interpolation order changes what the element can represent inside itself. A linear bar is exact for an end load because the true displacement is linear. It is not exact for every load."],
    technical=["Course 07 degrees of freedom: bar, one axial displacement; truss node, two translations; Euler beam node, transverse displacement and rotation, plus axial displacement in the frame element of this course; triangle node, two in-plane translations.", "CalculiX names that this course uses, after the user's manual element list: T3D2 truss, CPS3 plane stress, B31 beam, S4 shell. B31 is a beam element with a beam section. It is not the Euler matrix in academy_sim.beam. S4 is a shell. CPS3 is plane stress. They are not substitutes.", "<pre class=\"eq\">truss: axial only; Euler beam: bending, no shear; shell: membrane and bending</pre>"],
    engineering=["An inappropriate choice is a horizontal truss asked to carry a transverse load. Its transverse stiffness is zero. The model is a mechanism. Adding a tiny spring would hide that fact.", "One-dimensional models are the bar, truss, and beam. Two-dimensional models in this course are plane stress and a flat shell idealisation. Three-dimensional solids are named and are not the checked patch."],
    worked=["The same 12 kN and the same 2 m length give two answers. As a hanger with area 500 mm squared the extension is 0.24 mm. As the Course 05 cantilever, depth 200 mm, the tip deflection is 4.8 mm. Both use E = 200 GPa. The ratio is the idealisation, not a mesh error.", "The king-post truss from Course 05 remains a pin-jointed model: rafters 7.5 kN compression, chord 4.5 kN tension. A beam element on those members would be a different structure."],
    python='<a href="../exercises/elements.py">elements.py</a> prints the hanger extension and the cantilever deflection.',
    experiment='<a href="../labs/elements.html">The element laboratory</a> computes both numbers and draws the two idealisations.',
    practice=["Name the degrees of freedom of T3D2 and of an Euler beam node.", "Say why CPS3 is not S4.", "Give one load a truss cannot carry."],
    verification=check("hanger_m", "What is the hanger extension under 12 kN, in metres?", "1e-12", "4") + choice("shell", "Which pairing is honest?", [("shell", "CPS3 is plane stress. S4 is a shell. The Course 07 triangle is not a shell.", "The formulations have different degrees of freedom."), ("same", "CPS3 and S4 are two names for one element.", "A shell has bending stiffness a plane-stress triangle does not."), ("euler", "B31 is the Course 07 Euler beam.", "B31 is a CalculiX beam element. The teaching matrix omits shear.")]),
    mistakes=["Using a truss for a frame and then trusting a bending moment that the element cannot form.", "Calling every surface mesh a shell analysis.", "Refining a mesh to repair a missing stiffness."],
    viva=viva("Whether element choice is recognised as a theory choice.", "Course 07 elements and the hanger number.", "The hanger moves 0.24 mm axially. The cantilever moves 4.8 mm transversely. A shell element is a further theory, with a thickness and a normal.", "delta_axial = P L / (E A), delta_bend = P L^3 / (3 E I).", "Saying a finer mesh would make the truss into a beam.", "What degree of freedom does the Euler beam add that the truss does not have?", "Rotation. The truss has no bending stiffness."),
    research="ShellForm and the rib studies use shell theory on different surfaces. This lesson does not analyse those surfaces.",
    summary="Select the element that contains the deformation you intend to compute. Name the theory when you compare two programs.",
    next="Lesson 03 separates a material, a section, and a support that merely makes the matrix invertible.",
)

add(
    stand="E, density, a thickness, and a support are different kinds of input.",
    objectives=["Assign elastic constants, density, and a section with units.", "Separate essential and natural boundary conditions.", "Reject a support that exists only to silence a singular matrix."],
    previous="Lesson 02 and the Course 05 supports: pin, roller, and fixed end.",
    intuition=["The modulus and Poisson's ratio describe the material. Area, second moment, and shell thickness describe the section. A support describes the surroundings. Putting a thickness into E, or a support into the material card, mixes those jobs.", "Density enters mass and therefore frequency and dynamics. A static bar does not need it. Leaving a dummy density in a static deck is harmless only if no dynamic step reads it."],
    technical=["Isotropic linear elasticity in 3D needs E and nu. A truss uses E and A. Poisson's ratio is stored on the CalculiX *ELASTIC card and does not change the T3D2 axial stiffness. The plane-stress patch does use nu for the lateral strain.", "Essential conditions prescribe displacement or rotation. Natural conditions prescribe force or moment. A distributed load is a natural contribution to F. A concentrated load is a nodal entry in F.", "<pre class=\"eq\">essential: u = u_bar on the support; natural: traction or nodal force</pre>"],
    engineering=["The rectangle is 50 mm by 200 mm. Strong-axis I is b h^3 / 12 with h = 200 mm. Weak-axis I swaps the dimensions. A beam section card that swaps them changes the stiffness by a large factor.", "A physically correct support is one the structure has. A numerical support is one added so a pivot appears. Course 07 refuses the second kind. This course does too."],
    worked=["Yield strain for the teaching bilinear material is Fy / E = 250 MPa / 200 GPa = 0.00125. That number is a material fact. It is not a support.", "On the bar, u(0) = 0 is essential and matches the grip. Fixing the tip as well would make the stress calculation a different problem. The matrix would solve. The structure would not be the one that was pulled."],
    python='<a href="../exercises/materials.py">materials.py</a> prints the yield strain and both second moments of the rectangle.',
    experiment='<a href="../labs/elements.html">The element laboratory</a> keeps the section fixed while the theory changes, so the section is not blamed for the theory.',
    practice=["Compute I strong and I weak for the 50 mm by 200 mm rectangle.", "Classify u(0) = 0 and N(L) = P.", "Say what density is for, on a static bar."],
    verification=check("yield_strain", "What is Fy / E for the teaching steel, as a strain?", "1e-12", "5") + choice("pivot", "The free stiffness is singular. What should you do?", [("pivot", "Find the missing physical support. Do not add a spring.", "A spring is a different structure."), ("spring", "Add a small spring on the diagonal.", "That hides a rigid mode."), ("delete", "Delete the load.", "The load may be legitimate. The support is the open question.")]),
    mistakes=["Using Poisson's ratio as if it scaled a truss.", "Entering shell thickness as an area on a solid-section card, or the reverse.", "Freezing a mechanism with a spring and reporting the displacement."],
    viva=viva("Whether a solvable model is being confused with a physically supported one.", "Essential and natural conditions.", "E and nu are the material. A and I or the thickness are the section. A support must belong to the structure. Yield begins at a strain of 0.00125 for this teaching steel.", "epsilon_y = Fy / E.", "Saying any fix that removes the warning is acceptable.", "Does *DENSITY change the 0.8 mm static bar?", "Not in a static step that never builds a mass matrix."),
    research="A seismic model needs mass. This static bar does not become that model by adding a density card.",
    summary="Material, section, and support are separate inputs. A support is physical or it is a disguise.",
    next="Lesson 04 installs CalculiX and reads a real solver log.",
)

add(
    stand="CalculiX is a solver you run on an input deck. The deck is the model.",
    objectives=["Name ccx, the deck, and the files a run writes.", "Install it on a system this course has checked, and refuse a guessed command on a system it has not.", "Read a short log before opening a picture."],
    previous="Lessons 00 to 03. You can name a node, an element, a material, and a support.",
    intuition=["CalculiX CrunchiX is the solver. The usual command name is ccx. GraphiX, cgx, is the companion pre- and post-processor. This course checks numbers in the text output first.", "An input deck is a text file of keywords. The solver builds the matrices from that text. If the text is wrong, a successful-looking picture is still the wrong model."],
    technical=["The manual used for the keyword names is Guido Dhondt, CalculiX CrunchiX User's Manual. Version 2.22 is the manual edition cited from www.dhondt.de. Ubuntu packages reported by packages.ubuntu.com are calculix-ccx 2.17 on 22.04, 2.21 on 24.04, and 2.21 on 26.04. The executable path in those packages is /usr/bin/ccx.", "The Windows bundle linked from the CalculiX discussion as the 2.22 Windows build is https://www.dhondt.de/calculix_2.22_4win.zip. That archive contains ccx_static.exe and ccx_dynamic.exe. It does not contain a file named ccx.exe. This course runs ccx_static.exe when the name ccx is absent. macOS was not run here. No Homebrew formula is stated.", "A run is ccx followed by the job name without .inp, in the directory that contains the deck. The solver writes .dat for printed tables, .frd for fields, and .sta for step status."],
    engineering=["Node lines, element connectivity, a material, a section, sets, loads, boundary cards, and a step are the minimum static model. Sets exist so a later card can name nodes without repeating them.", "Inspect the log. A missing section or an unknown element type is a failure to keep. The unsupported truss is kept as a failure record. On CalculiX 2.22 ccx_static the process returned status 0, the displacement table was empty, and the log said the scaled right-hand side became too small. Ubuntu calculix-ccx 2.21 also returned status 0, and its stdout did not contain that phrase. The check on every build is an empty displacement table. That is not a displacement."],
    worked=["calculix/bar_truss.inp is one T3D2 element from (0,0,0) to (2,0,0), area 0.0005 m squared, E = 200 GPa, nu = 0.3, tip load 40 kN in x. Nodes 1 is fixed in x, y, and z. Node 2 is fixed in y and z so the 3D truss cannot float sideways.", "The analytical tip displacement is still 0.0008 m. pytest compares the .dat displacement with that value when ccx runs. If ccx is absent the test says so and does not invent the line."],
    python='<a href="../exercises/deck_read.py">deck_read.py</a> counts nodes and keywords in the bar deck. It does not solve it. Installation steps are in <a href="../ENVIRONMENT.md">ENVIRONMENT.md</a>.',
    experiment='<a href="../labs/deck.html">The deck laboratory</a> fetches the same file and lists the keywords in the browser.',
    practice=["Find *SOLID SECTION in the bar deck and say what the next number is.", "Explain the two *BOUNDARY lines.", "Say what you would do if ccx is not on PATH."],
    verification=check("bar_reaction_n", "What reaction, in newtons, closes the 40 kN pull? Positive is +x on the bar.", "1e-2", "4") + choice("absent", "ccx is not installed. The worksheet asks for the CalculiX tip displacement. What is an honest report?", [("absent", "Say the solver did not run. Keep the analytical 0.8 mm labelled as analytical.", "A missing executable is not a result."), ("copy", "Copy 0.8 mm and label it CalculiX.", "That hides the missing run."), ("skip", "Skip the analytical check as well.", "The closed form does not need ccx.")]),
    mistakes=["Writing platform commands that were not checked.", "Calling the .frd picture the verification while ignoring a nonzero exit status.", "Forgetting that a 3D truss has rigid modes the 1D bar does not have."],
    viva=viva("Whether the student can run a deck and read the log.", "The bar deck and the closed form.", "ccx reads the job stem, builds the T3D2 model, and prints displacements. The transverse restraints are part of that model. The axial check is 0.8 mm.", "The command is ccx and the job name, without the .inp suffix.", "Saying the installation worked because a window opened.", "What file holds the printed nodal table?", "The .dat file from *NODE PRINT. The .frd file holds field output."),
    research="Reproducing a paper's solver run starts with the deck, the executable version, and the log. This lesson is that habit on a bar.",
    summary="CalculiX is ccx plus a deck. Install it from a source this course names for your system. Read the log. Do not invent a result when the executable is missing.",
    next="Lesson 05 explains each keyword the bar deck actually uses.",
)

add(
    stand="A keyword is an instruction. The following lines are its data.",
    objectives=["Read *NODE, *ELEMENT, *MATERIAL, *ELASTIC, *SOLID SECTION, *BOUNDARY, *CLOAD, *STEP, *STATIC, and the print cards on a real deck.", "Separate a keyword this course has run from one that is only named.", "Keep *SHELL SECTION and *BEAM SECTION for the elements that need them."],
    previous="Lesson 04 and calculix/bar_truss.inp.",
    intuition=["The deck is read from top to bottom. A set must exist before a card uses it. A step contains the procedure and the loads for that procedure.", "Comments start with **. The solver ignores them. A comment that contradicts the next keyword is how a deck lies to its author."],
    technical=["*NODE takes an id and coordinates. *ELEMENT takes a type, an element set, an id, and the node ids. *MATERIAL names a material. *ELASTIC under it takes E and nu for an isotropic material. *DENSITY takes mass density. *SOLID SECTION assigns that material to an element set. For T3D2 the next line is the area. For CPS3 the next line is the thickness. That distinction is in the element sections of the user's manual and is respected by the two decks.", "*BOUNDARY takes a node or set, a first degree of freedom, a last, and a value. *CLOAD takes a node, a degree of freedom, and a force. *STEP opens a procedure. *STATIC asks for linear statics unless NLGEOM is set on the step. *NODE PRINT and *EL PRINT write tables to the .dat file. *END STEP closes the procedure.", "<pre class=\"eq\">*SOLID SECTION area for T3D2; thickness for CPS3</pre>"],
    engineering=["*BEAM SECTION is used by the column deck, with SECTION=RECT, two thicknesses, and a direction vector for the local 1-axis. *SHELL SECTION is used by the S4 deck, with one thickness. *DLOAD is the distributed-load card. The checked bar uses *CLOAD, so *DLOAD is named here and is not the source of the 0.8 mm.", "Verified by a run means pytest executed ccx on that deck. Named from the manual means the keyword is in the user's manual and this course has not built a result on it. The pages keep those labels."],
    worked=["In bar_truss.inp the element line is type T3D2, nodes 1 and 2. The section value 0.0005 is square metres. The load line is node 2, degree of freedom 1, 40000 N. The static step has no time increment that changes the linear solution.", "kingpost.inp uses the same material pattern and three T3D2 members. patch_cps3.inp changes the type to CPS3 and the section value to a thickness of 0.0025 m. Reading those two section lines apart is the point of the lesson."],
    python='<a href="../exercises/deck_read.py">deck_read.py</a> prints the element type and the node count. <a href="../solutions/hand_checks.py">hand_checks.py</a> prints the analytical companions.',
    experiment='<a href="../labs/deck.html">The deck laboratory</a> parses the bar file in the browser and shows the type string it found.',
    practice=["Quote the *ELEMENT line from the bar deck.", "Say what 0.0005 means on the truss section and what 0.0025 means on the patch.", "Find the card that would have to change to print reactions."],
    verification=check("bar_extension_m", "The analytical tip displacement, in metres, that the bar deck is checked against.", "1e-12", "4") + choice("thickness", "The number under *SOLID SECTION in patch_cps3.inp is 0.0025. What is it?", [("thickness", "The plane-stress thickness in metres.", "CPS3 uses a thickness. T3D2 uses an area."), ("area", "The cross-sectional area.", "That reading belongs to the truss deck."), ("stress", "The stress in pascals.", "Stress is an output, not a section value.")]),
    mistakes=["Reusing a truss area as a shell thickness.", "Putting *NSET after the step that already used the set.", "Assuming every keyword in a forum example was checked in this repository."],
    viva=viva("Whether the student can point at a line and say what number it is.", "The two section decks.", "T3D2 takes an area. CPS3 takes a thickness. The print cards choose the table. The step chooses the procedure.", "Section data sit on the line after the keyword.", "Reciting a keyword list with no deck.", "Where does NLGEOM go when it is used?", "On the *STEP card, as in bar_nlgeom.inp. It is not a material."),
    research="A reproduced deck is citable when the file and the version travel together. A screenshot of keywords is not the deck.",
    summary="Read keywords as typed instructions with data lines. Area, thickness, and beam dimensions are not interchangeable.",
    next="Lesson 06 runs the linear static bar and reads displacement, reaction, and stress.",
)

add(
    stand="Run the bar. Read the displacement, the reaction, and the stress. Then compare like with like.",
    objectives=["Execute the T3D2 bar and the CPS3 patch.", "Recover displacement, reaction, and stress from the printed table.", "Compare with Course 07 only where the idealisation matches."],
    previous="Lesson 05 and the closed form of the bar.",
    intuition=["Linear statics builds K once and solves it once. There is no equilibrium iteration. If the log says the solution finished, you still check equilibrium yourself.", "Course 07's two-element bar and CalculiX's one T3D2 element are the same axial theory only after the 3D rigid modes are restrained. The plane-stress patch is the same stress state only if the thickness restores the area and the element can represent constant stress."],
    technical=["For the truss, strain is the elongation over the length and stress is E times that strain, which equals P / A when the force is the axial force. The patch should recover the same axial stress if it is a constant-stress state. Lateral displacement on the patch depends on nu. The truss has no lateral strain.", "<pre class=\"eq\">u = 0.0008 m, sigma = 80 MPa, R = -40000 N</pre>", "A difference that remains after the idealisations match is a numerical or post-processing difference. A difference that appears because one model bends and the other does not is not a solver error."],
    engineering=["The learner's job is the one in the objectives of the course: define the line, write nodes and elements, choose T3D2, assign the section, support the rigid modes, apply 40 kN, run ccx, and read .dat.", "Stress in the .dat file is the solver's recovered component. Read the column heading before you call it sigma_xx. The analytical 80 MPa is the check, within the tolerance in tests/TOLERANCES.md."],
    worked=["Course 07 on this bar: tip 0.8 mm, stress 80 MPa, support force 40 kN opposite the load. The analytical line is the same. The CalculiX comparison is the same idealisation plus transverse restraints.", "The king-post comparison is separate. Plane truss forces are -7500 N in a rafter and +4500 N in the chord, tension positive. A frame model of that outline is not this truss."],
    python='<a href="../exercises/static_bar.py">static_bar.py</a> prints the three analytical checks. The solver script is <a href="../python/solvers/calculix_run.py">calculix_run.py</a>.',
    experiment='<a href="../labs/truss.html">The truss laboratory</a> computes the plane-truss forces in JavaScript and labels them as that calculation.',
    practice=["Write the three numbers you will look for in the .dat file.", "State the extra restraints on the 3D bar.", "Say which Course 07 model is not a fair comparison for B31."],
    verification=check("truss_rafter_n", "Rafter force in the plane truss, in newtons. Tension is positive.", "1e-2", "4") + choice("match", "Which comparison is an equivalent idealisation?", [("match", "T3D2 bar against P L / (E A), after the transverse restraints.", "Both are axial."), ("beam", "B31 cantilever against the Euler tip, with no comment on shear.", "B31 is not the Euler matrix."), ("shell", "S4 plate against the CPS3 patch.", "One has bending. The other is plane stress.")]),
    mistakes=["Averaging a contour until it matches 80 MPa.", "Comparing a beam deflection with a truss and blaming the mesh.", "Ignoring a reaction that does not equal the load."],
    viva=viva("Whether the student compares formulations before comparing decimals.", "The bar and the truss forces.", "The axial models share 0.8 mm and 80 MPa. The truss rafter is 7.5 kN in compression. A B31 model is reported on its own theory.", "N = EA/L times the projection of the nodal displacements.", "Saying all elements in one program are the same.", "What would nu change on the truss, and on the patch?", "Nothing axial on the truss. Lateral strain on the patch."),
    research="Verification against a closed form is the standard this course uses. It is not a laboratory test of a member.",
    summary="Linear static output is displacement, reaction, and stress. Compare it with an equivalent idealisation and with equilibrium.",
    next="Lesson 07 puts a truss and a beam side by side and keeps their theories apart.",
)

add(
    stand="A truss carries force along its axis. A beam carries moment. The programs must be told which one you mean.",
    objectives=["Build the king-post in OpenSees and in CalculiX as a truss.", "Build the cantilever as an Euler beam and say what B31 adds.", "Recover a reaction and an internal force."],
    previous="Lesson 06, Course 05 joints, and Course 07 beam elements.",
    intuition=["Element local axes follow the member. A direction card rotates a beam section so the strong axis is the one you think it is. A swapped direction is a swapped I.", "Releases matter when a joint is a pin. The truss has no rotational unknown, which is a total release of moments. A beam with a moment release is a different card and is not used in the checked Euler frame."],
    technical=["The plane truss stiffness is (EA/L) in the member direction, rotated by the direction cosines. Internal force is EA/L times the axial stretch. Course 05 joint equilibrium gives the same member forces for this loading.", "The Euler frame matrix in academy_sim.beam has axial, bending, and rotation terms and no shear term. OpenSees elasticBeamColumn with a Linear geomTransf is the element asked to match it. CalculiX B31 uses *BEAM SECTION and is not forced to equal that matrix.", "<pre class=\"eq\">cantilever tip = P L^3 / (3 E I) = 0.0048 m</pre>"],
    engineering=["Orientation for the column deck is the vector on the line after the rectangular thicknesses. That vector is the local 1-direction and must not be parallel to the beam. The checked Euler cantilever does not need that card because its axes are in the teaching matrix.", "Internal beam forces in the Euler model can be recovered from the end shears and moments. The simply supported beam reactions are 8 kN and 4 kN. The moment under the load is 16 kN m."],
    worked=["King-post: nodes (0,0), (6,0), (3,4) m, A = 500 mm squared, E = 200 GPa, 12 kN down at the apex. Left support fixed, right support a roller. Apex displacement is 0.57 mm downward in the teaching truss.", "Simply supported beam: span 6 m, 12 kN down at 2 m, section 50 mm by 200 mm. Two elements with a node at the load recover 6.4 mm downward. One element on the whole span cannot represent the kink in shear and is the Course 07 warning, repeated here."],
    python='<a href="../exercises/beam_truss.py">beam_truss.py</a> prints the rafter force and the beam reactions. OpenSees scripts live in <a href="../python/solvers/opensees_models.py">opensees_models.py</a>.',
    experiment='<a href="../labs/beam.html">The beam laboratory</a> recovers the reactions from the teaching beam. <a href="../labs/truss.html">The truss laboratory</a> recovers the member forces.',
    practice=["Compute the cantilever tip on paper.", "State the geomTransf used for the OpenSees comparison.", "Explain one reason a B31 tip may differ."],
    verification=check("beam_down_m", "Downward displacement under the 12 kN load, in metres, from the two-element Euler beam.", "1e-9", "4") + choice("release", "The king-post members have no moment. Why?", [("release", "The element is a pin-ended truss. Rotation is not an unknown.", "That is the theory."), ("forgot", "The bending rows were left out by mistake.", "They were never part of this element."), ("area", "The area is zero.", "The area is 500 mm squared.")]),
    mistakes=["Comparing B31 deflections with Euler deflections as if the theories were identical.", "Putting a beam orientation along the member axis.", "Reading a truss axial force as a bending moment."],
    viva=viva("Whether truss and beam results are being kept in their own theories.", "Course 05 numbers.", "The truss matches the joint method. The Euler beam matches 6.4 mm and the 8 kN and 4 kN reactions. OpenSees Linear beam-column is the program asked to match the Euler matrix. B31 is reported separately.", "P a^2 b^2 / (3 E I L) = 0.0064 m.", "One screenshot with both programs and no element name.", "What does a Linear geomTransf exclude?", "Geometric nonlinearity. P-delta and corotational transformations are different choices and are not this check."),
    research="A published frame model should name the element and the transformation. This lesson is that naming on a small frame.",
    summary="Truss and beam are different structures. Match OpenSees to the Euler matrix. Do not force CalculiX B31 onto that matrix.",
    next="Lesson 08 separates a continuum patch from a shell.",
)

add(
    stand="A plane-stress triangle lives in its plane. A shell has a thickness and a normal, and it can bend.",
    objectives=["State what CPS3 carries and what it cannot carry.", "State what an S4 shell adds.", "Judge mesh quality without calling a plane-stress mesh a shell."],
    previous="Lesson 02, the Course 07 constant-strain triangle, and the Course 06 shell as geometry only.",
    intuition=["Continuum discretisation fills the area or the volume with elements that strain in their own plane or space. A shell idealisation collapses the thickness into a number and keeps a midsurface.", "Membrane behaviour is in-plane stretching. Bending is curvature of the midsurface. A plane-stress element has membrane response in its plane and no bending stiffness out of that plane."],
    technical=["CPS3 in the CalculiX manual is a three-node plane-stress element. The section value is the thickness. The checked patch is a rectangle 2 m by 0.2 m, thickness 0.0025 m, so the area matches the bar. Two triangles share the diagonal.", "S4 is a four-node shell. *SHELL SECTION gives the thickness. The node order sets the surface. shell_s4.inp is that element with a normal load. Its displacement is not compared with the patch and not compared with the Euler beam.", "Interpolation: CPS3 is linear in the plane, so a constant strain state is inside its space. A coarse shell mesh can represent a bilinear surface and still miss a boundary layer. Mesh quality, distorted angles, and a flipped normal are modelling errors, not post-processing themes.", "<pre class=\"eq\">plane stress: in-plane sigma; shell: membrane force and bending moment</pre>"],
    engineering=["Boundary conditions on the patch restrain the left edge axially and one node transversely, so the patch can contract with nu. Fully fixing the left edge in both directions would add a constraint the uniaxial bar does not have.", "The Course 06 educational shell is still only a surface. This lesson does not assign it a thickness, a load, or a support."],
    worked=["Analytical uniaxial stress on the patch is 80 MPa if the total force is 40 kN and the area is 0.0005 m squared. The right-hand nodes each receive 20 kN. That pair of forces is the consistent split of a uniform traction on a linear edge.", "The hanger at 0.24 mm and the cantilever at 4.8 mm remain the browser evidence that membrane and bending are different answers. The S4 file is the shell keyword example, solved only when ccx is present, and not used as either of those two numbers."],
    python='<a href="../exercises/idealisation.py">idealisation.py</a> prints the hanger and the cantilever. The patch deck is <a href="../calculix/patch_cps3.inp">patch_cps3.inp</a>.',
    experiment='<a href="../labs/shell.html">The shell idealisation laboratory</a> plots those two displacements and names the S4 deck without copying a solver displacement into the picture.',
    practice=["Compute the patch area from thickness and height.", "Say what a flipped shell normal changes.", "Explain why refining CPS3 does not create bending stiffness."],
    verification=check("cantilever_down_m", "Cantilever tip deflection for 12 kN on 2 m, in metres.", "1e-9", "4") + choice("plane", "A constant-strain triangle in plane stress is refined. What appears?", [("plane", "A better plane-stress approximation. Not a shell.", "Bending stiffness was never in the element."), ("shell", "Shell bending moments.", "No rotational degree of freedom was added."), ("course06", "The Course 06 shell analysis.", "That surface is still only geometry.")]),
    mistakes=["Calling CPS3 a shell because it has a thickness.", "Using the Course 06 node count as a stress result.", "Ignoring a warped or flipped shell and reading the contour anyway."],
    viva=viva("Whether plane stress and shell theory are being kept apart.", "The patch area and the cantilever formula.", "CPS3 carries in-plane stress. S4 carries membrane force and bending. The 4.8 mm tip is an Euler beam, not the shell deck.", "A = thickness times height = 0.0005 m squared on the patch.", "Saying thickness on a card makes every element a shell.", "What does the shell deck's result get compared with in this course?", "Nothing analytical in the Euler or bar set. It is a different model."),
    research="A shell-buckling paper needs a shell theory, imperfections, and experiments. This lesson does not provide that chain.",
    summary="Continuum plane stress and shell bending are different models. Thickness on CPS3 is not a shell. The Course 06 surface is still not an analysis.",
    next="Lesson 09 derives a linear buckling factor and compares an Euler column with a CalculiX eigenvalue.",
)

add(
    stand="A buckling factor scales the reference load. It is not the collapse load of a real imperfect member.",
    objectives=["Write the linear buckling eigenvalue problem.", "Compute a pinned Euler load.", "Explain boundary-condition and mesh sensitivity, and the limit of the factor."],
    previous="Lesson 08, Course 05 Euler buckling, and Course 04 eigenvalues.",
    intuition=["A column can carry a compressive load and still be straight in the linear theory. The buckling calculation asks for a load level at which a second, bent shape is also an equilibrium. That shape is the eigenmode.", "The factor multiplies the reference load that was already applied. Change the reference load and the factor changes so the product stays the critical load, if the theory is linear. Change the supports and the product changes because the structure changed."],
    technical=["Linearised buckling solves (K + lambda Kg) phi = 0. K is the stiffness at the reference state. Kg is the geometric stiffness from the reference stress. lambda is the factor. phi is the mode.", "<pre class=\"eq\">Pcr = pi^2 E I / (K L)^2</pre>", "For the pinned rectangle, bending about the weak axis, I = depth * width^3 / 12, L = 2 m, K_factor = 1, E = 200 GPa. The analytical load is that formula. CalculiX scales the load written inside the *BUCKLE step. column_buckle.inp puts 1000 N in the static step and writes no *CLOAD in the buckling step, so the printed factor is not 1000 N multiplied up to the Euler load. The deck stays as an exploratory B31 input. The page check stays the analytical Euler load.", "An eigenvalue buckling factor ignores large-displacement collapse, plasticity, and imperfections. It is not the capacity of an imperfection-sensitive shell."],
    engineering=["Mesh sensitivity: too few beam elements can miss the half-wave. Boundary sensitivity: a fixed end changes the effective length. The deck pins the end translations in the plane and restrains the out-of-plane translation. Fixing beam rotations 4 and 5 as well removed the bending mode on the Windows 2.22 static executable and left a factor near 4.35e10. Those rotations are free in the deck that is shipped.", "The 1000 N compression is not inside the buckling step. Do not multiply the printed factor by 1000 N and call the product an Euler load."],
    worked=["Weak I for 50 mm by 200 mm is 2.0833e-6 m to the fourth. Pcr is about 1.028e6 N. That is the analytical number the page check uses.", "On CalculiX 2.22, the Windows executable ccx_static built on 4 Aug 2024, the first printed factor of column_buckle.inp was 732.8435. The log contains a NaN warning and then the factor table. Ubuntu calculix-ccx 2.21 on the GitHub test runner parsed a non-finite first factor for the same deck. On CalculiX 2.24, Windows ccx_i4_static built on 15 Nov 2026 printed 18.43138, and the later factors were about 4.5e16. An Euler multiplier of the 1000 N static load would be about 1028. The three builds do not agree, and none of them is that multiplier. The old screen that accepted any finite factor between 50 and 5000 was removed. The page check stays the Euler load.", "A mode shape that is sideways is the one to read. A mode that is axial shortening or a restrained direction means the supports did not select the Euler problem you think you posed."],
    python='<a href="../exercises/euler_load.py">euler_load.py</a> prints Pcr. The deck is <a href="../calculix/column_buckle.inp">column_buckle.inp</a>.',
    experiment="<a href=\"../labs/buckle.html\">The buckling laboratory</a> recomputes the Euler load as you change the effective-length factor. It does not run *BUCKLE.",
    practice=["Compute Pcr for K_factor = 2 and say what support that implies.", "Write the eigenvalue equation in words.", "State one physical effect the factor leaves out."],
    verification=check("euler_pcr_n", "Pinned weak-axis Euler load, in newtons.", "1", "6") + choice("factor", "A buckling factor of 500 is printed for a 1000 N reference load. What is the critical load in that linear problem?", [("factor", "500 kN, and only for that discrete model.", "The factor scales the reference load."), ("collapse", "The measured collapse load.", "No imperfect nonlinear test was run."), ("euler", "Exactly the Euler load, whatever the element was.", "The element still has to be the Euler theory.")]),
    mistakes=["Reporting the factor as a force.", "Calling the first mode meaningful when the supports removed that direction.", "Using a linear factor as the design capacity of a thin shell."],
    viva=viva("Whether lambda is being read as a load, and whether the element matches Euler.", "The Euler formula and *BUCKLE.", "Pcr is pi squared E I over L squared for this pin-ended column. The B31 deck does not put the 1000 N inside *BUCKLE, so its printed factor is not that Euler load. The shell plate in Course 10 is a different model. Neither number is a measured collapse load.", "(K + lambda Kg) phi = 0.", "Saying the eigenvalue is the laboratory failure load.", "What does an imperfection do that this eigenvalue omits?", "It selects a path and usually lowers the peak load in a nonlinear analysis. The linear factor does not include that path."),
    research="Shell buckling research needs nonlinear analysis and measured imperfections. This factor is the teaching eigenvalue only.",
    summary="Linear buckling scales a reference load by an eigenvalue. The Euler column is the analytical check. The factor is not a complete collapse prediction.",
    next="Lesson 10 separates a small nonlinear bar from a claim about shells.",
)

add(
    stand="Nonlinearity changes the tangent. A small bar with NLGEOM is still a small bar.",
    objectives=["Separate geometric and material nonlinearity.", "Follow a Newton iteration on a scalar residual.", "State what the checked nonlinear files actually contain."],
    previous="Lesson 09 and the linear bar.",
    intuition=["Geometric nonlinearity means the equilibrium is written on the displaced shape, or the strain measure itself is nonlinear. Material nonlinearity means the stress-strain law changes, usually because of yielding.", "A Newton loop linearises the residual, solves for a correction, and repeats. The residual has to fall. A large load step can diverge even when a smaller step would converge. That is a numerical fact, not evidence that the structure is impossible."],
    technical=["The teaching scalar problem is k u + c u^3 = P with k = 1000 N/m, c = 1000 N/m cubed, and P = 100 N. The tangent is k + 3 c u squared. The loop from zero meets a residual below 1e-12. That loop is not CalculiX.", "bar_nlgeom.inp is the T3D2 bar with NLGEOM on the step. The axial strain is about 0.0004, so the geometric change is small. The file does not include plasticity and it does not include an imperfection.", "The bilinear material in Lesson 14 is the material nonlinearity this course calculates. It is not switched on inside the NLGEOM bar.", "<pre class=\"eq\">R(u) = k u + c u^3 - P, Kt = dR/du</pre>"],
    engineering=["Load increments cut the path into steps. A convergence test watches a residual norm or a displacement increment. Loosening the test until the step passes hides a residual that still carries force.", "Imperfections are introduced here as an idea: a small geometric disturbance selects a buckling path. None of the checked files is an imperfect shell. A basic NLGEOM bar does not validate an imperfection-sensitive shell design."],
    worked=["The Newton unknown for the cubic is whatever the shared function returns, and the last residual is at the tolerance. The page check asks for the step count of that same function.", "The linear bar tip is 0.8 mm. The NLGEOM run is allowed to differ slightly. It is still the axial bar. It is not a snap-through of a shallow arch, and the course does not claim that it is."],
    python='<a href="../exercises/newton_loop.py">newton_loop.py</a> prints the unknown and the residual. The deck is <a href="../calculix/bar_nlgeom.inp">bar_nlgeom.inp</a>.',
    experiment='<a href="../labs/nonlinear.html">The convergence laboratory</a> plots the residual of the scalar loop.',
    practice=["Write Kt for the cubic at u = 0.", "Say which nonlinear flag the bar deck sets.", "Say which nonlinear effects it does not set."],
    verification=check("newton_steps", "How many residual evaluations does the scalar Newton loop record before it stops?", "0", "0") + choice("shell", "The NLGEOM bar finishes. What may you claim?", [("shell", "The axial bar was run with geometric nonlinearity at a small strain. Not a shell proof.", "The file contains one truss and no imperfection."), ("capacity", "An imperfect shell's capacity is now known.", "No shell and no imperfection were in the deck."), ("plastic", "The steel yielded.", "The material card is still linear elastic.")]),
    mistakes=["Treating a fallen residual as experimental validation.", "Using one huge increment and concluding the physics failed.", "Importing a NiTi model into a story that ran linear steel."],
    viva=viva("Whether the flags in the deck match the claims in the sentence.", "The cubic residual and the NLGEOM deck.", "Geometric nonlinearity is requested on one small truss. Material nonlinearity is a separate bilinear example. The Newton loop you can see is scalar. None of these is an imperfect shell.", "Kt = k + 3 c u^2.", "Saying nonlinear means the hard problem is finished.", "What would you add before talking about shell buckling capacity?", "A shell element, a nonlinear path, an imperfection study, and a check against a known case. This bar is not those additions."),
    research="Nonlinear shell papers live or die on imperfections and equilibrium paths. This course stops before that claim.",
    summary="Name the nonlinearity the file actually uses. Watch the residual. Do not promote a small NLGEOM bar into a shell proof.",
    next="Lesson 11 reads the files CalculiX writes and refuses to trust a contour without a number.",
)

add(
    stand="The number in the table is the result. The colour is a picture of a number.",
    objectives=["Name .inp, .dat, .frd, and .sta.", "Read displacement, stress, and reaction from the printed file.", "Use a viewer on a file this course actually writes, and say what that file is."],
    previous="Lesson 06 and a completed static run.",
    intuition=[".inp is the input. .dat is the printed table from *NODE PRINT and *EL PRINT. .frd is the field file CalculiX GraphiX is built to read. .sta is the step log: increments, iterations, and whether the step finished.", "A contour interpolates values onto colours. Two viewers can use different scales for the same file. The nodal number does not depend on the palette."],
    technical=["Displacement in the bar table is the solved u. Reaction forces are the support components when RF is requested. Stress is the recovered element stress. The deformed view is the coordinates plus a scale times u. A scale is a display choice. It is not a new analysis.", "ParaView was not installed on the machine that wrote this course, so no ParaView session is claimed. CalculiX's own viewer is cgx. The file samples/bar_analytical.vtk is the analytical bar, written by python/post/write_vtk.py so a viewer can be practised. Its header says it is not a .frd conversion. The project strip writes a separate VTU from the CalculiX table: nodal displacement and its magnitude in metres, and cell values of sigma_x, sigma_y, and tau_xy in pascals. The von Mises array is named von_mises_from_averaged_components_pa. It is the plane-stress formula applied to those averaged components, not the average of the von Mises value at each integration point. The point coordinates are the mesh, not a magnified plot. A VTK XML reader checked that file. The ParaView window was not opened.", "<pre class=\"eq\">displayed coordinate = X + scale * u</pre>"],
    engineering=["Export workflow that this course stands behind: run ccx, read .dat for the check, keep .frd for cgx, and open the analytical VTK only as a viewer exercise. A third-party .frd converter is not run here and is not required.", "If a contour and the .dat table disagree, believe the table and then find the scale, the component, or the set that the picture used."],
    worked=["For the bar, the tip line in the displacement table should be 0.0008 m in x and zeros in y and z, within solver tolerance. The fixed node should show a reaction of -40000 N in x. Stress should be 80 MPa axial.", "The VTK point data carries the same analytical tip. Opening it in a viewer and reading the scalar is the exercise. Painting it cyan does not add a digit of evidence."],
    python='<a href="../python/post/write_vtk.py">write_vtk.py</a> writes the analytical VTK. <a href="../exercises/read_table.py">read_table.py</a> parses a displacement table from text.',
    experiment='<a href="../labs/fields.html">The field laboratory</a> shows the stress number beside a colour strip and asks for the number.',
    practice=["Match each extension to the file that wears it.", "Read a displacement from a pasted .dat block with the course parser.", "Say what a deformation scale of 100 means."],
    verification=check("bar_stress_pa", "Which stress, in pascals, is the bar check?", "1", "4") + choice("colour", "A contour is red at the tip. What do you know?", [("colour", "Nothing, until the scale and the .dat number are read.", "Colour is a legend, not a measurement."), ("fail", "The bar has yielded.", "80 MPa is below the 250 MPa teaching yield."), ("exact", "The displacement is exact because the picture is smooth.", "Smoothness is the interpolation.")]),
    mistakes=["Trusting a rainbow scale with no numbers.", "Calling the analytical VTK a CalculiX result.", "Quoting a deformed screenshot as a displacement without the scale."],
    viva=viva("Whether a picture is being used as a measurement.", "The four file extensions.", "The .dat table holds the printed displacement, reaction, and stress. The .frd file is for the field viewer. The VTK in this course is analytical. ParaView was not part of the checked run.", "u_tip = 0.0008 m.", "Saying the colours show it is fine.", "What does .sta tell you that the picture does not?", "Whether the increments finished. A picture can be drawn from a failed step's last attempt."),
    research="A paper figure needs a number, a unit, and a file. A contour without those is not a result.",
    summary="Read .dat for the value, .sta for the step, and .frd for the field. A colour confirms a pattern only after the number is known.",
    next="Lesson 12 changes program. OpenSeesPy builds the model in Python objects rather than in a deck.",
)

add(
    stand="OpenSeesPy builds a model by commands: dimension, nodes, elements, and an analysis the user assembles.",
    objectives=["Name the model builder, ndm, ndf, nodes, constraints, transformations, elements, materials, and the analysis objects.", "Contrast that sequence with a CalculiX deck.", "Keep the teaching JavaScript frame out of any sentence that claims an OpenSees run."],
    previous="Lessons 00 to 11. You can read a deck. You do not yet need to have called OpenSees.",
    intuition=["A deck is a document the solver reads. OpenSeesPy is a library: your script calls ops.model, ops.node, ops.element, and then an analysis. The order is the model. A forgotten fix is a forgotten support.", "ndm is the space dimension. ndf is the number of degrees of freedom at each node. A plane truss uses 2 and 2. A plane frame uses 2 and 3 because of the rotation."],
    technical=["The analysis objects are the constraint handler, the numberer, the system of equations, the convergence test, the algorithm, the integrator, and the analysis type. Static load control with a linear algorithm is enough for the elastic checks. A nonlinear material needs a Newton algorithm and a real test.", "CalculiX binds those choices inside ccx. OpenSees makes them visible. Neither visibility nor invisibility proves the element.", "<pre class=\"eq\">model(basic, ndm, ndf) then nodes, elements, pattern, analysis</pre>"],
    engineering=["The checked OpenSees elements are truss with an Elastic material, elasticBeamColumn with Linear transformation, and Steel01 on a unit-length truss used as a stress probe. Mass is ops.mass. A load pattern ties a time series to nodal loads.", "The browser builder in the laboratory assembles the same Euler portal with academy_sim. It prints that it did not call OpenSees. The script that does call OpenSees is opensees_models.py, and it runs only when the package imports."],
    worked=["The portal is 3 m high and 4 m wide, fixed at both bases, with the 50 mm by 200 mm section and a 10 kN horizontal load at the left eaves. The teaching drift is the frame_drift_m value. Base shear closes to -10 kN.", "An OpenSees run of elasticBeamColumn and Linear is compared with that drift when the package is installed. A CalculiX shell of a different mesh is not that comparison."],
    python='<a href="../exercises/frame_check.py">frame_check.py</a> prints the teaching drift and the base shear. The OpenSees function is portal() in the solver module.',
    experiment='<a href="../labs/builder.html">The model-builder laboratory</a> assembles the portal in JavaScript and shows the drift.',
    practice=["State ndm and ndf for the plane truss and the plane frame.", "Name the geomTransf on the checked beam.", "Say what the page does when the import fails."],
    verification=check("frame_drift_m", "Teaching portal drift at the loaded eaves, in metres.", "1e-9", "4") + choice("import", "OpenSeesPy does not import. What does the course do?", [("import", "It says the library is absent and keeps the teaching drift labelled as the Euler model.", "Absence is reported."), ("copy", "It copies the teaching drift into an OpenSees table.", "That would fake a run."), ("calculix", "It runs the shell deck instead and uses that drift.", "The shell is a different model.")]),
    mistakes=["Assuming a script ran because the file exists.", "Using ndf = 2 for a beam and then discovering the rotation has nowhere to go.", "Comparing the portal drift with a CalculiX B31 model as if they were the same element."],
    viva=viva("Whether the student can say which program produced a number.", "The portal equilibrium.", "OpenSeesPy is a sequence of modelling commands and analysis objects. The teaching drift comes from the Euler assembler. The OpenSees comparison uses elasticBeamColumn and Linear, and only when the import works.", "Sum of base horizontal reactions = -10 kN.", "Saying the Python file is the result.", "What does ndf = 3 buy in a plane frame?", "A rotation at each node, which the beam element needs."),
    research="A reproducible OpenSees study is the script, the version, and the check. A plot without the script is not reproducible.",
    summary="OpenSeesPy exposes the model builder and the analysis objects. CalculiX hides them in a deck. The portal check is Euler against Euler, when OpenSees is really executed.",
    next="Lesson 13 builds the truss, the cantilever, and the portal as structural systems.",
)

add(
    stand="A small frame is enough if the reactions close and the element is the one you named.",
    objectives=["Build a 2D truss and a 2D elastic frame.", "Assign a transformation, a section, and a mass where a mass belongs.", "Compare with hand calculations where the formulations match."],
    previous="Lesson 12, Course 05, and Course 07.",
    intuition=["A structural system is nodes, members, supports, and loads that together represent a question. The king-post question is member force. The beam question is deflection and reaction. The portal question is drift and base shear.", "Mass is not a load. A static pattern does not use the mass. A later eigen command does. Putting mass on a static-only model changes nothing until a dynamic analysis is asked for."],
    technical=["The truss element uses area and an elastic modulus. The beam-column element uses area, modulus, and Iz, plus a geometric transformation. Linear means small-displacement kinematics.", "Course 07's truss and beam are the formulations that match. The portal has no Course 07 twin. Its check is equilibrium of the discrete model and agreement with OpenSees when that program runs.", "<pre class=\"eq\">sum of horizontal reactions + 10 kN = 0</pre>"],
    engineering=["Cross-section: A = 0.01 m squared, I strong = b h cubed over 12. Boundary conditions: pins and rollers for the truss, a fixed root for the cantilever, two fixed bases for the portal.", "Static load patterns are Plain patterns with a Linear time series for a one-step load, or a Constant series when a transient needs a steady force. The names matter because a later lesson reuses them."],
    worked=["Cantilever: 2 m, 12 kN down, Euler tip 4.8 mm downward, root shear equal to the load. That is the hand calculation and the teaching beam, and the OpenSees target.", "King-post apex movement is 0.57 mm down. Rafter compression is 7.5 kN. Those are the Course 05 and Course 07 numbers, recovered again from the shared truss function."],
    python='<a href="../exercises/beam_truss.py">beam_truss.py</a> and <a href="../python/examples/cantilever_opensees.py">cantilever_opensees.py</a>. The example prints an OpenSees tip only if the import works.',
    experiment='<a href="../labs/beam.html">The beam laboratory</a> and <a href="../labs/builder.html">the builder</a> compute the teaching values.',
    practice=["Write the cantilever formula and the number.", "Show horizontal equilibrium of the portal.", "Name one model you will not compare with B31."],
    verification=check("cantilever_down_m", "Euler cantilever tip, in metres.", "1e-9", "4") + choice("mass", "You add mass and run only a static load pattern. What changes in the static displacement?", [("mass", "Nothing. Mass waits for a dynamic or eigen analysis.", "The static stiffness problem does not use M."), ("softer", "The frame becomes softer.", "E and I did not change."), ("heavier", "The reactions grow by the weight.", "Weight is a load. Mass is not automatically a weight.")]),
    mistakes=["Comparing the portal with the king-post displacement.", "Forgetting the transformation tag on the beam element.", "Reporting an OpenSees number from a script that never imported."],
    viva=viva("Whether each system has a check that belongs to it.", "The three closed checks: truss forces, cantilever tip, portal shear.", "The truss matches joints. The cantilever matches P L cubed over 3 E I. The portal matches equilibrium and, when executed, elasticBeamColumn. Mass is unused in the static solve.", "delta = P L^3 / (3 E I) = 0.0048 m.", "One sentence that says the model ran.", "Which of these three is indeterminate?", "The fixed portal. The truss and the simply supported beam are determinate."),
    research="Hand equilibrium is still the first check of a research model. This portal is small enough that the check fits on a page.",
    summary="Build the truss, the Euler cantilever, and the portal. Check forces, the closed-form tip, and base shear. Leave B31 in its own column.",
    next="Lesson 14 draws a bilinear cycle and keeps it separate from any NiTi model.",
)

add(
    stand="Yield, unload, and a residual strain are material facts. They are not automatically the frame's elements.",
    objectives=["Define a bilinear uniaxial law with E, Fy, and b.", "Compute a loading and unloading path.", "Say what a nonlinear algorithm is checking."],
    previous="Lesson 10 and the yield strain from Lesson 03.",
    intuition=["Elastic unloading follows the original modulus. The stress at zero strain after a plastic excursion is not zero. That leftover is the residual stress for this strain-controlled path, or a residual strain if the stress is brought back to zero. The checked path returns to zero strain, so the leftover is a stress.", "Hysteresis is the loop formed when the path reverses. The area inside a loop is dissipated energy. One reversal is enough to see the rule."],
    technical=["The parameters match OpenSees Steel01: Fy, E0, and b, where the post-yield slope is b E. Hardening is kinematic. For E = 200 GPa, Fy = 250 MPa, b = 0.02, and a strain of 0.002, the stress is 253 MPa. Unloading to zero strain reaches -147 MPa.", "This is not the NiTi return map used in a separate research model. Nothing in the portal script assigns Steel01 unless the steel_cycle() function is the one you called.", "<pre class=\"eq\">sigma = 253 MPa at epsilon = 0.002; sigma = -147 MPa at epsilon = 0 after that</pre>", "A Newton algorithm on a nonlinear element repeats until the test passes. DisplacementControl is used on the unit truss so the strain path is the input. Failure to converge is kept, not replaced by the last iterate."],
    engineering=["Material parameters need units. 250 MPa and 200 GPa are a pair. 250 and 200 without units are not a steel.", "The structural models in Lessons 13 and 16 stay elastic. The nonlinear material is a uniaxial probe. Saying the frame yielded because the probe yielded is a false sentence."],
    worked=["Strain path 0, 0.002, 0. Elastic prediction at 0.002 would be 400 MPa, which is past yield. The return lands at 253 MPa. The elastic unload over a strain of 0.002 drops the stress by 400 MPa, to -147 MPa, still inside the shifted yield surface.", "OpenSees Steel01 on a truss of area 1 and length 1 is the program check, when the library imports. The teaching function is the reference either way."],
    python='<a href="../exercises/hysteresis.py">hysteresis.py</a> prints both stresses. steel_cycle() is the OpenSees path.',
    experiment='<a href="../labs/hysteresis.html">The hysteresis laboratory</a> draws the teaching path from the same function.',
    practice=["Compute the stress at strain 0.002 by hand.", "State what b means.", "Say where Steel01 is not used."],
    verification=check("bilinear_peak_pa", "Stress at strain 0.002, in pascals.", "1", "4") + choice("niti", "Which sentence is acceptable?", [("niti", "The probe used Steel01 with the stated b. The portal stayed elastic. NiTi was not called.", "Name the function that ran."), ("frame", "The portal yielded because a bilinear example exists in the course.", "The portal element is elasticBeamColumn."), ("same", "Steel01 is the NiTi model.", "They are different constitutive models.")]),
    mistakes=["Reading b as a tangent modulus in pascals rather than a ratio.", "Plotting a loop and calling it a cyclic test of a member.", "Letting a failed Newton step keep its last stress."],
    viva=viva("Whether the material that was integrated is the material in the sentence.", "The two stresses and the meaning of b.", "The uniaxial kinematic law reaches 253 MPa and then -147 MPa. Steel01 is that law in OpenSees when steel_cycle runs. The frame models do not call it. NiTi is a different model and is not invoked.", "Et = b E = 0.02 times 200 GPa.", "A loop with no parameters.", "What changes if b is 0?", "The post-yield slope is flat. The stress stays at Fy until reversal. The 253 MPa result was for b = 0.02."),
    research="Constitutive research has its own tests. This uniaxial probe is not that programme and does not calibrate it.",
    summary="Compute the bilinear path from E, Fy, and b. Keep it in the element that names it. Leave NiTi out of the sentence.",
    next="Lesson 15 treats a failed analysis as data.",
)

add(
    stand="A failed analysis is a result. Read it. Do not delete it quietly.",
    objectives=["Name the handler, numberer, system, test, algorithm, and integrator.", "Recover reactions after a successful static step.", "Diagnose a singular model and a failed iteration without inventing a displacement."],
    previous="Lessons 12 to 14.",
    intuition=["The constraint handler applies the supports. The numberer orders the equations. The system is the linear algebra package. The test says when to stop. The algorithm builds the next correction. The integrator chooses load control, displacement control, or a time step.", "If any one of those is wrong, the symptom is a warning, a singular matrix, or a test that never passes. The symptom is evidence. Replacing it with a nearby number destroys the evidence."],
    technical=["For the elastic checks the algorithm is Linear and the integrator is LoadControl of 1. One step should finish. Reactions are requested after the solve. The horizontal reactions of the portal sum to the negative of the 10 kN load.", "singular.inp has a truss, a load, and no support. On CalculiX 2.22 ccx_static the exit status was still 0. The .dat file was empty and the log said the scaled right-hand side became too small. Ubuntu calculix-ccx 2.21 also returned status 0, without that phrase in stdout. The teaching assembler refuses the same pattern with no added spring. No displacement is invented from either outcome.", "<pre class=\"eq\">R = K u - F_applied</pre>"],
    engineering=["Common errors: wrong ndf, a transformation that was never created, a load on a fixed degree of freedom that you then forget, duplicate nodes, and a test tolerance so tight that roundoff fails a linear step. Each one has a place to look.", "Static increments cut a load factor. If the first increment fails, reduce it only after you know the model is supported. A smaller step does not add a missing support."],
    worked=["The bar reaction is -40000 N. That is Ku - F at the fixed degree of freedom. If your script prints a tip displacement and a reaction near zero, the support was applied to the wrong node.", "When OpenSees analyze returns a nonzero status, steel_cycle and the transient functions raise. They do not return the last trial displacement as if it were accepted."],
    python='<a href="../exercises/diagnostics.py">diagnostics.py</a> prints the portal base shear and refuses a singular teaching system. The singular deck is <a href="../calculix/singular.inp">singular.inp</a>.',
    experiment='<a href="../labs/builder.html">The builder</a> shows the shear check. A singular truss is discussed in the lesson text rather than drawn as a fake displacement.',
    practice=["List the seven analysis calls in order.", "Compute the bar reaction from equilibrium alone.", "Say what you archive when a run fails."],
    verification=check("frame_base_shear_n", "Sum of the portal's horizontal support forces on the frame, in newtons.", "1e-4", "4") + choice("fail", "The singular deck writes no displacement table. What do you archive?", [("fail", "The input and the log. No displacement.", "The failure is the result."), ("zero", "A zero displacement, marked successful.", "Zero was not solved."), ("spring", "A rerun with a spring, unmarked.", "The spring is a different model and must be labelled if you study it.")]),
    mistakes=["Catching an exception and printing the expected analytical answer.", "Reading reactions before the reaction command, then trusting zeros.", "Tightening a mesh because a support was missing."],
    viva=viva("Whether failure is preserved.", "The reaction formula and the singular deck.", "A successful static step has a status you checked and reactions that balance the load. A singular model stops. The log is the record. A spring is not added in silence.", "R = K u - F.", "Saying the solver is unstable.", "What is the difference between a handler and an algorithm?", "The handler applies constraints. The algorithm iterates on the residual."),
    research="A research log that keeps only successful runs cannot explain a failure. Keep the failing deck.",
    summary="Name every analysis object. Check the status. Balance the reactions. Archive a failure without decorating it.",
    next="Lesson 16 adds mass and reads frequencies.",
)

add(
    stand="A frequency is an eigenvalue of mass and stiffness. A mode is the shape that goes with it.",
    objectives=["Form the generalised eigenproblem.", "Compute the period of the teaching oscillator.", "Connect the result to Course 04 eigenvalues and Course 03 oscillators."],
    previous="Course 03 oscillator, Course 04 eigenproblems, and Lesson 13.",
    intuition=["Stiffness pulls back. Mass stores the motion. The squared circular frequency is the ratio for a single degree of freedom. A frame has a family of ratios and shapes.", "Modal participation says how strongly a mode moves with a rigid direction. A high frequency with tiny participation may be real and still irrelevant to a base motion. This course computes the single-degree frequency exactly and leaves participation factors for a later reading of a multi-degree run."],
    technical=["The problem is K phi = omega squared M phi. For one spring and one mass, omega = sqrt(k/m) and the period is 2 pi / omega. The teaching values are k = 1e6 N/m and m = 1000 kg, so omega is sqrt(1000) radians per second and the period is about 0.199 s.", "OpenSees ops.eigen returns eigenvalues, which are omega squared, not frequencies. Taking a square root is part of the reading. The solver choice inside eigen is a library default unless the script sets one. The check is the number, not the default's name.", "<pre class=\"eq\">omega = sqrt(k/m), T = 2 pi / omega</pre>"],
    engineering=["The OpenSees model is a unit-length truss with E equal to k, area 1, and mass on the free node. That is a spring. It is not the portal. The portal can be given mass later. This lesson does not pretend a portal frequency was measured.", "A mode shape for one degree of freedom is a single signed number. Plotting it as a building sway would be a fiction."],
    worked=["omega = 31.6228 rad/s. T = 0.1987 s. A static deflection under a 1000 N force is F/k = 1 mm. That static number is not the amplitude of free vibration.", "Course 04's two-spring chain is a different massless static model. Course 03's oscillator is the same kind of single degree of freedom, with its own mass and stiffness. Do not copy those numbers into this oscillator."],
    python='<a href="../exercises/modal.py">modal.py</a> prints omega and the period. sdof_frequency() is the OpenSees check.',
    experiment='<a href="../labs/modal.html">The modal laboratory</a> recomputes the period as you change the mass.',
    practice=["Compute omega by hand.", "Say what ops.eigen stores, squared or not.", "Separate this oscillator from the portal."],
    verification=check("period_s", "Period of the 1000 kg, 1e6 N/m oscillator, in seconds.", "1e-9", "4") + choice("square", "ops.eigen returns 1000 for this oscillator. What is the frequency in rad/s?", [("square", "sqrt(1000), because the value is omega squared.", "Read the manual convention before you label the axis."), ("same", "1000 rad/s.", "That skips the square root."), ("hertz", "1000 Hz.", "Hertz would be omega over 2 pi, and the value is still squared.")]),
    mistakes=["Labelling omega squared as hertz.", "Using a static displacement as an amplitude.", "Assigning the oscillator period to the portal without a mass model."],
    viva=viva("Whether the eigenproblem is the one that was solved.", "Course 04 and the oscillator formula.", "K phi = omega squared M phi. This lesson solves one spring and one mass. The period is about 0.199 s. OpenSees is checked against that when it imports. The portal has no mass in the static lesson.", "T = 2 pi sqrt(m/k).", "A picture of a swaying building with this period written on it.", "What would a second mass and a second spring add?", "A second mode. This script does not build that system."),
    research="Modal building models need a mass distribution and a participation check. This oscillator is the seed of that idea, not the building.",
    summary="Frequencies come from K and M. Take the square root of an eigenvalue that is omega squared. Keep the oscillator and the portal apart.",
    next="Lesson 17 integrates a teaching pulse and refuses to call it an earthquake record.",
)

add(
    stand="Time integration advances an equation of motion. The pulse in this lesson was written for the lesson.",
    objectives=["Write the equation of motion for a base acceleration.", "Apply Newmark average acceleration to the undamped oscillator.", "Separate a teaching excitation from a recorded ground motion."],
    previous="Lesson 16 and the Course 03 time-stepping habit.",
    intuition=["A support that accelerates drags the mass. The relative equation looks like a force of minus mass times the ground acceleration. Uniform excitation means every support sees that same acceleration, which is the usual first model and a poor model of a long bridge.", "Damping removes energy. Zero damping is a choice. It makes the free vibration continue. It is not a measured damping ratio of a building."],
    technical=["m u_double_dot + c u_dot + k u = F(t), or minus m a_g(t) for uniform base acceleration. Newmark with gamma = 1/2 and beta = 1/4 is the average-acceleration method. It is unconditionally stable for a linear oscillator and still has period error.", "The step-force check uses F = 1000 N, rest initial conditions, and no damping. The exact solution is (F/k) (1 - cos omega t). At half a period the exact displacement is 2 mm. Twenty Newmark steps land very near that value. The time step is T/40 of a full period, which is T/20 of the half-period window.", "The teaching pulse is a half-sine of amplitude 0.5 m/s squared and duration 0.2 s, then zero. It is not a recorded accelerogram, not a code spectrum, and not a validation of a seismic design.", "<pre class=\"eq\">u(t) = (F/k) (1 - cos omega t)</pre>"],
    engineering=["Time-step selection: the Newmark error on this smooth force falls as the step is refined. The laboratory compares T/20 against a coarser step. A step that is long next to the pulse duration aliases the pulse.", "Drift in a frame would be a relative displacement between floors. This lesson extracts the oscillator displacement. It does not extract a storey drift from a building model. No code check is made."],
    worked=["Exact half-period displacement: 0.002 m. The shared Newmark history ends within a fraction of a micrometre of that value at the step size in the snapshot. That gap is the integration error, and it is printed rather than zeroed.", "A small elastic OpenSees oscillator can run the same Newmark step and the same pulse. A nonlinear frame under the pulse is not part of the checked script. Adding one would be a new model and would need its own convergence record."],
    python='<a href="../exercises/transient.py">transient.py</a> prints the exact half-period displacement and the Newmark value. sdof_step() and sdof_pulse() are the OpenSees runs.',
    experiment='<a href="../labs/modal.html">The modal and transient laboratory</a> draws the Newmark history against the exact step response.',
    practice=["Derive the 2 mm half-period result.", "State gamma and beta.", "Write the sentence that says what the half-sine is not."],
    verification=check("exact_half_m", "Exact displacement at half a period under the 1000 N step, in metres.", "1e-12", "4") + choice("record", "The half-sine acceleration is used in UniformExcitation. What is it?", [("record", "A teaching pulse defined in this course.", "It was not read from a strong-motion database."), ("peer", "A recorded earthquake.", "No record file is in the data folder."), ("code", "A code design spectrum.", "No spectrum and no code clause were applied.")]),
    mistakes=["Calling the pulse El Centro, or any named record.", "Claiming code compliance from one oscillator.", "Using a time step longer than the pulse and trusting the peak."],
    viva=viva("Whether the excitation and the integrator are named honestly.", "The exact step solution and Newmark's parameters.", "The equation is integrated with average acceleration. The step force has an exact 2 mm peak relative to the static line at half a period. The half-sine is a teaching acceleration. Damping is zero in that check. No code and no experiment are involved.", "u = (F/k) (1 - cos omega t).", "A building drift labelled as seismic performance.", "What does beta = 1/4 give you on a linear oscillator?", "Unconditional stability and a period error that shrinks as the step shrinks. It does not remove modelling error."),
    research="Seismic research uses recorded motions, damping models, and experimental checks. Pathway 07 on the Academy homepage stays planned. This lesson does not open it.",
    summary="Integrate an equation you wrote, on an excitation you wrote. The 2 mm check is the step force. The half-sine is not a ground-motion record.",
    next="Lesson 18 asks for two separate models, each verified on its own theory.",
)

add(
    stand="Two models, two theories, two checks. Neither one is asked to impersonate the other.",
    objectives=["State an engineering question for a continuum model and for a frame model.", "Leave a script that another person can run.", "List the limitations in the same place as the numbers."],
    previous="The whole course, especially Lessons 06, 08, 13, and 16.",
    intuition=["An integrated project is not a larger mesh of the same confusion. It is two small models whose questions are clear. Part A is a CalculiX continuum patch, because CPS3 was checked against a uniform stress. Part B is an OpenSees or teaching Euler frame, because that element matches the beam theory.", "Forcing both programs to solve one shell would mix a continuum element and a frame element and then invite a false decimal comparison."],
    technical=["Part A question: does the plane-stress patch recover 80 MPa and the axial extension of the bar? Geometry, thickness, modulus, supports, and the split 20 kN loads are in patch_cps3.inp. The governing statement is plane stress linear elasticity.", "Part B question: what is the portal drift, and do the base shears balance 10 kN? The governing statement is Euler-Bernoulli frame theory with small displacements. Modal work, if added, is the separate oscillator, not a mode of the portal, unless mass is added and the eigenproblem is actually solved.", "<pre class=\"eq\">Part A: sigma = P/A; Part B: sum of horizontal reactions + H = 0</pre>"],
    engineering=["Each part needs the question, the idealisation, the equations, the geometry, the mesh or the members, the material, the supports, the loads, the solver settings, the results, the verification, the limitations, and the script path. project/README.md is that list.", "Limitations: no shell design, no geometric collapse, no recorded ground motion, no code check, no experiment. Verification is agreement with a closed form or with equilibrium. Validation against a laboratory specimen is not claimed."],
    worked=["Part A analytical stress is 80 MPa. Part B base shear on the frame is -10 kN and the teaching drift is the snapshot value. A solver result is added only by running the script. The project runner prints a clear absence message when ccx or OpenSeesPy is missing.", "Hand checks for the bar, the truss, the beam, the Euler load, and the oscillator sit in solutions/hand_checks.py. They do not depend on either solver."],
    python='<a href="../project/run_project.py">run_project.py</a> runs the educational checks and the solvers when they exist. Read <a href="../project/README.md">the project brief</a>.',
    experiment='<a href="../labs/fields.html">The field laboratory</a> and <a href="../labs/builder.html">the builder</a> are the browser views of the two parts. They remain educational calculations.',
    practice=["Write the Part A question in one sentence.", "Write the Part B equilibrium check.", "List three things the project does not establish."],
    verification=check("bar_stress_pa", "Part A analytical stress, in pascals.", "1", "4") + choice("same", "Why are the patch and the portal not one comparison table?", [("same", "A plane-stress continuum and an Euler frame are different idealisations.", "Decimals from different theories are not a verification."), ("mesh", "The portal mesh is coarser.", "The portal is not a mesh of the patch."), ("unit", "The units differ.", "Both can be stated in newtons and metres. The theories still differ.")]),
    mistakes=["One table with a shell displacement and a frame drift and no theory column.", "A project report that omits the scripts.", "A claim of seismic validation."],
    viva=viva("Whether the two parts stay in their own theories.", "The whole course.", "Part A is the CPS3 patch against 80 MPa. Part B is the Euler portal against equilibrium and, when executed, elasticBeamColumn. The oscillator is a third, smaller check if it is run. None of these is a shell design or a code check.", "Each part names its equation before its number.", "A single picture titled simulation.", "What would you have to add before the word validation is fair?", "A measurement on a physical specimen, and a statement of what was and was not matched. This project does not have that measurement."),
    research="Reproducibility is the script, the input, the version, and the tolerance. The checklist in the course folder is the list. <a href=\"../applications.html\">The applications page</a> separates these classroom models from the Academy research studies.",
    summary="Submit two models that do not pretend to be each other. Verify each one. Write down what remains unchecked.",
    next="Use the question bank and the oral page. The mark button is not the assessment of this project.",
)


def main():
    if len(BODIES) != len(TITLES):
        raise SystemExit(f"{len(BODIES)} bodies for {len(TITLES)} titles")
    LESSON_DIR.mkdir(parents=True, exist_ok=True)
    for index, ((number, filename, title), body) in enumerate(zip(TITLES, BODIES)):
        next_file = TITLES[index + 1][1] if index + 1 < len(TITLES) else ""
        html = page(number, filename, title, body.pop("stand"), lesson(number, body), next_file)
        if "\u2014" in html or "\u2013" in html:
            raise SystemExit(f"dash in {filename}")
        (LESSON_DIR / filename).write_text(html, encoding="utf-8")
        print(filename)


if __name__ == "__main__":
    main()
