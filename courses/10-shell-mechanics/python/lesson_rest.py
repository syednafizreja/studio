"""Lessons 03 to 19. Imported by lesson_bodies."""


def _p(text):
    return f"<p>{text}</p>"


def _eq(text):
    return f'<pre class="eq">{text}</pre>'


def _num(prompt, source, tol, digits):
    return (
        f'<form class="check" data-check="numeric" data-source="{source}" data-tol="{tol}" data-digits="{digits}">'
        f'<label>{prompt}<input name="answer" inputmode="decimal"></label>'
        '<button type="submit">Check</button><p class="check-result" role="status"></p></form>'
    )


def _choice(legend, correct, options):
    labels = []
    for value, why, label in options:
        labels.append(f'<label><input type="radio" name="answer" value="{value}" data-why="{why}"> {label}</label>')
    return (
        f'<form class="check" data-check="choice" data-correct="{correct}"><fieldset><legend>{legend}</legend>'
        + "".join(labels)
        + '</fieldset><button type="submit">Check</button><p class="check-result" role="status"></p></form>'
    )


REST = [
    {
        "stand": "The reference surface carries the geometry. The thickness is a length measured along the normal. Plate theory is the flat special case.",
        "objectives": [
            "Define the reference surface, the thickness, and the normal.",
            "State the thin-shell assumptions this course uses.",
            "Separate shell theory, plate theory, and three-dimensional elasticity.",
        ],
        "previous": ["Lessons 01 and 02 fixed the surface and its curvatures. Course 07 separated a beam element from a continuum element."],
        "intuition": [
            "Pick the mid-surface, or another stated surface, and hang the thickness on the normal. Points in the material are then an offset from that surface, not a new solid mesh.",
            "A thin theory says the normal stays straight and, in the Kirchhoff-Love version, stays normal. Transverse shear strain is dropped. That is a choice. A solid element does not need it.",
            "Curvature of the reference surface is what lets membrane forces balance a pressure. A plate has no curvature, so the same pressure is carried by bending until deflections become large enough to create membrane forces.",
        ],
        "technical": "".join([
            _p("Let the reference surface be r(x, phi) and the thickness t. A material point at offset zeta, with |zeta| less than t/2 for a mid-surface, is r + zeta n. This course takes the mid-surface unless a deck says otherwise."),
            _p("Membrane stiffness and bending stiffness of an isotropic plate or shallow shell are"),
            _eq("C = E t / (1 - nu^2),    D = E t^3 / (12 (1 - nu^2))"),
            _p("Their ratio is t squared / 12, independent of E and nu. For t = 0.01 m the ratio is 8.333e-6 square metres. C is in N/m. D is in N m."),
            _p("Three-dimensional elasticity keeps all strain components. Plate theory sets the reference curvature to zero and keeps bending. Shell theory keeps both the curvature of r and the change of that curvature. This course does not derive a new shell element."),
        ]),
        "engineering": [
            "Geometric stiffness, introduced later, is not D. It comes from membrane stress acting through a change of geometry. A model can have large D and still buckle if the membrane path is compressive and thin.",
            "An offset of the reference surface moves the membrane-bending coupling. If you do not state the offset, you do not know which surface the mesh nodes sit on.",
        ],
        "worked": [
            "E = 2e11 Pa, nu = 0.3, t = 0.01 m. C is about 2.198e9 N/m and D is about 1.832e4 N m. D/C = 8.333e-6 m squared. Doubling t multiplies D by eight and C by two.",
        ],
        "python": ["<a href=\"../exercises/stiffness.py\">stiffness.py</a> prints C and D. The page does not run it."],
        "lab_name": "Open the thickness laboratory",
        "practice": [
            "Compute D/C for t = 0.01 m.",
            "Say which strain a Kirchhoff-Love shell drops.",
            "Explain why a plate is not a shell with a small mesh size.",
        ],
        "checks": _num("What is D/C for t = 0.01 m, in square metres?", "stiffness_ratio_m2", "1e-12", "4")
        + _choice("A flat plate in small-deflection theory carries a uniform pressure. Which resultant does the pressure meet first?", "bending", [
            ("bending", "A flat reference surface has no membrane balance for a lateral pressure.", "Bending."),
            ("membrane", "Membrane balance needs curvature or large deflection.", "Membrane force alone."),
            ("none", "The plate still has a stiffness.", "Neither, because the plate is thin."),
        ]),
        "mistakes": [
            "Calling D the geometric stiffness.",
            "Quoting a solid stress as if it were a shell resultant without an integration through the thickness.",
            "Moving the mesh off the mid-surface and keeping the same section card without comment.",
        ],
        "research": ["ShellForm and the ribs study both assign a thickness to a surface. The thickness laws are theirs. This ratio is the isotropic plate identity."],
        "summary": ["The shell is a reference surface plus a thickness. C scales with t. D scales with t cubed. Plate theory is the flat case."],
        "next": "Lesson 04 derives the membrane resultants of a closed cylinder from equilibrium.",
    },
    {
        "stand": "On a closed circular cylinder the hoop resultant is p R. That identity is equilibrium, not a finite element plot.",
        "objectives": [
            "Derive N_theta and N_x for a closed pressurised cylinder.",
            "Recover the hoop and longitudinal stresses for the teaching thickness.",
            "State when bending still appears at an edge.",
        ],
        "previous": ["Lesson 03 named membrane and bending. A free-body diagram from Course 05 is enough for this cut."],
        "intuition": [
            "Cut a pipe along a diameter. Pressure pushes on the projected width. The two cut walls hold that push with the hoop force.",
            "Close the ends and the pressure on an end cap is held by the longitudinal force in the wall. The end area is half the projected diametral area, so the longitudinal resultant is half the hoop resultant.",
            "A real pipe is not infinitely long, and the ends are not free to oval. Bending appears in a band near the restraint even when the middle of the pipe is close to this membrane field.",
        ],
        "technical": "".join([
            _p("Equilibrium of a unit length of closed circular cylinder gives"),
            _eq("N_theta = p R,    N_x = p R / 2"),
            _p("Both resultants are in N/m. With p = 1e5 Pa and R = 2 m, N_theta = 2e5 N/m and N_x = 1e5 N/m. Divide by t = 0.01 m: sigma_theta = 20 MPa and sigma_x = 10 MPa."),
            _p("With nu = 0 the hoop strain is sigma_theta / E. The radial displacement is that strain times R, so w = 2.0e-4 m. Nonzero nu couples the two stresses. The lesson keeps nu = 0 so the arithmetic stays visible. This w is not a CalculiX result. A short-cylinder probe did not recover a clean membrane displacement and is not quoted as one."),
        ]),
        "engineering": [
            "Curvature is what makes N_theta balance p. If the local radius goes to infinity the membrane balance for a normal pressure disappears.",
            "Compression-dominated shells, such as a dome under self-weight, use the same idea with the sign of N reversed. The formula above is pressure, tension positive in the wall.",
        ],
        "worked": [
            "p = 1e5 Pa, R = 2 m, t = 0.01 m, E = 2e11 Pa, nu = 0. Hoop resultant 200 kN/m, longitudinal resultant 100 kN/m, hoop stress 20 MPa, radial growth 0.2 mm. Check the units: Pa times m is N/m.",
        ],
        "python": ["<a href=\"../exercises/membrane.py\">membrane.py</a> prints the resultants. The page does not run it."],
        "lab_name": "Open the membrane and bending laboratory",
        "practice": [
            "Derive N_theta from a diametral cut.",
            "Compute the hoop stress at t = 0.01 m.",
            "Say why the 0.2 mm figure is not a CalculiX output.",
        ],
        "checks": _num("What is the hoop resultant N_theta, in N/m?", "hoop_n_per_m", "1e-6", "4")
        + _choice("A short CalculiX cylinder did not match this radial displacement. What is the honest report?", "exclude", [
            ("exclude", "The probe is not the closed-vessel idealisation.", "Do not quote it as the membrane check."),
            ("adopt", "An unmatched plot is not a new theory.", "Adopt the finite element value as the new theory."),
            ("experiment", "No experiment was run.", "Call it experimental validation."),
        ]),
        "mistakes": [
            "Swapping hoop and longitudinal resultants.",
            "Quoting w = 0.2 mm as a solver result.",
            "Assuming a membrane solution satisfies a fixed edge.",
        ],
        "research": ["ShellBench and ShellForm shells are not this vessel. Do not transfer 20 MPa into those models."],
        "summary": ["N_theta = p R and N_x = p R / 2 for the closed circular case. The teaching stresses are 20 MPa and 10 MPa. Bending returns at restraints."],
        "next": "Lesson 05 treats bending, twisting, and the boundary layer.",
    },
    {
        "stand": "Bending is the response to a change of curvature. Supports and imperfections ask for that change even when the designer wanted a membrane.",
        "objectives": [
            "Define a bending moment, a twisting moment, and a curvature change.",
            "Estimate the edge zone sqrt(R t).",
            "Explain membrane-bending coupling at an edge.",
        ],
        "previous": ["Lesson 04 gave the membrane field. Lesson 03 gave D. Course 05 gave a beam moment."],
        "intuition": [
            "A moment is a pair of forces separated through the thickness. The top compresses and the bottom stretches, or the reverse. Integrate the stress and the resultant force can be zero while the moment is not.",
            "Twist is the same idea on the crossed face: the moment vector lies in the surface and the fibres shear in the plane of the thickness.",
            "Hold the edge of a paper arch flat on the table. The middle can stay close to a funicular curve. The edge must bend to meet the table. The distance over which that bend dies out is the boundary layer.",
        ],
        "technical": "".join([
            _p("In a thin theory the bending moments are conjugate to the change of curvature of the reference surface. Twisting moments are conjugate to the twist. Transverse shear resultants appear in theories that allow the normal to tilt relative to the surface. Kirchhoff-Love sets that tilt to zero."),
            _p("A membrane field that does not satisfy the edge displacement or rotation is corrected by a bending solution that decays away from the edge. The teaching length is"),
            _eq("sqrt(R t)"),
            _p("For R = 4 m and t = 0.01 m the length is 0.2 m. Inside that band, membrane and bending both matter. Outside it, the membrane field of Lesson 04 can be a useful approximation if the loads and the imperfections also cooperate."),
            _p("An initial dent is a geometric imperfection. It changes curvature before any load is applied, so the stiffness that resists the load is no longer the perfect membrane stiffness. Lesson 16 makes that quantitative on a two-bar arch."),
        ]),
        "engineering": [
            "Real supports are rarely the membrane boundary the sketch assumed. A bolted edge, a ring beam, or a diaphragm introduces rotation and displacement constraints.",
            "If the solver prints only a displacement, you have not yet seen the split between membrane and bending. Ask for both resultants.",
        ],
        "worked": [
            "R = 4 m, t = 0.01 m, edge scale 0.2 m. D for the steel section is about 1.832e4 N m. A curvature change of 0.001 per metre on that section produces a moment of order D times 0.001, about 18 N. That is an order-of-magnitude illustration, not a CalculiX moment.",
        ],
        "python": ["<a href=\"../exercises/stiffness.py\">stiffness.py</a> prints D and the edge scale. The page does not run it."],
        "lab_name": "Open the membrane and bending laboratory",
        "practice": [
            "Compute the edge scale and state where bending is expected.",
            "Distinguish a twisting moment from a membrane shear resultant.",
            "Give one support detail that creates bending in a membrane shape.",
        ],
        "checks": _num("What is the bending stiffness D of the teaching section, in N m?", "bending_stiffness_nm", "1e-4", "4")
        + _choice("A form-found shape meets a fixed edge. Which statement is sound?", "layer", [
            ("layer", "The edge constraint is not implied by the network.", "Expect a bending boundary layer."),
            ("zero", "Form-finding did not enforce the rotation.", "The bending moment is zero everywhere."),
            ("solid", "The shell theory is still available.", "The model must become a solid."),
        ]),
        "mistakes": [
            "Quoting a membrane resultant as a moment.",
            "Using sqrt(R t) as a failure load.",
            "Ignoring a dent because the perfect geometry was form-found.",
        ],
        "research": ["The ribs study and ShellForm both see bending and stability change when the geometry is imperfect. Their amplitudes are not this 0.2 m scale."],
        "summary": ["Bending responds to curvature change. The edge scale is 0.2 m for the teaching cylinder. A membrane intention does not delete the boundary layer."],
        "next": "Lesson 06 fixes E, nu, density, and the linear isotropic law, and stops before a reinforced-concrete model.",
    },
    {
        "stand": "The teaching material is linear, isotropic, and constant through the thickness. It is not a concrete section and not a NiTi law.",
        "objectives": [
            "State E, nu, t, and the units of C and D.",
            "Say what a linear law assumes.",
            "Distinguish a reference surface from an offset.",
        ],
        "previous": ["Lesson 03 wrote C and D. Course 05 used E I for a beam. The cantilever later sets nu = 0 on purpose."],
        "intuition": [
            "E says how much stress a given strain costs. nu says how much the material expands sideways when it is pulled. Density says how much mass sits in a volume, which a gravity load needs.",
            "Linear means doubling the strain doubles the stress, and unloading retraces the same line. A crack, a yield plateau, or a phase change breaks that picture.",
            "Orthotropic means the stiffness depends on direction, as in a fibre layup or timber. This course names it and does not build a layup.",
        ],
        "technical": "".join([
            _p("The isotropic Hooke law in plane stress uses E and nu. The shell section integrates that law through t. With constant E and nu,"),
            _eq("C = E t / (1 - nu^2),    D = E t^3 / (12 (1 - nu^2))"),
            _p("Teaching values: E = 2e11 Pa, nu = 0.3, t = 0.01 m. The cantilever deck uses the same E and t but nu = 0, and a thickness of 0.02 m, so that the tip matches E I rather than the plate modulus. Do not mix those two sections in one sentence."),
            _p("An offset moves the reference surface relative to the nodes. Coupling between membrane strain and curvature appears when the reference surface is not the neutral surface. This course keeps the mid-surface unless a file says otherwise."),
        ]),
        "engineering": [
            "Density enters a gravity load. The Scordelis deck sets density = area load / thickness because the gravity acceleration is 1 in consistent units. That density is a device for the area load. It is not a measured concrete density.",
            "No design-code partial factor is applied. No creep, shrinkage, or reinforcement ratio is defined.",
        ],
        "worked": [
            "At the teaching section, C is about 2.198e9 N/m. A hoop stress of 20 MPa from Lesson 04 times t recovers N = 2e5 N/m, which matches p R. The constitutive step was not required for that resultant. It is required for the 0.2 mm displacement.",
        ],
        "python": ["<a href=\"../exercises/stiffness.py\">stiffness.py</a> prints E, nu, C, and D. The page does not run it."],
        "lab_name": "Open the thickness laboratory",
        "practice": [
            "State the units of E, C, and D.",
            "Explain why the cantilever uses nu = 0.",
            "Say what this course refuses to model about reinforced concrete.",
        ],
        "checks": _num("What is Poisson's ratio in the stiffness lesson?", "poisson", "1e-12", "2")
        + _choice("Which material statement is in scope?", "iso", [
            ("iso", "E and nu are constant.", "Linear isotropic elasticity."),
            ("niti", "The NiTi return map is not this course.", "A superelastic return map."),
            ("rc", "No crack model is defined.", "A cracked reinforced-concrete shell."),
        ]),
        "mistakes": [
            "Using the cantilever nu in the Zoelly formula without saying so.",
            "Treating density in the Scordelis deck as a site material test.",
            "Introducing an orthotropic layup with no fibre angles.",
        ],
        "research": ["The NiTi study is a material model. The diaphragm and diagrid studies have their own constitutive choices. None of them is the isotropic section on this page."],
        "summary": ["E, nu, and t fix C and D for the isotropic lesson. The cantilever is a different, stated section. Concrete cracking and NiTi are out of scope."],
        "next": "Lesson 07 separates form-finding, a parametric formula, and optimisation.",
    },
    {
        "stand": "Form-finding enforces equilibrium. A formula prescribes a shape. An optimiser chases an objective. They are different tasks.",
        "objectives": [
            "Define form-finding for a network.",
            "Use the hanging chain as equilibrium intuition.",
            "Refuse to call a parametric surface form-found.",
        ],
        "previous": ["Course 05 balanced joints. Course 06 wrote parametric surfaces. Lesson 01 wrote the cylinder formula."],
        "intuition": [
            "Hang a chain, mark the shape, and invert it. If the loads match and the members can take compression, the inverted shape carries those loads by axial force. That is a funicular form.",
            "Write y = 1.2 (1 - (x/4) squared) (1 - (z/3) squared) and you have prescribed a crown of 1.2 m. Nothing balanced a joint. Course 06 used a surface of that family as geometry. This course does not analyse it.",
            "An optimiser might change thickness to raise a buckling factor. That search is not form-finding unless the shape itself is the equilibrium unknown.",
        ],
        "technical": "".join([
            _p("For a pin-jointed network the educational equilibrium at free node i is"),
            _eq("sum_j q_ij (x_i - x_j) = p_i"),
            _p("with the same statement in y and z. q_ij = N_ij / L_ij. In this course positive q is tension and positive p is a load in the positive coordinate direction. A downward load has a negative z component, so the cable sags."),
            _p("The teaching cable fixes (0, 0, 0) and (2, 0, 0), uses q = 2, 1, 2 N/m, and loads the free nodes with (0, 0, -1) N. The left free node solves at (0.5, 0, -0.5) m. The residual is 0 N."),
        ]),
        "engineering": [
            "Architectural form generation can be a geometric rule, a subdivision, or an equilibrium solve. Only the last one earns the word form-found in this course.",
            "ShellForm at commit 063352b uses the opposite sign of q so a compression network stands up. The shapes will not match if you mix the signs. This solver does not import that code.",
        ],
        "worked": [
            "Left free node: x = 0.5 m, z = -0.5 m, residual 0 N. The sag is the form. The cylinder of Lesson 01 has no such residual, so it stays parametric.",
        ],
        "python": ["<a href=\"../exercises/network.py\">network.py</a> prints the cable and the tripod. The page does not run it."],
        "lab_name": "Open the funicular laboratory",
        "practice": [
            "State the cable data and the left-node coordinate.",
            "Explain the hanging-chain inversion in one sentence.",
            "Say why the Lesson 01 cylinder is not form-found.",
        ],
        "checks": _num("What is the cable left-node z, in metres?", "cable_z_m", "1e-9", "4")
        + _choice("Which activity is form-finding in this course?", "equilibrium", [
            ("equilibrium", "The coordinates are the unknowns of a stated balance.", "Solving network equilibrium for a chosen q."),
            ("formula", "A formula prescribes the shape.", "Typing a parametric crown."),
            ("render", "A render has no residual.", "Smoothing a picture until it looks structural."),
        ]),
        "mistakes": [
            "Calling every vault form-found.",
            "Using ShellForm's sign of q inside this course's formula without converting.",
            "Treating an optimiser's thickness map as a funicular shape.",
        ],
        "research": ["The ribs form module imports ShellBench's form-finding, not ShellForm. Three networks exist. This cable is the fourth, and it is educational."],
        "summary": ["Form-finding solves equilibrium. The cable sags to z = -0.5 m. A formula is not that solve."],
        "next": "Lesson 08 builds the force-density matrix, including fixed nodes.",
    },
    {
        "stand": "Force density makes a linear solve because q is data. The tripod free node is (1, 2/3, 1) m.",
        "objectives": [
            "Write q = N/L and the nodal balance.",
            "Assemble the matrix for free and fixed nodes.",
            "Recover a coordinate and a residual.",
        ],
        "previous": ["Lesson 07 stated the sum. Course 04 solved a linear system. This lesson builds one."],
        "intuition": [
            "Each edge pulls or pushes a node along the current chord. If you prescribe the force per current length, the unknown coordinates appear linearly.",
            "Fixed nodes are anchors. They do not move, but they still pull on the free nodes. That pull is data, because the anchor coordinate is known.",
            "A one-node tripod is enough to see the matrix. A curved net is the same matrix with more rows.",
        ],
        "technical": "".join([
            _p("q = N/L, with N in newtons and L in metres, so q is in N/m. At free node i,"),
            _eq("sum_j q_ij (x_i - x_j) = p_i"),
            _p("Move known coordinates to the right-hand side. If j is free, the off-diagonal entry is -q_ij. The diagonal is the sum of incident q values. The right-hand side is p_i plus the sum of q_ij times the fixed neighbour coordinate."),
            _p("Tripod: anchors (0, 0, 2), (2, 0, 2), (1, 2, 2) m, free node loaded by (0, 0, -3) N, every q = 1 N/m. One free node, so the matrix is the 1 by 1 entry [3]. The z equation is 3 z = -3 + 1*2 + 1*2 + 1*2, hence z = 1 m. x = 1 m and y = 2/3 m. The residual on the solved node is numerically zero."),
            _p("The same matrix is used for x, y, and z. The method is linear only while q and p are prescribed. Recovering N = q L happens after the length is known. A slack cable, a contact, or a q that depends on the unknown length makes a different problem."),
        ]),
        "engineering": [
            "ShellForm at 063352b follows Schek (1974) with the opposite sign of q and with z upward for a compression net. Do not paste that q into this matrix.",
            "ShellBench's floor form-finding solves only z, with x and y fixed, then scales the shape to a target rise. That is a third variant. The tripod solves all three coordinates.",
        ],
        "worked": [
            "Diagonal 3 N/m. z right-hand side = -3 + 6 = 3 N, so z = 1 m. Residual under 1e-9 N. If you forget the anchor term, z becomes -1 m and the residual is not the course solution.",
        ],
        "python": ["<a href=\"../exercises/network.py\">network.py</a> solves the tripod with the same elimination as the page. The page does not run Python."],
        "lab_name": "Open the force-density laboratory",
        "practice": [
            "Write the 1 by 1 z equation for the tripod.",
            "State the sign of q in this course and in ShellForm.",
            "Say when the method stops being linear.",
        ],
        "checks": _num("What is the tripod free-node z, in metres?", "tripod_z_m", "1e-9", "4")
        + _choice("q is prescribed and the coordinates are unknown. Why is the solve linear?", "data", [
            ("data", "q does not depend on the unknown length.", "Because q and p are data."),
            ("short", "Linearity is not a consequence of having few nodes.", "Because there is only one free node."),
            ("shell", "No shell stiffness is in this matrix.", "Because a shell element is linear."),
        ]),
        "mistakes": [
            "Dropping the fixed-node contribution.",
            "Mixing the ShellForm sign into this residual.",
            "Calling the result a buckling load.",
        ],
        "research": ["ShellForm's network is larger and uses its own sign. Passing the tripod is a prerequisite for reading that code, not a reproduction of it."],
        "summary": ["The free-node balance with prescribed q is a linear system. The tripod solves at (1, 2/3, 1) m. N = q L is a recovery step, not an input."],
        "next": "Lesson 09 changes q and the supports, checks the residual, and warns about smoothing.",
    },
    {
        "stand": "A network becomes a surface only after you decide how to connect it. Smoothing can leave the equilibrium you just proved.",
        "objectives": [
            "Change a force density and read the new shape.",
            "Check a nodal residual in newtons.",
            "Explain how interpolation damages an exact network equilibrium.",
        ],
        "previous": ["Lesson 08 built one matrix. This lesson uses it twice and then leaves the nodes."],
        "intuition": [
            "Raise q and the same load cannot pull the node as far. The tripod rises toward the anchors as q grows, for a fixed downward load.",
            "The residual is the unbalanced force. Zero means the nodes you solved are in equilibrium with the q you used. It does not describe a different set of nodes.",
            "A spline through the nodes is a new geometry. It is often what a shell mesh wants. It is not the network.",
        ],
        "technical": "".join([
            _p("Repeat the tripod solve at a new q. The matrix diagonal is 3 q. The z equation is 3 q z = -3 + 3 q * 2, so z = 2 - 1/q for q not zero. At q = 1, z = 1 m, as before."),
            _p("The residual function sums q_ij (x_i - x_j) - p_i on each free node and reports the largest absolute component, in newtons. On the solved tripod it is numerically zero. Shift z by 0.1 m and the residual becomes 0.3 N, because each of three bars contributes q times 0.1 m."),
            _p("Connectivity is part of the model. A different edge list is a different structure. Reconstructing a surface means choosing faces. Those faces are for the shell mesh. They do not carry the bar force until you decide that they do."),
        ]),
        "engineering": [
            "Boundary conditions are the fixed index list. Freeing an anchor changes the size of the matrix and usually the shape.",
            "If a later shell analysis uses the smoothed surface, report the shell equilibrium, not the network residual, as the proof of balance.",
        ],
        "worked": [
            "q = 1 N/m, residual about 0 N. A 0.1 m z error gives a residual of 0.3 N. The cable residual at the lesson data is 0 N. Both numbers come from the same residual function.",
        ],
        "python": ["<a href=\"../exercises/network.py\">network.py</a> prints both residuals. The page does not run it."],
        "lab_name": "Open the equilibrium laboratory",
        "practice": [
            "Compute z for the tripod at q = 2 N/m.",
            "Compute the residual if that node is then moved 0.1 m in z.",
            "Say which residual a smoothed shell mesh is not allowed to inherit.",
        ],
        "checks": _num("What is the cable residual, in newtons?", "cable_residual_n", "1e-9", "4")
        + _choice("You spline the network and mesh the spline. Which claim is still true?", "old", [
            ("old", "The residual belongs to the nodes that were solved.", "The original nodes were in equilibrium under the old q."),
            ("new", "The spline moved the geometry.", "The shell nodes inherit that residual automatically."),
            ("buckle", "No eigenvalue was computed.", "The shell buckling factor is 1."),
        ]),
        "mistakes": [
            "Plotting a smooth surface and reporting the pre-smooth residual.",
            "Changing connectivity without reassembling.",
            "Forgetting the unit of the residual.",
        ],
        "research": ["The ribs pipeline form-finds a network and then fits a bicubic surface. That fit is a separate step. This lesson is the reason the step must be named."],
        "summary": ["q changes the shape. The residual is in newtons on a stated node set. Interpolation builds a new geometry."],
        "next": "Lesson 10 turns a surface into a shell model without pretending the mesh file is the analysis.",
    },
    {
        "stand": "A surface, a mesh, a thickness, a material, a load, and a support are separate decisions. Gmsh is optional.",
        "objectives": [
            "Count nodes and cells on a parameter grid.",
            "Check a normal and a cell aspect.",
            "Keep geometry preparation distinct from the finite element solve.",
        ],
        "previous": ["Course 06 meshed a rectangle in Gmsh and wrote a structured shell mesh without requiring Gmsh. Lesson 02 gave the metric that aspect ratio comes from."],
        "intuition": [
            "The surface is the map. The mesh is a finite set of nodes and elements on that map. The shell model adds thickness, material, loads, and supports.",
            "A long thin quad is a poor sample of the metric even when the surface is smooth. Aspect ratio is a geometric warning, not a stress.",
            "If Gmsh is not installed, the pure-Python grid still exists. Do not invent a Gmsh node count.",
        ],
        "technical": "".join([
            _p("A grid with nu cells along x and nv cells around phi has (nu + 1) (nv + 1) nodes and nu nv quads. Those quads are not S8R elements. An S8R element needs midside nodes and a stated connectivity."),
            _p("On a patch of length 8 m and phi span 1 rad at R = 4 m, the spacings are dx = 8/nu and ds = 4/nv. The aspect ratio is the larger divided by the smaller."),
            _p("The unit normal from Lesson 01 must be consistent from cell to cell. A flipped cell reverses the positive thickness direction. The optional file exercises/cylinder.geo is a Gmsh script for learners who have Gmsh. The course tests do not execute it."),
        ]),
        "engineering": [
            "Boundary preservation means the supported edge stays the supported edge after meshing. Remeshing that drops a corner node can free a support you meant to keep.",
            "Material regions and load regions are sets of elements or faces. A geometric surface has neither until you assign them.",
        ],
        "worked": [
            "nu = nv = 4 gives 25 nodes and 16 quads. dx = 2 m, ds = 1 m, aspect = 2. The crown normal is still (0, 0, 1). None of these numbers is a CalculiX output.",
        ],
        "python": ["<a href=\"../exercises/mesh_inspect.py\">mesh_inspect.py</a> prints the grid. It reports Gmsh as not imported when Gmsh is absent. The page does not run it."],
        "lab_name": "Open the mesh laboratory",
        "practice": [
            "Compute node and quad counts for a 4 by 4 grid.",
            "Compute the aspect ratio for the 8 m by 1 rad patch.",
            "List two assignments a geometry file still lacks.",
        ],
        "checks": _num("What is the crown normal z-component?", "crown_normal_z", "1e-12", "1")
        + _choice("Gmsh is not installed. What is a valid mesh for this lesson?", "python", [
            ("python", "The structured grid does not need Gmsh.", "The pure-Python parameter grid."),
            ("invent", "A missing program is not a node count.", "A guessed Gmsh node count."),
            ("s8r", "S8R connectivity was not built by the grid function.", "An S8R deck you did not write."),
        ]),
        "mistakes": [
            "Equating a quad grid with an S8R mesh.",
            "Inventing a Gmsh statistic.",
            "Dropping the supported boundary during a remesh.",
        ],
        "research": ["ShellForm writes its own CalculiX mesh. Course 06 wrote an educational surface. Neither file is this grid."],
        "summary": ["Count nodes from the loop you wrote. Check normals and aspect. Assign properties in a later step. Gmsh remains optional."],
        "next": "Lesson 11 says what a shell element must contain, and what a CST does not contain.",
    },
    {
        "stand": "A shell element needs membrane and bending kinematics. A constant-strain triangle has only the membrane part, and only in its plane.",
        "objectives": [
            "Name the kinematic ingredients of a thin shell element.",
            "Separate C and D in the stiffness.",
            "Refuse to call a CST a general shell element.",
        ],
        "previous": ["Course 07 derived the CST and a beam element. Lesson 03 derived C and D. This lesson does not re-derive the CST."],
        "intuition": [
            "Membrane action stretches the reference surface. Bending action curves it. A shell element that cannot curve has no bending stiffness, however curved the node list looks.",
            "Rotations are how many shell elements carry the slope of the normal. A solid element does not need them, because the thickness is meshed.",
            "The element frame is local. A normal that flips between neighbours flips the local frame.",
        ],
        "technical": "".join([
            _p("The ingredients, stated and not coded as a new element, are: interpolation of the reference surface, membrane strain, curvature change, rotations, an element coordinate system, and integration through the thickness. Membrane stiffness is built from C. Bending stiffness is built from D."),
            _p("The CST interpolates in-plane displacement linearly. Its membrane strain is constant. It has no curvature change and no shell rotation. Placing CST faces on a vault does not create D."),
            _p("A plate element has D and a flat reference surface. A shell element has D and a curved, or at least faceted, reference surface, plus membrane terms. A solid element integrates the three-dimensional law on a volume."),
            _p("This course does not claim a new shell element. CalculiX supplies S8R. Lesson 12 checks that element on two problems and does not re-derive its shear or hourglass controls."),
        ]),
        "engineering": [
            "Thickness integration is why a linear stress through the thickness can produce a moment and a zero membrane force. If the element has no such integration, it cannot report that split honestly.",
            "Course 08's flat one-element S4 file is a demonstration and is not a benchmark. Do not cite it as a shell verification.",
        ],
        "worked": [
            "D/C = t squared / 12 = 8.333e-6 m squared at t = 0.01 m. A model that contains only C has no path to the plate buckling load of Lesson 14, which is proportional to D.",
        ],
        "python": ["<a href=\"../exercises/stiffness.py\">stiffness.py</a> prints C and D. The page does not run it."],
        "lab_name": "Open the thickness laboratory",
        "practice": [
            "List two kinematic fields a shell element needs that a CST lacks.",
            "Say which stiffness the plate critical load uses.",
            "State what this course has not implemented.",
        ],
        "checks": _num("What is D/C, in square metres?", "stiffness_ratio_m2", "1e-12", "4")
        + _choice("A CST mesh is draped on a vault. What is missing?", "bending", [
            ("bending", "The CST has no curvature change.", "Bending kinematics."),
            ("nodes", "The nodes can still exist.", "The idea of a node."),
            ("E", "E can be assigned and still not create bending.", "Young's modulus."),
        ]),
        "mistakes": [
            "Claiming a new shell element without a derivation, a code path, and a check.",
            "Citing the Course 08 S4 file as a benchmark.",
            "Confusing a faceted geometry with shell bending stiffness.",
        ],
        "research": ["ShellForm's shell elements are CalculiX elements inside that project. Reading this lesson is a prerequisite for those decks. It is not those decks."],
        "summary": ["Shell stiffness needs C and D and a reference surface. A CST supplies neither the bending kinematics nor a curved-shell theory. No new element is claimed."],
        "next": "Lesson 12 reads the CalculiX decks this course actually runs.",
    },
    {
        "stand": "The checked element is S8R. The cantilever tip is the beam formula. The Scordelis roof is a published numerical target. Neither file is ShellForm.",
        "objectives": [
            "Read an S8R section, a support, and a load in a deck.",
            "State the cantilever and Scordelis setups without borrowing extra physics.",
            "Say what a missing ccx executable means.",
        ],
        "previous": ["Course 08 ran CalculiX on bars, beams, and a flat shell demonstration. Lesson 11 limited the element claim."],
        "intuition": [
            "A deck is a text file the solver reads. Nodes, elements, material, section, supports, and a step are visible. If a keyword is not in the file, the effect is not in the run.",
            "S8R is an eight-node shell with reduced integration, as supplied by CalculiX. This course uses it. It does not re-derive it.",
            "If the program is absent, the analytical checks still exist. The finite element digits do not. A skip is not a result.",
        ],
        "technical": "".join([
            _p("The cantilever deck is a flat strip, length 2 m, width 0.2 m, thickness 0.02 m, E = 2e11 Pa, nu = 0, four S8R elements along the length. The root set fixes degrees of freedom 1 to 6. The tip midside node receives -10 N in the z direction. The beam formula P L cubed / (3 E I) is -0.001 m."),
            _p("The Scordelis deck follows the ShellBench transcription of MacNeal and Harder: radius 25, length 50, half-angle 40 degrees, thickness 0.25, E = 4.32e8, nu = 0, area load 90 in the negative z direction, in consistent units. Density is area load divided by thickness because gravity acceleration is 1. Curved edges fix degrees of freedom 1 and 3. One centre node fixes degree of freedom 2. Rotations are free. The target vertical displacement is 0.3024. The quote 0.3086 is not the target."),
            _p("Node-set lines are wrapped so a line does not exceed the solver's split limit. The set is not named NALL. The local Windows executable used for the recorded run identified itself as CalculiX 2.23, built Mon Sep 28 09:17:36 2026. Ubuntu CI may be 2.21. A tolerance of 5 percent on the roof, and 1 percent on the tip, is the test. Matching every printed digit is not required."),
        ]),
        "engineering": [
            "Membrane and bending resultants are requested only where the deck prints them. The teaching decks print displacements and, on the cantilever, reactions. Do not invent a contour the file does not contain.",
            "The command used here is ccx followed by the job stem. A flag form that this machine rejected is not the course command.",
        ],
        "worked": [
            "I = b t cubed / 12 = 0.2 * 0.02 cubed / 12 = 1.333e-7 m to the fourth. P = -10 N, L = 2 m, E = 2e11 Pa. The tip is -0.001 m. Root reactions in a successful run sum to +10 N in z.",
        ],
        "python": ["<a href=\"../exercises/RUN.md\">RUN.md</a> says how to run the decks if ccx is installed. The page does not run them."],
        "lab_name": "Open the static laboratory",
        "practice": [
            "Compute the beam tip and state nu.",
            "List the Scordelis restraints.",
            "Say what you report if ccx is missing.",
        ],
        "checks": _num("What is the beam-formula tip, in metres?", "cantilever_tip_m", "1e-9", "4")
        + _choice("The page draws the beam formula. What is it not?", "ccx", [
            ("ccx", "The browser does not launch the solver.", "A CalculiX contour."),
            ("beam", "The formula is the point of the laboratory.", "The Euler-Bernoulli tip."),
            ("unit", "The unit is metres.", "A displacement in metres."),
        ]),
        "mistakes": [
            "Naming the node set NALL.",
            "Putting more than 16 entries on a set line.",
            "Quoting a skip as a displacement.",
            "Calling this deck ShellForm.",
        ],
        "research": ["ShellForm writes its own decks and would not reuse an untagged ShellBench floor model. Course 10 follows that separation: its decks are in calculix/ and are educational."],
        "summary": ["S8R is used, not re-derived. The cantilever target is -0.001 m. The Scordelis target is 0.3024. A missing solver is a skip."],
        "next": "Lesson 13 reads a linear static shell result, including reactions.",
    },
    {
        "stand": "Linear statics scales with the load on a fixed geometry. A reaction check is part of reading the answer.",
        "objectives": [
            "Trace geometry, mesh, material, thickness, support, and load.",
            "Compare a tip displacement with the beam formula.",
            "Balance the applied load against the reactions.",
        ],
        "previous": ["Lesson 12 described the deck. Course 08 balanced reactions on simpler models."],
        "intuition": [
            "Double the load in a linear model and the displacement doubles. The shape of the response does not change. That is useful and limited.",
            "The supports push back. If the vertical reactions do not sum to the applied vertical load, the print or the model is wrong. Balance does not prove the stiffness is right.",
            "A curved shell adds membrane and bending fields the flat strip only partly illustrates. The strip is the clean static check. The roof is the curved check.",
        ],
        "technical": "".join([
            _p("On the cantilever, the applied force is -10 N. A successful reaction print sums to +10 N on the root. The tip is compared with -0.001 m within 1 percent in the test. A local 2.23 run was much closer than that band. The band is there so a different build is not forced to match every digit."),
            _p("Linear theory uses the stiffness of the original geometry. It cannot represent a limit point, a follower-pressure update, or a membrane stress that appears only after large deflection. The vessel displacement 0.2 mm remains the analytical membrane number. It is not computed by this deck."),
            _p("Scordelis vertical displacements are compared with 0.3024, not with the beam formula. Mixing those targets is a unit and a physics error."),
        ]),
        "engineering": [
            "Inspect the mesh before the solve: element count, thickness, and orientation. Inspect the result after: displacement sign, reaction sum, and whether the print belongs to the node you think.",
            "The browser laboratory integrates the beam formula. It does not contour a .frd file.",
        ],
        "worked": [
            "Tip -0.001 m, reaction sum +10 N, load -10 N. The signs agree: the load is downward and the support pushes upward. A model that reports a tip of -0.001 m and reactions of 0 N has not been read completely.",
        ],
        "python": ["<a href=\"../python/academy_shell/decks.py\">decks.py</a> writes the input. The tests run it when ccx exists. The page does not."],
        "lab_name": "Open the static laboratory",
        "practice": [
            "State the tip and the reaction sum.",
            "Say what doubling the load does in this theory.",
            "Name one phenomenon linear statics cannot show.",
        ],
        "checks": _num("What is the analytical cantilever tip, in metres?", "cantilever_tip_m", "1e-9", "4")
        + _choice("Reactions sum to the load, but the tip is far from -0.001 m. What do you know?", "balance", [
            ("balance", "Balance is necessary and not sufficient.", "Equilibrium of the free body holds. The stiffness may still be wrong."),
            ("validated", "No experiment was performed.", "The shell is experimentally validated."),
            ("buckled", "No eigenvalue was requested.", "The strip has buckled."),
        ]),
        "mistakes": [
            "Treating reaction balance as a full verification.",
            "Comparing the roof with -0.001 m.",
            "Reporting an unconverged or missing .dat as a displacement.",
        ],
        "research": ["A research shell campaign is not this strip. Quote a campaign displacement only from that campaign's files."],
        "summary": ["Linear statics is proportional to load. The strip tip is -0.001 m and the reactions balance 10 N. Balance is not the whole check."],
        "next": "Lesson 14 writes the buckling eigenvalue with a sign and a reference load.",
    },
    {
        "stand": "The course writes (K + lambda Kg) phi = 0. Lambda multiplies the reference load. It is not a measured capacity.",
        "objectives": [
            "Define K, Kg, lambda, and the mode.",
            "Compute the Navier plate load N_cr.",
            "State the sign convention in words.",
        ],
        "previous": ["Course 04 computed eigenvalues. Course 05 and Course 08 treated Euler buckling of a column. A column is not this plate."],
        "intuition": [
            "A stiff spring resists a small push. A compressed thin plate can reach a load where a sideways shape is also an equilibrium. That neighbouring shape is a buckling mode. The load factor says how many times the reference load you must scale to reach it, in the linearised theory.",
            "The mode shape is defined up to a scale factor. The picture of a mode is not an imperfection amplitude.",
            "An eigenvalue on a perfect mesh is a property of that model. A dent, a thickness error, or a soft edge can move the real peak a long way.",
        ],
        "technical": "".join([
            _p("This course uses"),
            _eq("(K + lambda Kg) phi = 0"),
            _p("K is the material stiffness on the reference geometry. Kg is the geometric stiffness from the membrane stress of a chosen reference load. Lambda is the factor on that reference load. A positive lambda means the critical state is in the same sense as the reference load. If the reference stress is tensile, the compressive critical factor may be negative. State the reference before you rank the number."),
            _p("The simply supported square plate of side a, uniaxial compression, Navier mode sin(pi x / a) sin(pi y / a), gives"),
            _eq("N_cr = 4 pi^2 D / a^2"),
            _p("For the teaching D and a = 1 m, N_cr is about 7.230e5 N/m. The derivation is the plate equation D nabla^4 w + N_x w,xx = 0 with that mode. Timoshenko's book was not re-opened for this sentence. The formula is the standard separation result and is marked for the author to confirm against that text."),
        ]),
        "engineering": [
            "CalculiX *BUCKLE prints factors for the reference step you gave it. Older plate and strip probes on version 2.23 did not recover these classical loads. Those decks are not shipped. The project writes a separate simply supported S8R plate, with the reference compression inside *BUCKLE, and compares the lowest factor with this N_cr. The analytical N_cr remains the teaching value. A factor is not a collapse load.",
            "Do not read lambda as a design capacity, a code factor, or an experimental collapse load.",
        ],
        "worked": [
            "D about 18315 N m, a = 1 m, 4 pi squared is about 39.48, N_cr about 7.230e5 N/m. The unit is force per unit width.",
        ],
        "python": ["<a href=\"../exercises/buckling.py\">buckling.py</a> prints N_cr and the Zoelly pressure. The page does not run it."],
        "lab_name": "Open the buckling laboratory",
        "practice": [
            "State what lambda multiplies.",
            "Compute N_cr for the teaching plate.",
            "Say why a mode plot has no amplitude.",
        ],
        "checks": _num("What is N_cr for the teaching square plate, in N/m?", "plate_ncr_n_per_m", "1e-2", "4")
        + _choice("Kg was built from tension. A positive lambda in this convention means what?", "same", [
            ("same", "Lambda scales the reference you built.", "The critical load is in the same sense as that tension."),
            ("collapse", "No experiment is attached.", "The plate has collapsed in the laboratory."),
            ("D", "D is inside K for a plate, not inside the definition of lambda.", "Lambda is Young's modulus."),
        ]),
        "mistakes": [
            "Omitting the reference load.",
            "Treating the mode scale as a measured dent.",
            "Replacing N_cr with an unidentified CalculiX factor.",
        ],
        "research": ["ShellForm sizes with a linear buckling factor on its own reference. That factor is not N_cr of this plate."],
        "summary": ["(K + lambda Kg) phi = 0, with lambda on the reference load. The plate N_cr is about 7.230e5 N/m. The factor is not a capacity."],
        "next": "Lesson 15 specialises buckling to shells and records the classical sphere and cylinder formulas.",
    },
    {
        "stand": "Shell buckling depends on curvature, thickness, stress path, and the edge. One roof benchmark does not license the next shape.",
        "objectives": [
            "Describe local and global shell buckling in words.",
            "Evaluate the Zoelly pressure and the classical cylinder stress.",
            "Keep those formulas inside the perfect-shell hypothesis.",
        ],
        "previous": ["Lesson 14 fixed lambda. Lesson 01 fixed the sphere and cylinder curvatures."],
        "intuition": [
            "A thin can crumples in small diamonds under axial compression. That is a local mode. A long tube can also oval or Euler-buckle as a member. The wavelength is part of the answer.",
            "Curvature stabilises and, for some shells, makes the perfect load very sensitive to dents. Both statements can be true.",
            "A spherical shell under external pressure and a cylindrical shell under axial compression are different problems. Passing one says little about the other.",
        ],
        "technical": "".join([
            _p("The classical linear critical pressure of a complete thin perfect sphere, written here as the Zoelly formula, is"),
            _eq("p_cl = 2 E (t/R)^2 / sqrt(3 (1 - nu^2))"),
            _p("The classical axial stress of a long perfect circular cylinder is"),
            _eq("sigma_cl = E (t/R) / sqrt(3 (1 - nu^2))"),
            _p("For R = 2 m, t = 0.01 m, E = 2e11 Pa, nu = 0.3, p_cl is about 6.052 MPa and sigma_cl is about 605.2 MPa. They are bifurcation values. The 1915 dissertation was not opened. Treat the expressions as the standard formulas and confirm them against a primary text before publication use. They are not CalculiX factors and not test results."),
            _p("Slenderness R/t for this pair is 200. Boundary conditions change the cylinder result strongly. A short shell, a stiffened shell, or a shell with a free edge is not this formula."),
        ]),
        "engineering": [
            "Mesh dependence is expected when the physical buckle wavelength is shorter than the element. A coarse mesh can miss the diamond pattern and report a stiffer mode.",
            "Identifying *BUCKLE output with these formulas failed for the flat plate, the flat strip, and a Scordelis buckling add-on on the local 2.23 build. The add-on did not finish cleanly. Those factors are not capacities and the decks are not in the course.",
        ],
        "worked": [
            "t/R = 0.005. (t/R) squared = 2.5e-5. The sphere pressure is quadratic in t/R. Halving the thickness divides p_cl by four. The cylinder stress is linear in t/R, so halving t halves sigma_cl.",
        ],
        "python": ["<a href=\"../exercises/buckling.py\">buckling.py</a> prints both classical values. The page does not run it."],
        "lab_name": "Open the buckling laboratory",
        "practice": [
            "Compute p_cl for the teaching sphere data.",
            "Say which hypothesis a dent violates.",
            "Explain why Scordelis-Lo does not validate this sphere.",
        ],
        "checks": _num("What is the Zoelly pressure, in pascals?", "zoelly_pa", "1e-2", "4")
        + _choice("Which comparison is justified by a passed Scordelis roof?", "roof", [
            ("roof", "The benchmark is that roof and those supports.", "That roof, that load, and that element setup."),
            ("sphere", "A sphere was not the benchmark.", "Every complete sphere."),
            ("tank", "No tank test is in the course.", "A welded tank on a site."),
        ]),
        "mistakes": [
            "Using p_cl as an allowable pressure.",
            "Quoting the failed *BUCKLE probes as shell capacities.",
            "Ignoring the edge conditions in the cylinder formula.",
        ],
        "research": ["ShellForm records a sphere check in its own FACTS.md at 063352b. Those relative errors belong to that mesh series. Course 10 does not rerun them."],
        "summary": ["Classical sphere and cylinder formulas are perfect-geometry bifurcation values. The teaching pressure is about 6.052 MPa. One benchmark does not travel."],
        "next": "Lesson 16 puts a geometric change into the two-bar arch and reads the drop in peak load.",
    },
    {
        "stand": "A shallower stress-free arch peaks lower. That is an imperfection study of a two-bar model, not an eigenmode seeded into CalculiX.",
        "objectives": [
            "Separate a perfect geometry from a stress-free geometric change.",
            "Compare the two sampled peaks.",
            "State the amplitude you assumed.",
        ],
        "previous": ["Lesson 15 gave the perfect-shell formulas. The arch is a new, smaller model with an exact equilibrium path."],
        "intuition": [
            "A perfect arch has a tallest load on the way down. Make the arch shallower before you load it, with members that are stress-free in the new shape, and that tallest load falls.",
            "An eigenmode imperfection is a different operation: take a buckling mode, scale it by a length you choose, and add it to the mesh. The scale is not in the eigenvalue.",
            "Manufacturing gives thickness errors, weld distortion, and support settlement. Each is an assumption until you measure it.",
        ],
        "technical": "".join([
            _p("Half-span B = 1 m, rise H, EA = 1e6 N. At a crown drop v the height is H - v. The bar length is the square root of B squared + height squared. The bar force is EA (L - L0) / L0, negative in compression. Two bars give a downward load"),
            _eq("P = -2 N h / L"),
            _p("with h the current height. The perfect arch uses H = 0.2 m and L0 equal to the length at that rise. The sampled peak is about 2961 N at a drop of about 0.0853 m."),
            _p("The imperfect teaching case uses H = 0.18 m and its own stress-free length. The sampled peak is about 2174 N. The drop coordinate is measured from the shorter rise, so the two drops are not the same physical height. This is not a locked-in stress from the taller length. An earlier trial with the tall unstressed length did not lower the limit load, because the limit height was still on the path. The lesson uses the case that actually changes the peak."),
        ]),
        "engineering": [
            "Shell imperfections are often described as a fraction of the thickness. This arch uses a 0.02 m change of rise on a 0.2 m rise. Do not quote 0.02 m as a shell thickness seed.",
            "The perfect eigenvalue can sit well above the imperfect limit load. That is why Lesson 14 refused to call lambda a capacity.",
        ],
        "worked": [
            "Perfect peak about 2960.52 N. Imperfect peak about 2174.17 N. The imperfect peak is lower. Both are samples of 4000 stations, not a closed algebraic maximiser. A neighbour of the perfect sample is lower, which is a check that the sample is a peak of the sampled set.",
        ],
        "python": ["<a href=\"../exercises/arch.py\">arch.py</a> prints both peaks. The page does not run it."],
        "lab_name": "Open the imperfection laboratory",
        "practice": [
            "State the two rises and which length is stress-free.",
            "Compare the peaks.",
            "Say what amplitude is not provided by an eigenvalue.",
        ],
        "checks": _num("What is the perfect arch peak, in newtons?", "arch_peak_n", "1e-3", "4")
        + _choice("The 0.18 m arch is stress-free at its own length. What is that model?", "rise", [
            ("rise", "The fabricated rise changed, and the bars are slack-free there.", "A shallower stress-free geometry."),
            ("mode", "No shell mode was computed.", "An eigenmode imperfection in CalculiX."),
            ("shellform", "ShellForm is not this arch.", "A ShellForm result."),
        ]),
        "mistakes": [
            "Calling the arch a shell buckling factor.",
            "Hiding the stress-free-length assumption.",
            "Using the perfect lambda as the imperfect capacity.",
        ],
        "research": ["The ribs study seeds geometric imperfections on shells and compares equal-volume layouts. Those amplitudes live in that study. This arch does not copy them."],
        "summary": ["The 0.2 m arch peaks near 2961 N. The 0.18 m stress-free arch peaks near 2174 N. The amplitude is an assumption, and it is stated."],
        "next": "Lesson 17 separates linear statics, eigenvalues, and a Newton path on this arch.",
    },
    {
        "stand": "Geometric nonlinearity rebuilds equilibrium on the deformed shape. One Newton step is not the converged load. The cantilever NLGEOM run did not leave the linear tip.",
        "objectives": [
            "Separate four analysis classes.",
            "Perform one Newton correction and a converged correction on the arch.",
            "Say what the shipped NLGEOM deck does and does not show.",
        ],
        "previous": ["Lesson 13 was linear statics. Lesson 14 was the eigenvalue. Lesson 16 gave the arch path."],
        "intuition": [
            "If the shape changes enough, the levers change. The stiffness you used at the start is no longer the stiffness at the displaced shape. That is geometric nonlinearity.",
            "Newton's method draws the tangent and steps to where the tangent meets the target. A curved path needs more than one step. Near a peak the tangent is flat and the step is unreliable.",
            "Material nonlinearity is a different switch. The steel can yield. This arch stays elastic. Elastic and geometrically nonlinear is a legitimate combination.",
        ],
        "technical": "".join([
            _p("Linear statics: K u = F on the original geometry. Eigenvalue buckling: (K + lambda Kg) phi = 0 on a reference stress. Geometric nonlinearity: the residual of equilibrium on the current geometry is driven toward zero by iteration. Material nonlinearity: the stress-strain law itself changes."),
            _p("The arch unknown is the drop. The residual is the equilibrium load minus the target. The slope is a central difference with step 1e-6 m. From a drop of 0.01 m toward 1000 N, one correction reaches about 988.93 N. Twelve corrections land on 1000 N at a drop of about 0.01481 m."),
            _p("The CalculiX cantilever with *STATIC, NLGEOM at -10 N stays within the linear tip, to the test tolerance. The load is too small, and the strip too stocky, for geometric nonlinearity to show. A thinner-strip trial also tracked the beam formula. Do not present those tips as a nonlinear shell demonstration. The arch is the demonstration. A path-following method such as Riks is not claimed here."),
        ]),
        "engineering": [
            "Report the residual with the displacement. An unfinished increment is not a result. A solver that stops is not automatically at a buckling load.",
            "Limit points and path following are named so you can recognise them. The course solver path for the arch is load control below the peak.",
        ],
        "worked": [
            "Target 1000 N. First load about 988.93 N. Converged load 1000 N. The peak near 2961 N is above the target, so the iteration is on the stable side of this simple path. A target above the peak is not given that interpretation.",
        ],
        "python": ["<a href=\"../exercises/arch.py\">arch.py</a> prints the first step and the converged load. The page does not run it."],
        "lab_name": "Open the nonlinear laboratory",
        "practice": [
            "State the four analysis classes in one line each.",
            "Quote the first Newton load and the converged load.",
            "Say what the NLGEOM cantilever failed to demonstrate.",
        ],
        "checks": _num("What is the load after one Newton step from 0.01 m toward 1000 N, in newtons?", "first_newton_load_n", "1e-3", "4")
        + _choice("The NLGEOM cantilever tip matches the linear tip. What may you conclude?", "small", [
            ("small", "The test was built that way.", "This load does not show geometric nonlinearity."),
            ("proof", "A match to linear theory is not a nonlinear proof.", "Geometric nonlinearity is confirmed."),
            ("riks", "Riks was not run.", "A limit point was traced."),
        ]),
        "mistakes": [
            "Stopping after one Newton step and reporting the target load.",
            "Calling the cantilever NLGEOM run a shell limit point.",
            "Mixing material yielding into an elastic arch.",
        ],
        "research": ["The ribs study records that a particular CalculiX build rejected a Riks card and used load control. That note is theirs. This course does not ship a Riks deck."],
        "summary": ["One Newton step reaches about 989 N. Iteration reaches 1000 N. The NLGEOM strip stays linear. Path following past a limit point is not claimed."],
        "next": "Lesson 18 separates verification from validation and states the mesh checks.",
    },
    {
        "stand": "A check names the quantity, the reference, the tolerance, and the limitation. A converged mesh is not an experiment.",
        "objectives": [
            "Use 0.3024 as the Scordelis target and not 0.3086.",
            "Separate verification from validation.",
            "Record mesh, support, and solver limitations.",
        ],
        "previous": ["Lessons 12 to 17 produced the numbers this lesson files. The verification matrix is the table."],
        "intuition": [
            "Verification: did we solve the mathematics we wrote down? Validation: does that mathematics describe the physical object? A textbook number can only do the first.",
            "Two meshes that move toward a reference are evidence about discretisation. They say nothing about a wrong support that both meshes share.",
            "A patch test, where a coarse element can represent a constant stress or a linear displacement exactly, is a verification of the element on that field. This course does not claim a new element patch test.",
        ],
        "technical": "".join([
            _p("Scordelis-Lo, as transcribed by ShellBench validation/benchmarks.csv at e3a724f from MacNeal and Harder (1985): the normalisation displacement is 0.3024. The deep-shell value 0.3086 is a different citation in that paper and is not the target. The journal PDF was not opened."),
            _p("The course meshes are a whole roof. n = 2 means 4 by 4 S8R elements. n = 4 means 8 by 8. A local CalculiX 2.23 run gave vertical displacements 0.298019 and 0.303253 at the free-edge midpoint. The ratios to 0.3024 are about 0.986 and 1.003. The test asks for 5 percent and for the finer mesh to be closer. Those digits are a Windows 2.23 record in verification/EVIDENCE.md. They are not experimental measurements. Ubuntu 2.21 may differ inside the band."),
            _p("The force-density residual, the curvature identities, the vessel resultants, the plate N_cr, the arch peaks, and the reaction balance are the other rows. Each row in the matrix states a limitation. The failed buckling identifications are a row, not a hidden success. A separate simply supported S8R plate is compared with the teaching N_cr on meshes of 8, 12, 16, and 24 divisions. w is zero on every edge, u is zero along x = 0, and v is zero at one node. On CalculiX 2.24 the error fell from the 8 by 8 mesh to the 16 by 16 mesh and did not fall again at 24 by 24. That comparison is a perfect-geometry eigenvalue. It is not a collapse load, it does not retire the failed identifications, and the Scordelis roof is not that plate."),
        ]),
        "engineering": [
            "Numerical uncertainty: mesh, element, solver tolerance. Model-form uncertainty: theory, supports, nu, imperfections, load idealisation. Refining n reduces only part of the first list.",
            "Boundary-condition sensitivity was observed when a quarter roof with rotational restraints on the cut settled far below the target. The shipped model does not use that restraint.",
        ],
        "worked": [
            "0.303253 is closer to 0.3024 than 0.298019 is. Both sit inside 5 percent. The deep-shell quote 0.3086 differs from 0.3024 by about 2 percent, so using the wrong target would still look close and would still be the wrong comparison.",
        ],
        "python": ["<a href=\"../verification/MATRIX.md\">verification/MATRIX.md</a> is the table. <a href=\"../exercises/scordelis_target.py\">scordelis_target.py</a> prints 0.3024 and 0.3086 and refuses to treat them as equal."],
        "lab_name": "Open the convergence laboratory",
        "practice": [
            "State the target and the decoy number.",
            "Classify the roof check as verification or validation.",
            "Name one model-form choice the mesh study does not remove.",
        ],
        "checks": _num("What is the Scordelis normalisation target?", "scordelis_target", "1e-9", "4")
        + _choice("Both meshes lie close to 0.3024. What is still true?", "numerical", [
            ("numerical", "The reference is a published numerical result.", "The check is verification against a numerical target."),
            ("experiment", "No laboratory measurement is in the course.", "The roof is experimentally validated."),
            ("every", "One roof is not every shell.", "Every shell geometry is validated."),
        ]),
        "mistakes": [
            "Using 0.3086 as the target.",
            "Calling a mesh study a validation.",
            "Ignoring a failed buckling identification.",
        ],
        "research": ["ShellBench records the 0.3024 target. The ribs verifier uses that target on its own meshes. Course 10 runs its own decks and does not import those projects."],
        "summary": ["0.3024 is the target. The local fine mesh was about 0.3033. That is verification. It is not an experiment, and it is not a licence for every shell."],
        "next": "Lesson 19 asks you to assemble one educational shell argument and to keep its limits visible.",
    },
    {
        "stand": "The project is a short, reproducible shell argument. It is not a rerun of ShellForm or of the ribs study.",
        "objectives": [
            "State a question, a geometry, and whether the geometry is form-found.",
            "Show one static check, one stability statement with its hypothesis, and one limitation.",
            "Separate this classroom model from the source repositories.",
        ],
        "previous": ["Lessons 00 to 18 are the tools. The oral questions use the same seven-part defence."],
        "intuition": [
            "A stranger should be able to see the load path, the thickness, the support, and the number you trust, without opening a chat log.",
            "If the geometry came from a formula, say so. If it came from force density, show the residual. Do not decorate one with the name of the other.",
            "A failed run belongs in the report. The unidentified buckling decks are part of the honesty of this course.",
        ],
        "technical": "".join([
            _p("Use the teaching cylinder or the cantilever strip or the arch, and say which. Recommended minimum: curvatures with the normal sign, one membrane resultant or the beam tip, the plate or Zoelly formula with its hypothesis, the arch peaks with the stress-free rise stated, and the Scordelis target labelled as numerical."),
            _p("If ccx is available, add the cantilever reaction balance and the two Scordelis meshes from the test, and point to verification/EVIDENCE.md. If it is not, say the solver step was not run. Do not paste a contour the browser invented."),
            _p("With no arguments the project script prints the analytical set and stops. --check prints the cable joint, the teaching N_cr, and whether ccx is available. --solve runs the S4 cantilever plate and the Scordelis deck when ccx is found, and writes displacement VTU files. --all runs a simply supported S8R plate in *BUCKLE on 8, 12, 16, and 24 divisions and compares the lowest factor with N_cr. w is zero on the edges, u is zero on x = 0, and v is zero at one node. On CalculiX 2.24 the error fell from 8 by 8 to 16 by 16 and did not fall again at 24 by 24. The two-cable joint is one free node, not a net. project/run_project.py --check also solves a 4 by 4 triangulated cable net with a fixed boundary and four free nodes, and writes the coordinates to CSV. That calculation is Python. This page does not run it. The form-found net is not a shell, and it is not ready to be analysed as one until a shell idealisation is stated. The Scordelis result is a static benchmark, not a buckling load. A linear eigenvalue on a perfect plate is not a collapse load and not an experiment. The page does not run CalculiX. It does not launch a research campaign."),
        ]),
        "engineering": [
            "Mesh sensitivity in the browser is the trapezoid of the beam curvature. Say that, so nobody reads it as an S8R study. The Scordelis pair is a static roof check, and only when the solver ran. The plate buckling table is the project *BUCKLE study.",
            "Parameter sensitivity can be the thickness in D, which scales as t cubed, or the rise of the arch. One parameter, one plot, one sentence.",
        ],
        "worked": [
            "A complete short report can be: cylinder R = 4 m, H = -0.125 per metre with the convex normal; vessel hoop 2e5 N/m from equilibrium; plate N_cr about 7.230e5 N/m for the Navier mode; arch peaks about 2961 N and 2174 N; Scordelis target 0.3024. Each line has a source in snapshot(). None of them is a site measurement.",
        ],
        "python": ["<a href=\"../project/run_project.py\">run_project.py</a> prints that set. <a href=\"../applications.html\">applications.html</a> keeps the research repositories separate."],
        "lab_name": "Open the convergence laboratory",
        "practice": [
            "Write the question in one sentence.",
            "Mark each number as analytical, solver, or not run.",
            "Delete any sentence that claims ShellForm, the ribs factors, or an experiment.",
        ],
        "checks": _num("What is the imperfect arch peak, in newtons?", "arch_imperfect_peak_n", "1e-2", "4")
        + _choice("The project script prints the teaching numbers. What is it not?", "campaign", [
            ("campaign", "The research repositories were not rerun.", "A rerun of ShellForm or the ribs study."),
            ("residual", "The residual is one of the numbers.", "A statement of the tripod residual."),
            ("limit", "The limits are the point of the lesson.", "A list of limitations."),
        ]),
        "mistakes": [
            "A gallery of shapes with no units.",
            "A buckling factor with no reference load.",
            "A smoothed surface described as the equilibrated network.",
        ],
        "research": [
            "Read <a href=\"../applications.html\">applications.html</a> before the oral. Classroom model and source implementation stay on separate lines. It is not open as a reproduction of those repositories.",
        ],
        "summary": ["Defend a small shell with a stated theory, a stated number, and a stated limit. The educational project is not the research campaign."],
        "next": "The assessment and the oral use the same numbers. A mark in this browser is not a certificate.",
    },
]
