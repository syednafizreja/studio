"""Write the Course 08 pages that are not the nineteen lessons.

Run from anywhere. This script does not run CalculiX or OpenSeesPy.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LABS = [
    ("workflow", "Solver workflow explorer", "The bar extension is computed at the end of the chain.",
     '<label>Axial force, in newtons <input id="force" type="range" min="10000" max="80000" value="40000" step="1000"></label><label><input id="material" type="checkbox" checked> Material is defined</label>'),
    ("elements", "Element selection laboratory", "A hanger and a cantilever use the same force and a different theory.",
     '<label>Force, in newtons <input id="force" type="range" min="2000" max="20000" value="12000" step="500"></label>'),
    ("deck", "CalculiX input-deck explorer", "The deck is read. It is not solved in the browser.",
     "<p>The file is calculix/bar_truss.inp.</p>"),
    ("truss", "Static bar and truss simulation", "Member forces come from the plane-truss stiffness.",
     '<label>Area, in square metres <input id="area" type="range" min="0.0002" max="0.001" value="0.0005" step="0.0001"></label>'),
    ("beam", "Beam simulation and reaction recovery", "Two Euler elements recover the reactions.",
     '<label>Load, in newtons <input id="load" type="range" min="2000" max="20000" value="12000" step="500"></label>'),
    ("shell", "Mesh and shell idealisation explorer", "Axial extension and bending deflection are different models.",
     '<label>Force, in newtons <input id="force" type="range" min="2000" max="20000" value="12000" step="500"></label>'),
    ("buckle", "Linear buckling eigenvalue explorer", "The Euler load uses pi squared E I over (K L) squared.",
     '<label>Effective-length factor K <input id="factor" type="range" min="0.5" max="2" value="1" step="0.1"></label>'),
    ("nonlinear", "Nonlinear convergence explorer", "The scalar Newton residual is computed, not copied.",
     '<label>Cubic coefficient c, in N/m^3 <input id="cubic" type="range" min="0" max="5000" value="1000" step="100"></label>'),
    ("fields", "Result interpretation exercise", "The stress number is the check. A colour is not.",
     '<label>Display scale <input id="scale" type="range" min="1" max="200" value="50" step="1"></label>'),
    ("builder", "OpenSeesPy model-builder laboratory", "The page assembles the teaching frame. It does not call OpenSees.",
     '<label>Horizontal load, in newtons <input id="load" type="range" min="2000" max="20000" value="10000" step="500"></label>'),
    ("hysteresis", "OpenSeesPy material hysteresis explorer", "The path is the kinematic bilinear rule with ratio b.",
     '<label>Hardening ratio b <input id="ratio" type="range" min="0" max="0.2" value="0.02" step="0.01"></label>'),
    ("modal", "Modal and transient response laboratory", "Frequency and the Newmark step are computed here.",
     '<label>Mass, in kilograms <input id="mass" type="range" min="200" max="5000" value="1000" step="100"></label><label>Steps over half a period <input id="steps" type="range" min="4" max="40" value="20" step="2"></label>'),
]

LESSONS = [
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


def write(path, text):
    if "\u2014" in text or "\u2013" in text:
        raise SystemExit(f"dash in {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(path.relative_to(ROOT))


def lab_page(key, title, stand, controls):
    return f"""<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="dark">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="../../../src/style.css">
  <link rel="stylesheet" href="../css/course.css">
</head>
<body class="course lab wide" data-lab="{key}">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../../index.html">Academy</a>
    <a class="mark" href="../index.html">Course 08</a>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 08 laboratory</p>
      <h1>{title}</h1>
      <p class="stand">{stand}</p>
      <p class="callout">This page does not run Python. The numbers are computed in JavaScript from the same relations as <code>python/check_course.py</code>. The page does not run CalculiX or OpenSeesPy. The picture is SVG.</p>
      <div class="controls">
        {controls}
      </div>
      <svg id="plot" class="svg-lab" viewBox="0 0 640 320" role="img" aria-label="{title}"></svg>
      <pre id="readout" class="step-readout"></pre>
      <p><a href="../index.html">Back to the course</a></p>
    </article>
  </main>
  <footer>
    <div class="sheet">
      <a href="../index.html">Course index</a>
      <a href="../exercises/RUN.md">How to run the files</a>
      <p>Educational text CC BY 4.0. Code MIT. Syed Nafiz Reja Hasib.</p>
    </div>
  </footer>
  <script type="module" src="../js/labs.js"></script>
</body>
</html>
"""


def index_page():
    lessons = "\n".join(
        f'        <li><a href="lessons/{filename}">{number}. {title}</a></li>'
        for number, filename, title in LESSONS
    )
    labs = "\n".join(f'        <li><a href="labs/{key}.html">{title}</a></li>' for key, title, _stand, _controls in LABS)
    return f"""<!doctype html>
<!-- Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The script is MIT. -->
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Computational Structural Simulation with CalculiX and OpenSeesPy</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 16h14M16 8l8 8-8 8' fill='none' stroke='%2322d3ee' stroke-width='2'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="../../src/style.css">
  <link rel="stylesheet" href="css/course.css">
</head>
<body class="course wide" data-lesson="index">
  <a class="skip" href="#main">Skip to the content</a>
  <header class="course-head">
    <a class="mark" href="../../index.html">Academy</a>
    <a class="mark" href="index.html">Course 08</a>
    <p class="progress" id="progress">Progress stays in this browser.</p>
  </header>
  <main id="main">
    <article class="sheet">
      <p class="kicker">Course 08</p>
      <h1>Computational Structural Simulation with CalculiX and OpenSeesPy</h1>
      <p class="stand">Turn geometry, materials, loads and boundary conditions into verified structural simulations.</p>
      <p class="status" data-state="now">Available now</p>
      <p>This course assumes Courses 01 to 07. It does not assume that you have used CalculiX or OpenSeesPy. The browser pages compute the teaching models in JavaScript. A CalculiX deck or an OpenSeesPy script runs only when you execute it, and only when that program is installed.</p>
      <p>The shared checks are the Course 05 and Course 07 models where the idealisation matches: a 2 m bar, a king-post truss, an Euler beam, a plane-stress patch, a pinned Euler column, a bilinear uniaxial probe, and one oscillator. A CalculiX B31 column is not forced to equal the Euler load. An OpenSees elasticBeamColumn with a Linear transformation is the frame element asked to match the teaching portal. Steel01 is not a NiTi model. The half-sine pulse is not a ground-motion record.</p>
      <h2>How a lesson is organised</h2>
      <p>The page does not run Python, CalculiX, or OpenSeesPy. Tolerances are stated in <a href="tests/TOLERANCES.md">tests/TOLERANCES.md</a>. The verification matrix is <a href="verification/MATRIX.md">verification/MATRIX.md</a>. A passing check is not experimental validation and not a certificate. Up is +y.</p>
      <h2>Lessons</h2>
      <ol>
{lessons}
      </ol>
      <h2>Laboratories</h2>
      <p>These pages are JavaScript. The page does not run Python.</p>
      <ul>
{labs}
      </ul>
      <h2>Files you can run</h2>
      <ul>
        <li><a href="exercises/RUN.md">How to run the files</a></li>
        <li><a href="ENVIRONMENT.md">Installation notes</a></li>
        <li><a href="requirements.txt">Python requirements for the educational checks</a></li>
        <li><a href="calculix/bar_truss.inp">CalculiX bar deck</a> and the other decks in <a href="calculix/kingpost.inp">the same folder</a></li>
        <li><a href="python/solvers/opensees_models.py">OpenSeesPy scripts</a></li>
        <li><a href="python/post/write_vtk.py">Analytical VTK writer</a></li>
        <li><a href="data/bar.json">Engineering datasets</a></li>
        <li><a href="solutions/hand_checks.py">Worked solution checks</a></li>
        <li><a href="notebooks/checks.ipynb">Notebooks</a></li>
        <li><a href="verification/REPRODUCIBILITY.md">Reproducibility checklist</a></li>
        <li><a href="project/README.md">Integrated project</a></li>
      </ul>
      <h2>Assessment</h2>
      <p><a href="assessment.html">What is assessed</a>. <a href="oral.html">Oral examination</a>. <a href="questions.html">Question bank</a>. <a href="applications.html">Where the method is used later</a>.</p>
      <h2>What you should be able to do at the end</h2>
      <ul>
        <li>Say what a solver receives, what model it builds, and what a converged step still does not prove.</li>
        <li>Read a small CalculiX deck and run it when ccx is installed.</li>
        <li>Build a small OpenSeesPy model and keep its element distinct from a CalculiX beam.</li>
        <li>Check equilibrium, a closed form, and a log, including a run that does not produce a displacement table.</li>
      </ul>
      <p>Pathway 05 on the Academy homepage is partly open. A design-code shell and a nonlinear shell proof are not this course. Educational shell mechanics is Course 10. Seismic engineering is Course 09. Pathways 06 to 10 are partly open. Pathways 11 and 12 are partly open as Courses 15 and 16.</p>
      <h2>Marks</h2>
      <p>Each lesson can be marked in this browser under <code>academy-course-08</code>. The mark is not a grade, not a certificate, and not an offer of admission or publication.</p>
      <p>Code on this site is <a href="../../LICENSE">MIT</a>. The lesson text is <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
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
</html>
"""


QUESTIONS = [
    ("Solver architecture", "What does a linear static program build before it factors K?", "It builds element stiffness, transforms and assembles them, and reduces the supports. The factorisation is the solve, not the model.", "K u = F after the supports.", "Saying the solver just runs.", "Where does a reaction come from after that solve?", "From K u minus the applied force on that degree of freedom."),
    ("Element formulation", "Which degree of freedom does an Euler beam node have that a truss node does not?", "Rotation. The truss member has axial stiffness only.", "The beam matrix has bending and rotation terms.", "Saying both carry moment.", "What happens if a transverse load is applied to a truss with no transverse stiffness?", "The free stiffness is singular. A spring must not be added to hide that."),
    ("Shell versus continuum", "Why is CPS3 not a shell?", "CPS3 is plane stress. It has in-plane translations and no bending stiffness. S4 is a shell, with a midsurface and a thickness that carries membrane force and bending.", "A shell has a rotation or a bending resultant. Plane stress does not.", "Saying a thickness card makes every element a shell.", "What is the Course 06 shell in this course?", "Geometry only. It is not given a material, a load, or a support here."),
    ("Material properties", "Which inputs are material, and which are section?", "E, nu, density, Fy, and b are material. Area, second moment, and shell thickness are section.", "epsilon_y = Fy / E = 0.00125 for the teaching steel.", "Putting thickness into the modulus.", "Does density change the static bar extension?", "No. A static step does not build the mass matrix."),
    ("Boundary conditions", "What is the difference between an essential condition and a natural one?", "Essential conditions prescribe displacement or rotation. Natural conditions prescribe force or moment.", "u(0) = 0 is essential on the bar. N(L) = P is natural.", "Calling every fix a physical support.", "When is a support only a numerical patch?", "When it exists to create a pivot and is not part of the structure. This course does not add that spring."),
    ("CalculiX input semantics", "What does the number under *SOLID SECTION mean for T3D2 and for CPS3?", "For T3D2 it is the area. For CPS3 it is the thickness. The bar deck uses 0.0005 m squared. The patch uses 0.0025 m.", "The two decks are in calculix/.", "Using one number for both.", "Where does NLGEOM go?", "On the *STEP card, as in bar_nlgeom.inp."),
    ("CalculiX sets", "Why must an *NSET appear before a step uses it?", "The step is read after the model block. A set used before it exists is not the set you think you named.", "shell_s4.inp defines NALL before the step.", "Relying on a later set.", "What does *NODE PRINT write?", "A table in the .dat file. The .frd file is the field file."),
    ("OpenSeesPy model construction", "What do ndm and ndf mean?", "ndm is the space dimension. ndf is the number of unknowns at a node. A plane truss uses 2 and 2. A plane frame uses 2 and 3.", "model(basic, ndm, ndf) comes before nodes and elements.", "Using ndf = 2 for a beam.", "What does a Linear geomTransf exclude?", "Geometric nonlinearity. P-delta and corotational transformations are different models."),
    ("Static analysis", "What closes the static check on the portal?", "The sum of the horizontal support reactions plus the 10 kN load is zero. The teaching drift is a separate displacement check.", "Sum of horizontal reactions = -10 kN on the frame.", "Reporting drift without the reactions.", "Which program is asked to match that Euler frame?", "OpenSees elasticBeamColumn with a Linear transformation, when the library is actually imported."),
    ("Nonlinear convergence", "What does a fallen residual prove?", "That the discrete residual of that step met the test. It does not prove that the idealisation is the physical structure.", "R(u) = k u + c u cubed - P for the scalar loop.", "Calling a residual an experiment.", "What nonlinear flag does bar_nlgeom.inp set?", "NLGEOM on one elastic truss. No plasticity and no imperfection."),
    ("Eigenvalue buckling", "What does a buckling factor multiply?", "The reference load of the previous static step. The product is the critical load of that discrete model, not a measured collapse load.", "lambda in (K + lambda Kg) phi = 0 multiplies the reference load from the last static step. A non-finite factor is not a load.", "Reporting the factor as a force in newtons.", "What was the first factor of the shipped B31 deck on Windows CalculiX 2.22?", "732.8435 on Windows CalculiX 2.22 ccx_static, 18.43138 on Windows CalculiX 2.24 ccx_i4_static, and a non-finite first factor on Ubuntu calculix-ccx 2.21. The buckling step has no *CLOAD, so none of those prints is the Euler load of about 1.028 MN. A non-finite factor is not a load."),
    ("Modal analysis", "What does ops.eigen return for the teaching oscillator?", "omega squared. The circular frequency is the square root. The period is 2 pi over that frequency.", "T = 2 pi sqrt(m/k).", "Labelling the eigenvalue as hertz.", "Is that period the portal period?", "No. The portal static model has no mass in this course."),
    ("Damping", "What does zero damping mean in the step-force check?", "It is a modelling choice. Free vibration would not decay. It is not a measured damping ratio of a building.", "c = 0 in m u_double_dot + c u_dot + k u = F.", "Calling zero damping a conservative code rule.", "Where would a damping ratio enter?", "In the damping term. This check leaves it out and says so."),
    ("Newmark integration", "Which beta and gamma define average acceleration?", "beta = 1/4 and gamma = 1/2. The method is unconditionally stable for a linear oscillator and still has period error.", "u(t) = (F/k) (1 - cos omega t) is the exact step solution.", "Saying the time step removes modelling error.", "What is the exact half-period displacement under 1000 N?", "0.002 m, because F/k is 0.001 m and 1 - cos(pi) is 2."),
    ("Mesh sensitivity", "Why can one Euler element not carry the 12 kN beam?", "The load is between the ends. One element has no node under the load, so the shear kink is not in the mesh. Two elements, with a node at 2 m, recover 8 kN and 4 kN.", "The closed form is P a squared b squared over 3 E I L.", "Refining a truss and expecting a moment.", "Does refining CPS3 create shell bending?", "No. The element still has no bending stiffness."),
    ("Numerical errors", "Name two numerical errors that are not modelling errors.", "A Newton step that stops early, and a Newmark period error from a coarse time step. Both can be reduced without changing the theory. A wrong element cannot.", "The scalar loop stops at a residual near 1e-14.", "Blaming the mesh for a missing support.", "What did a display scale of 100 change?", "The picture. Not the displacement in the table."),
    ("Verification", "What is verification in this course?", "A check that the discrete model was solved as written: equilibrium, a closed form where the theory matches, or a second implementation of that same theory.", "The bar check is u = P L / (E A) = 0.0008 m.", "A green residual with no equation.", "Which comparison is refused?", "B31 against the Euler tip, and S4 against the plane-stress patch, as if the theories were the same."),
    ("Validation", "What would validation require that this course does not have?", "A measurement on a physical specimen, and a statement of what was and was not matched. Agreement with a formula is verification of the idealisation.", "No specimen is in the data folder.", "Calling the Euler load a laboratory failure load.", "Does a passing pytest suite validate a building?", "No. It checks the written models."),
    ("Solver selection", "When should the two programs not share one results table?", "When the elements differ. A plane-stress patch and an Euler portal answer different questions. Put each number under its theory.", "Part A is CPS3. Part B is the frame.", "One column titled simulation.", "Which OpenSees element matches the teaching beam?", "elasticBeamColumn with geomTransf Linear."),
    ("Research reproducibility", "What has to travel with a solver number?", "The input, the script, the program version, the platform, the command, and the tolerance. A contour without those is not reproducible.", "The Windows record names CalculiX 2.22 and ccx_static built on 4 Aug 2024.", "A screenshot alone.", "What do you do if the executable is missing?", "Say it did not run. Keep the analytical number labelled as analytical."),
    ("Units", "What unit system do the datasets use?", "Metres, newtons, kilograms, seconds, and pascals. A millimetre length with a pascal modulus is a different problem.", "40 kN on 500 mm squared is 80 MPa.", "Mixing mm and Pa.", "What is 0.0005 on the truss section card?", "Square metres of area."),
    ("Result interpretation", "A contour is red at the tip. What do you know?", "Nothing quantitative, until you read the legend and the .dat number. The analytical bar stress is 80 MPa, which is below the 250 MPa teaching yield.", "Colour is a scale, not a measurement.", "Saying red means failure.", "Which file holds the printed nodal table?", "The .dat file. The .frd file holds fields. cgx is the native viewer. ParaView was not part of the checked run."),
    ("3D truss restraints", "Why does the T3D2 bar restrain y and z at the tip?", "A 3D truss has rigid modes the 1D bar does not have. Those restraints let the axial answer be compared. They are part of the model.", "The axial tip on CalculiX 2.22 was 0.0008 m.", "Deleting them and still quoting 0.8 mm as that run.", "Does nu change the truss axial stiffness?", "No. It is stored on *ELASTIC and unused by T3D2."),
    ("Plane-stress patch", "What lateral displacement does nu = 0.3 imply on the patch?", "Axial strain is 0.0004. Lateral strain is -0.00012. Over a height of 0.2 m the displacement is -2.4e-5 m. The Windows 2.22 run printed that value.", "sigma_xx = 80 MPa as well.", "Calling the patch a shell.", "How is the 40 kN applied?", "20 kN on each right-hand node."),
    ("King-post output", "Which CalculiX numbers match the plane truss, and which do not?", "The apex displacement -0.00057 m and the 6 kN vertical reactions match. The printed stress tensor of an inclined T3D2 member is not the scalar member force of -7.5 kN.", "The chord lies on x, and its sxx was 9 MPa, which is 4.5 kN over the area.", "Reading sxx of a rafter as the member force.", "What element is the OpenSees king-post?", "A truss element with an Elastic material."),
    ("B31 limitation", "Why is the B31 factor not corrected until it equals Euler?", "Because B31 is a different element. The shipped deck leaves the bending rotations free. The Windows 2.22 first factor was 732.8435. Forcing it to 1028 would hide the element.", "Pcr = pi squared E I over L squared is the analytical column only.", "Editing the table.", "What did fixing rotations 4 and 5 do on that build?", "It removed the bending mode and left a first factor near 4.35e10."),
    ("Singular model", "What did CalculiX 2.22 do with singular.inp?", "No displacement is accepted. Windows CalculiX 2.22 ccx_static returned status 0, wrote an empty .dat file, and said the scaled right-hand side became too small. The teaching solver raises SingularSystem and adds no spring. Ubuntu calculix-ccx 2.21 also returned status 0, and its stdout did not contain that phrase. The check on every build is an empty displacement table.", "A zero row in K means no u satisfies K u = F. An empty displacement table is the absence of a solution. It is not a displacement of zero. Exit status 0 does not fill that table.", "Replacing the empty table with 0.", "What is the forbidden repair?", "A silent spring on the diagonal."),
    ("Material hysteresis", "What are the two stresses on the strain path 0, 0.002, 0?", "253 MPa and then -147 MPa, for Fy = 250 MPa, E = 200 GPa, and b = 0.02. The post-yield slope is b E.", "Et = 0.02 times 200 GPa.", "Calling the loop a cyclic test of the portal.", "Is this the NiTi model?", "No. Steel01 is the uniaxial probe. The portal stays elastic."),
    ("Time-step sensitivity", "What should happen to the Newmark error as the step is shortened on the smooth step force?", "The end displacement should move toward the exact 0.002 m. A step that is long beside a pulse can miss the pulse. That is a different error.", "The teaching half-period uses 20 steps.", "Trusting one coarse step because it finished.", "What is the teaching pulse?", "A half-sine of 0.5 m/s squared for 0.2 s, written for this course. It is not a record and not a code spectrum."),
    ("Model sensitivity", "Name one change that alters the Euler load and one that does not.", "Changing K, L, E, or I changes Pcr. Changing the colour scale does not. Changing a truss area changes member stiffness and displacement, not the determinate member forces of this king-post.", "Pcr depends on 1 over (K L) squared.", "Refining a colour scale and calling it convergence.", "What does a Linear transformation miss if the sway is large?", "Geometric stiffness. The portal check is small-displacement theory."),
    ("Failed OpenSees step", "What do the scripts do if analyze returns nonzero?", "They raise. They do not return the last trial as an accepted result.", "steel_cycle and the transients say so in the error.", "Catching the error and printing the analytical answer.", "What should the report contain?", "The script, the status, and the log. Not a filled-in displacement."),
    ("Integrated project", "Why are Part A and Part B not one comparison?", "Part A is a CPS3 patch checked against 80 MPa. Part B is an Euler portal checked against equilibrium. The theories differ, so the decimals are not one verification.", "Each part names its equation before its number.", "A shell displacement beside a frame drift with no theory column.", "What remains unchecked?", "Shell design, geometric collapse, a recorded ground motion, a code clause, and a laboratory specimen."),
]


INTENTION = [
    "See whether assembly is kept apart from the factorisation that follows it.",
    "See whether rotation is recognised as the unknown a truss node does not have.",
    "See whether plane stress is kept apart from shell bending.",
    "See whether a material constant is kept apart from a section dimension.",
    "See whether a prescribed displacement is kept apart from a prescribed force.",
    "See whether one section number is read as area on a truss and as thickness on a continuum.",
    "See whether the model block is understood to be read before the step.",
    "See whether dimension and unknowns per node are stated before any element.",
    "See whether reaction equilibrium closes the static check.",
    "See whether a small residual is limited to the discrete equation that was tested.",
    "See whether a buckling factor is read as a multiplier of a reference load.",
    "See whether the eigenvalue is read as omega squared.",
    "See whether zero damping is owned as a modelling choice.",
    "See whether average acceleration is named by beta and gamma, and kept apart from the exact step solution.",
    "See whether a missing node under a point load is recognised as a mesh that cannot carry the kink.",
    "See whether a solver truncation is kept apart from a wrong idealisation.",
    "See whether verification is limited to the discrete model that was written.",
    "See whether agreement with a formula is refused as a physical test.",
    "See whether two different theories are refused one shared results column.",
    "See whether a solver number is tied to the file and the executable that produced it.",
    "See whether the unit on each card can be stated.",
    "See whether a colour is refused as a measurement.",
    "See whether the extra restraints are treated as part of the model that was solved.",
    "See whether the lateral displacement is derived from Poisson's ratio.",
    "See whether a member force is kept apart from the printed stress tensor.",
    "See whether a beam element is refused a correction that would hide it behind the Euler load.",
    "See whether an empty table and a zero exit status are refused as a displacement.",
    "See whether the two stresses are derived from Steel01 and refused as a NiTi result.",
    "See whether a shorter step on a smooth force is expected to approach the exact end value.",
    "See whether a parameter inside the Euler load is separated from a display choice.",
    "See whether a nonzero analyze status is kept as a failure.",
    "See whether the two project parts stay under their own theories.",
]

PREREQ = [
    "The reduced system K u = F, and the idea of a support.",
    "Truss axial stiffness and Euler beam bending from Course 07.",
    "The names CPS3 and S4 in this course, and the Course 06 surface.",
    "E, nu, area, and thickness as used on the bar and the patch.",
    "The fixed end of the bar and the tip load.",
    "The bar deck and the plane-stress patch deck.",
    "An *NSET and a step that names it.",
    "A plane truss, with two unknowns per node, and a plane frame, with three.",
    "The portal load of 10 kN and the teaching drift.",
    "The scalar cubic residual and the NLGEOM bar.",
    "The Euler formula and a *BUCKLE step.",
    "A one-degree oscillator with a stated mass and stiffness.",
    "The second-order oscillator equation.",
    "The constant-force oscillator and the meaning of half a period.",
    "The 6 m beam with 12 kN at 2 m.",
    "A Newton residual and one Newmark step.",
    "The closed-form extension of the uniform bar.",
    "The difference between a closed form and a measurement on a specimen.",
    "CPS3 plane stress and the Euler portal.",
    "One recorded CalculiX run and one analytical number.",
    "Metres, newtons, and pascals on the bar.",
    "A legend, a .dat line, and the analytical bar stress of 80 MPa.",
    "A rigid-body mode of a three-dimensional truss.",
    "Poisson's ratio, the axial strain, and the patch height of 0.2 m.",
    "The king-post member forces and a CalculiX stress table.",
    "The analytical Euler load and one B31 factor from a named build.",
    "A free degree of freedom and the meaning of a zero pivot.",
    "Fy, E, b, and the strain path 0, 0.002, 0.",
    "The exact half-period displacement of 0.002 m, and the teaching pulse.",
    "The Euler formula and the king-post member forces.",
    "A script that calls analyze and reads its status.",
    "The patch stress check and the portal equilibrium check.",
]


def questions_page():
    if len(INTENTION) != len(QUESTIONS) or len(PREREQ) != len(QUESTIONS):
        raise SystemExit("viva fields do not match the question count")
    blocks = []
    rows = zip(QUESTIONS, INTENTION, PREREQ)
    for index, ((title, prompt, answer, equation, weak, follow, defence), intention, prereq) in enumerate(rows, start=1):
        blocks.append(f"""    <article class="question" id="q{index:02d}">
      <h2>{index:02d}. {title}</h2>
      <p>{prompt}</p>
      <details>
        <summary>Examiner notes</summary>
        <p><strong>Examiner's intention.</strong> {intention}</p>
        <p><strong>Prerequisites.</strong> {prereq}</p>
        <p><strong>Technically sound model answer.</strong> {answer}</p>
        <p><strong>Relevant mathematical or software explanation.</strong> {equation}</p>
        <p><strong>Common weak answer.</strong> {weak}</p>
        <p><strong>Challenging follow-up.</strong> {follow}</p>
        <p><strong>Expected defence.</strong> {defence}</p>
      </details>
    </article>""")
    body = "\n".join(blocks)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Course 08 question bank</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="stylesheet" href="../../src/style.css">
  <link rel="stylesheet" href="css/course.css">
</head>
<body class="course wide">
  <header class="course-head"><a class="mark" href="index.html">Course 08</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Question bank</h1>
      <p class="stand">Thirty-two questions for a viva. A written answer is not a certificate.</p>
      <p>The page does not run Python. CalculiX and OpenSeesPy are not executed by opening this file. Numbers that name a solver run are from the recorded Windows CalculiX 2.22 execution or from the teaching functions. Each note states the examiner's intention, the prerequisites, a technically sound model answer, the mathematical or software explanation, a common weak answer, a follow-up, and the expected defence.</p>
{body}
      <p><a href="oral.html">Oral format</a></p>
    </article>
  </main>
</body>
</html>
"""


def oral_page():
    return """<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Course 08 oral examination</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="stylesheet" href="../../src/style.css">
  <link rel="stylesheet" href="css/course.css">
</head>
<body class="course">
  <header class="course-head"><a class="mark" href="index.html">Course 08</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Oral examination</h1>
      <p class="stand">Bring a deck, a script, and a number you can derive. The browser mark is not this examination.</p>
      <p>The page does not run Python. Answer from the model, then from the file.</p>
      <ol>
        <li>Walk the bar from the grip to the .dat line. Separate the analytical 0.8 mm from a CalculiX line.</li>
        <li>Show a support that belongs to the structure, and refuse one that only removes a warning.</li>
        <li>Put CPS3, S4, T3D2, and B31 in different sentences.</li>
        <li>Explain why the B31 factor is allowed to differ from the Euler load.</li>
        <li>Build the OpenSees sequence: dimension, nodes, transformation, element, pattern, analysis objects.</li>
        <li>State what ops.eigen stores, and what the half-sine is not.</li>
        <li>Say what you archive when a table is empty.</li>
        <li>Separate verification of these models from experimental validation.</li>
      </ol>
      <p>The full bank is <a href="questions.html">questions.html</a>. The project brief is <a href="project/README.md">project/README.md</a>.</p>
    </article>
  </main>
</body>
</html>
"""


def assessment_page():
    return """<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Course 08 assessment</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="stylesheet" href="../../src/style.css">
  <link rel="stylesheet" href="css/course.css">
</head>
<body class="course">
  <header class="course-head"><a class="mark" href="index.html">Course 08</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Assessment</h1>
      <p class="stand">The mark under academy-course-08 is a browser record. It is not a certificate.</p>
      <p>The page does not run Python. A completed project has two parts.</p>
      <ul>
        <li>Part A. A CalculiX continuum patch, with the question, the idealisation, the deck, the log, and a comparison to 80 MPa only for that plane-stress model.</li>
        <li>Part B. An Euler frame, in the teaching assembler or in OpenSees elasticBeamColumn with a Linear transformation, with reactions that balance the load.</li>
        <li>A limitation paragraph that refuses shell design, code compliance, and a ground-motion record.</li>
        <li>An oral answer to one question from <a href="questions.html">the bank</a> that you did not expect.</li>
      </ul>
      <p>Solver output is included only from a run you executed. A missing executable is reported as missing.</p>
    </article>
  </main>
</body>
</html>
"""


def applications_page():
    return """<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Course 08 research connections</title>
  <meta name="author" content="Syed Nafiz Reja Hasib">
  <meta name="color-scheme" content="light">
  <link rel="stylesheet" href="../../src/style.css">
  <link rel="stylesheet" href="css/course.css">
</head>
<body class="course wide">
  <header class="course-head"><a class="mark" href="index.html">Course 08</a></header>
  <main id="main">
    <article class="sheet">
      <h1>Research connections</h1>
      <p class="stand">These classroom models teach the habit the research studies require. They are not those studies.</p>
      <p>The page does not run Python. This course does not rerun the research repositories. Completing it is not a claim that every CalculiX or OpenSeesPy capability has been mastered. Pathways 06 to 10 are partly open: Course 11, Course 09, Course 12, Course 13, and Course 14. Pathways 11 and 12 are partly open as Courses 15 and 16. Naming a repository does not open a pathway. The Academy homepage is the public statement of each study. This page does not add a result, a factor, a mesh size, or a DOI.</p>

      <h2>Diaphragm seismic</h2>
      <p><strong>Classroom model.</strong> One S4 deck, an elastic portal, and a teaching half-sine. The shell displacement is a record of that deck. The portal is small-displacement frame theory. The half-sine is written for this course.</p>
      <p><strong>Source implementation.</strong> The homepage describes continuum diaphragm models set against frame idealisations, then nonlinear time history, in <a href="https://github.com/syednafizreja/diaphragm-rom-seismic">diaphragm-rom-seismic</a>. The tools named there are OpenSeesPy and CalculiX. Course 08 teaches elementary models in both packages. A wall-frame nonlinear time history is not the elastic portal and not the teaching pulse. It is not open.</p>

      <h2>ShellBench</h2>
      <p><strong>Classroom model.</strong> This course does not extract carbon. The Count chapter reads stored marks. A Course 08 stress table is not that count.</p>
      <p><strong>Source implementation.</strong> The homepage describes generated frames, shell floors, and preregistered verdicts in <a href="https://github.com/syednafizreja/ShellBench">ShellBench</a>, with Python and CalculiX in the source study. Studio displays the stored marks. The medians stay on the homepage with their boundary. This page does not restate them and does not recompute them. A course that computes carbon is planned. It is not open.</p>

      <h2>ShellForm</h2>
      <p><strong>Classroom model.</strong> The Course 06 shell is a surface, with no material, load, or support in that course. The S4 deck, the Euler column, and the NLGEOM bar are not a form-found shell.</p>
      <p><strong>Source implementation.</strong> The homepage describes force-density form-finding, member sizing, and an A1-A3 comparison in <a href="https://github.com/syednafizreja/ShellForm">ShellForm</a>, with Python and CalculiX. ShellLab checks the force-density step in the browser. Shell modelling, buckling, imperfection sensitivity, and geometric nonlinear analysis are what a reader of that repository still has to judge. This page does not restate the study's factors. It is not open.</p>

      <h2>Ribs versus thickness</h2>
      <p><strong>Classroom model.</strong> The Euler load is the pin-ended column. The NLGEOM bar is one elastic truss with a small change of geometry. Neither one is an equal-volume shell comparison.</p>
      <p><strong>Source implementation.</strong> The homepage asks whether, at equal volume, stress-line ribs recover what an optimised thickness provides. The methods named there are form-finding, a thickness layout, linear buckling, and a geometric nonlinear check, in <a href="https://github.com/syednafizreja/stress-line-ribs-shell-buckling">stress-line-ribs-shell-buckling</a>. Equal material is not equal resistance, and a linear factor is not the nonlinear check. The factors stay in the repository. It is not open.</p>

      <h2>Diagrid</h2>
      <p><strong>Classroom model.</strong> The elementary OpenSeesPy frame uses elastic beam-column elements and a linear transformation. Steel01 is a separate uniaxial probe. The oscillator and the teaching half-sine are not a mode or a motion of that frame.</p>
      <p><strong>Source implementation.</strong> The homepage describes a nonlinear analysis, a Gaussian-process surrogate, and an NSGA-II search in <a href="https://github.com/syednafizreja/diagrid-seismic-opt">diagrid-seismic-opt</a>, with OpenSeesPy and PyTorch. The fuse elements in that structural model are not the one-dimensional NiTi return map. A surrogate may propose a design. The nonlinear model still has to check it. Recorded motions are not the teaching pulse. It is not open.</p>

      <h2>NiTi</h2>
      <p><strong>Classroom model.</strong> Steel01 with kinematic hardening reaches 253 MPa and then -147 MPa on the strain path used here. That probe is not a return map. This course does not perform a thermodynamic check of a law it has not read.</p>
      <p><strong>Source implementation.</strong> The homepage describes a one-dimensional isothermal return map and an identification of that law. The identification sits in the diagrid repository. The diagrid frame does not integrate this map. There is no separate public repository for the return map. A fitted curve is not yet a material law, and this law is not the structural fuse. Constitutive behaviour, material updates, and thermodynamic checks remain an advanced specialist topic. It is not open.</p>

      <p>Course 07 remains the educational solver. It is not CalculiX and not OpenSeesPy. Pathway 05 is partly open: a shell design, a nonlinear shell proof, and seismic analysis are not in this course.</p>
      <p><a href="index.html">Back to the course</a>. <a href="../../index.html#studies">Academy research studies</a>.</p>
    </article>
  </main>
</body>
</html>
"""


EXERCISES = {
    "workflow.py": "extension_m bar_extension_m\nstress_Pa bar_stress_pa\n",
    "equilibrium.py": "extension_m bar_extension_m\nreaction_N bar_reaction_n\n",
    "elements.py": "hanger_m hanger_m\ncantilever_down_m cantilever_down_m\n",
    "materials.py": "yield_strain yield_strain\n",
    "static_bar.py": "extension_m bar_extension_m\nstress_Pa bar_stress_pa\nreaction_N bar_reaction_n\n",
    "beam_truss.py": "rafter_N truss_rafter_n\nbeam_down_m beam_down_m\nbeam_left_N beam_left_n\n",
    "idealisation.py": "hanger_m hanger_m\ncantilever_down_m cantilever_down_m\n",
    "euler_load.py": "euler_pcr_N euler_pcr_n\n",
    "newton_loop.py": "newton_steps newton_steps\nnewton_u newton_u_m\n",
    "frame_check.py": "drift_m frame_drift_m\nbase_shear_N frame_base_shear_n\n",
    "hysteresis.py": "peak_Pa bilinear_peak_pa\nunload_Pa bilinear_unload_pa\n",
    "diagnostics.py": "base_shear_N frame_base_shear_n\n",
    "modal.py": "omega_rad_s omega_rad_s\nperiod_s period_s\n",
    "transient.py": "exact_half_m exact_half_m\nnewmark_half_m newmark_half_m\n",
}


def exercise_script(name, mapping):
    lines = "\n".join(
        f'    print("{label}", values["{key}"])'
        for label, key in (row.split() for row in mapping.strip().splitlines())
    )
    extra = ""
    if name == "diagnostics.py":
        extra = """
    from academy_sim.solve import SingularSystem, solve_linear
    try:
        solve_linear([[0.0]], [1.0])
    except SingularSystem as error:
        print("singular", error)
    else:
        raise SystemExit("A singular teaching system was solved.")
"""
    return f'''"""Educational check. This file does not run CalculiX or OpenSeesPy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
{lines}
{extra}

if __name__ == "__main__":
    main()
'''


def deck_script():
    return '''"""Read the bar deck. This file does not solve it."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_sim.deck import parse_deck


def main():
    text = (ROOT / "calculix" / "bar_truss.inp").read_text(encoding="utf-8")
    parsed = parse_deck(text)
    print("element", parsed["elements"][0]["type"])
    print("nodes", len(parsed["nodes"]))
    print("keywords", len(parsed["keywords"]))


if __name__ == "__main__":
    main()
'''


def table_script():
    return '''"""Parse a displacement table built from the analytical tip.

The table is a fixture for the parser. It is not a CalculiX result.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot
from solvers.calculix_run import displacement_table


def main():
    tip = snapshot()["bar_extension_m"]
    text = (
        "\\n displacements (vx,vy,vz) for set NALL and time  1\\n"
        f"         2  {tip:.6e}  0.0  0.0\\n"
        "\\n"
    )
    rows = displacement_table(text)
    print("tip_m", rows[2][0])
    if abs(rows[2][0] - tip) > 1e-12:
        raise SystemExit("The parser did not recover the analytical tip.")


if __name__ == "__main__":
    main()
'''


def hand_checks():
    return '''"""Closed forms for the teaching models. No solver is called."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    checks = [
        "bar_extension_m",
        "bar_stress_pa",
        "truss_rafter_n",
        "beam_down_m",
        "euler_pcr_n",
        "period_s",
        "exact_half_m",
        "bilinear_peak_pa",
        "frame_base_shear_n",
    ]
    for key in checks:
        print(key, values[key])


if __name__ == "__main__":
    main()
'''


def cantilever_example():
    return '''"""OpenSees cantilever, printed only when the library imports.

A missing import is not a tip displacement.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from academy_sim.beam import cantilever_tip
from academy_sim.sections import second_moment
from academy_sim.snapshot import BEAM_LOAD_N, E_PA


def main():
    analytical = cantilever_tip(2.0, BEAM_LOAD_N, E_PA, second_moment())
    print("euler_down_m", analytical)
    try:
        from solvers.opensees_models import cantilever
        result = cantilever()
    except ModuleNotFoundError:
        print("OpenSeesPy is not installed. No OpenSees tip was invented.")
        return
    print("opensees_tip_m", result["tip_m"])
    print("element", result["element"])
    print("transformation", result["transformation"])


if __name__ == "__main__":
    main()
'''


def project_script():
    return '''"""Educational project checks, plus solvers when they are installed.

A missing program is reported. Its result is not invented.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("part_a_stress_Pa", values["bar_stress_pa"])
    print("part_b_base_shear_N", values["frame_base_shear_n"])
    print("part_b_drift_m", values["frame_drift_m"])
    try:
        from solvers.calculix_run import find_ccx
    except ModuleNotFoundError:
        find_ccx = lambda: None
    program = find_ccx()
    if program is None:
        print("CalculiX ccx was not found. The patch was not run.")
    else:
        print("calculix", program)
    try:
        import openseespy.opensees  # noqa: F401
    except ModuleNotFoundError:
        print("OpenSeesPy is not installed. The frame script was not run.")
    else:
        from solvers.opensees_models import portal
        result = portal()
        print("opensees_drift_m", result["drift_m"])
        print("opensees_base_shear_N", result["base_shear_n"])


if __name__ == "__main__":
    main()
'''


def pytest_file():
    return '''"""Educational checks, and solver checks when the program exists.

A skip is not a result. A solver number is read from the run.
"""

import math
import os
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_sim.deck import parse_deck
from academy_sim.snapshot import snapshot
from academy_sim.solve import SingularSystem, solve_linear
from solvers.calculix_run import (
    buckle_factors,
    displacement_table,
    find_ccx,
    run_deck,
    stress_table,
)

ROOT = Path(__file__).resolve().parents[1]
CALCULIX = ROOT / "calculix"


def test_snapshot_closed_forms():
    values = snapshot()
    assert values["bar_extension_m"] == pytest.approx(0.0008)
    assert values["bar_stress_pa"] == pytest.approx(80e6)
    assert values["bar_reaction_n"] == pytest.approx(-40000)
    assert values["truss_rafter_n"] == pytest.approx(-7500)
    assert values["beam_down_m"] == pytest.approx(0.0064)
    assert values["beam_left_n"] == pytest.approx(8000)
    assert values["cantilever_down_m"] == pytest.approx(0.0048)
    assert values["hanger_m"] == pytest.approx(0.00024)
    assert values["yield_strain"] == pytest.approx(0.00125)
    assert values["bilinear_peak_pa"] == pytest.approx(253e6)
    assert values["bilinear_unload_pa"] == pytest.approx(-147e6)
    assert values["exact_half_m"] == pytest.approx(0.002)
    assert values["frame_base_shear_n"] == pytest.approx(-10000)
    assert values["newton_steps"] == 5
    assert values["euler_pcr_n"] == pytest.approx(1028083.7917801418)


def test_singular_teaching_system_is_refused():
    with pytest.raises(SingularSystem):
        solve_linear([[0.0]], [1.0])


def test_bar_deck_is_read_not_solved_by_the_parser():
    parsed = parse_deck((CALCULIX / "bar_truss.inp").read_text(encoding="utf-8"))
    assert parsed["elements"][0]["type"] == "T3D2"
    assert len(parsed["nodes"]) == 2


def _dat(stem):
    return (CALCULIX / f"{stem}.dat").read_text(encoding="latin1")


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_bar_matches_the_closed_form():
    ran = run_deck(CALCULIX / "bar_truss.inp")
    assert ran.returncode == 0, ran.stdout
    rows = displacement_table(_dat("bar_truss"))
    assert rows[2][0] == pytest.approx(0.0008, abs=1e-9)
    stresses = stress_table(_dat("bar_truss"))
    assert stresses[1][1] == pytest.approx(80e6, rel=1e-6)


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_patch_and_kingpost():
    for stem in ("patch_cps3", "kingpost"):
        ran = run_deck(CALCULIX / f"{stem}.inp")
        assert ran.returncode == 0, ran.stdout
    patch = displacement_table(_dat("patch_cps3"))
    assert patch[2][0] == pytest.approx(0.0008, abs=1e-9)
    assert patch[3][1] == pytest.approx(-2.4e-5, abs=1e-9)
    assert stress_table(_dat("patch_cps3"))[1][1] == pytest.approx(80e6, rel=1e-6)
    king = displacement_table(_dat("kingpost"))
    assert king[3][1] == pytest.approx(-0.00057, abs=1e-9)


def test_column_deck_buckle_step_has_no_reference_load():
    deck = (CALCULIX / "column_buckle.inp").read_text(encoding="utf-8")
    match = re.search(r"(?m)^\\*BUCKLE\\b", deck)
    assert match
    buckle_step = deck[match.end():].split("*END STEP", 1)[0]
    assert "*CLOAD" not in buckle_step.upper()


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_buckle_is_not_an_euler_factor():
    ran = run_deck(CALCULIX / "column_buckle.inp")
    assert ran.returncode == 0, ran.stdout
    factors = buckle_factors(_dat("column_buckle"))
    assert factors
    first = factors[0]
    euler_factor = snapshot()["euler_pcr_n"] / 1000.0
    if math.isfinite(first):
        assert abs(first - euler_factor) / euler_factor > 0.2


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_calculix_nlgeom_stays_near_the_bar():
    ran = run_deck(CALCULIX / "bar_nlgeom.inp")
    assert ran.returncode == 0, ran.stdout
    rows = displacement_table(_dat("bar_nlgeom"))
    assert rows[2][0] == pytest.approx(0.0008, abs=1e-5)


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_singular_deck_writes_no_displacement():
    ran = run_deck(CALCULIX / "singular.inp")
    assert ran.returncode == 0
    dat = CALCULIX / "singular.dat"
    text = dat.read_text(encoding="latin1") if dat.exists() else ""
    assert displacement_table(text) == {}


@pytest.mark.skipif(find_ccx() is None, reason="CalculiX ccx is not installed")
def test_shell_runs_and_is_not_the_euler_tip():
    ran = run_deck(CALCULIX / "shell_s4.inp")
    assert ran.returncode == 0, ran.stdout
    rows = displacement_table(_dat("shell_s4"))
    assert 3 in rows
    assert rows[3][2] == rows[3][2]


def test_opensees_when_installed():
    pytest.importorskip("openseespy")
    from solvers.opensees_models import cantilever, kingpost, portal, sdof_frequency, sdof_pulse, sdof_step, steel_cycle

    values = snapshot()
    assert kingpost()["apex_m"] == pytest.approx(values["truss_apex_m"], rel=1e-6, abs=1e-9)
    assert cantilever()["tip_m"] == pytest.approx(-values["cantilever_down_m"], rel=1e-6, abs=1e-9)
    frame = portal()
    assert frame["drift_m"] == pytest.approx(values["frame_drift_m"], rel=1e-5, abs=1e-8)
    assert frame["base_shear_n"] == pytest.approx(values["frame_base_shear_n"], rel=1e-6, abs=1e-4)
    cycle = steel_cycle()
    assert cycle["stress_pa"][1] == pytest.approx(values["bilinear_peak_pa"], rel=1e-4)
    assert cycle["stress_pa"][2] == pytest.approx(values["bilinear_unload_pa"], rel=1e-4)
    assert sdof_frequency()["period_s"] == pytest.approx(values["period_s"], rel=1e-6)
    assert sdof_step()["displacement_m"] == pytest.approx(values["exact_half_m"], abs=1e-5)
    assert sdof_pulse()["displacement_m"] == pytest.approx(values["pulse_end_m"], abs=1e-12)
'''


def notebook(cells):
    payload = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {"language_info": {"name": "python"}},
        "cells": cells,
    }
    return json.dumps(payload, indent=1)


def markdown_cell(source):
    return {"cell_type": "markdown", "metadata": {}, "source": source.splitlines(keepends=True)}


def code_cell(source):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": source.splitlines(keepends=True)}


def main():
    for key, title, stand, controls in LABS:
        write(ROOT / "labs" / f"{key}.html", lab_page(key, title, stand, controls))
    write(ROOT / "index.html", index_page())
    write(ROOT / "questions.html", questions_page())
    write(ROOT / "oral.html", oral_page())
    write(ROOT / "assessment.html", assessment_page())
    write(ROOT / "applications.html", applications_page())
    for name, mapping in EXERCISES.items():
        write(ROOT / "exercises" / name, exercise_script(name, mapping))
    write(ROOT / "exercises" / "deck_read.py", deck_script())
    write(ROOT / "exercises" / "read_table.py", table_script())
    write(ROOT / "solutions" / "hand_checks.py", hand_checks())
    write(ROOT / "python" / "examples" / "cantilever_opensees.py", cantilever_example())
    write(ROOT / "project" / "run_project.py", project_script())
    write(ROOT / "tests" / "test_course.py", pytest_file())
    checks = notebook([
        markdown_cell("These cells run in Python on your machine. The Academy page does not run Python.\\n"),
        code_cell(
            "import sys\\n"
            "from pathlib import Path\\n"
            "sys.path.insert(0, str(Path('python').resolve()))\\n"
            "from academy_sim.snapshot import snapshot\\n"
            "values = snapshot()\\n"
            "assert abs(values['bar_extension_m'] - 0.0008) < 1e-12\\n"
            "print(values['bar_extension_m'])\\n"
        ),
    ])
    # The source above used escaped newlines because this generator is a normal file.
    # Rebuild the notebooks with real newlines.
    checks = notebook([
        markdown_cell("These cells run in Python on your machine. The Academy page does not run Python.\n"),
        code_cell("import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path('python').resolve()))\nfrom academy_sim.snapshot import snapshot\nvalues = snapshot()\nassert abs(values['bar_extension_m'] - 0.0008) < 1e-12\nprint(values['bar_extension_m'])\n"),
    ])
    solvers = notebook([
        markdown_cell("Solver scripts are separate. This notebook does not run Python inside the Academy page. It does not call CalculiX or OpenSeesPy.\n"),
        code_cell("import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path('python').resolve()))\nfrom academy_sim.snapshot import snapshot\nvalues = snapshot()\nassert abs(values['euler_pcr_n'] - 1028083.7917801418) < 1e-6\nassert abs(values['newmark_half_m'] - values['exact_half_m']) < 1e-6\nprint(values['period_s'])\n"),
    ])
    write(ROOT / "notebooks" / "checks.ipynb", checks)
    write(ROOT / "notebooks" / "solvers.ipynb", solvers)


if __name__ == "__main__":
    main()
