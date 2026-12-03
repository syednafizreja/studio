"""Lesson prose. Numbers match academy_shell.snapshot."""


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


def bodies():
    choice_shell = _choice(
        "A smooth rendered vault has no stated thickness, support, or load. What can you conclude?",
        "nothing",
        [
            ("nothing", "The picture has no equilibrium statement.", "Nothing about efficiency or capacity."),
            ("efficient", "A fair curve is not a membrane check.", "The shell is efficient because the surface is fair."),
            ("buckled", "No eigenvalue was computed.", "The shell has already buckled."),
        ],
    )
    return [
        {
            "stand": "A shell carries load through curvature. A fair drawing does not, by itself, tell you that it does.",
            "objectives": [
                "Separate a beam, a plate, a shell, and a solid by the stress state each idealisation is allowed to carry.",
                "Explain membrane action and bending action on a curved surface.",
                "Say why a visually fair surface can still be an inefficient structure.",
            ],
            "previous": [
                "Course 05 drew free-body diagrams and resultants. Course 06 described a surface. Course 07 built a bar, a beam, and a plane-stress triangle. This lesson uses those words and does not repeat those courses.",
                "The <a href=\"../prerequisites.html\">prerequisite map</a> names the earlier results.",
            ],
            "intuition": [
                "A beam is a line with a cross-section. A plate is a flat sheet. A shell is a sheet with curvature. A solid fills the volume and does not collapse that volume onto a surface.",
                "Press a plastic ruler along its length and it bends. Curve a sheet of paper into an arch, stand it on the table, and a gentle push in the plane of the arch meets membrane stiffness before the paper folds. The same paper, pushed sideways, has almost no bending stiffness. Curvature chose the load path.",
                "An elegant render can hide a flat region, a soft edge, or a thickness that is only a colour. Efficiency here means the load is carried at an acceptable membrane stress, with a stability margin you can state. The picture does not state it.",
            ],
            "technical": "".join([
                _p("Let the surface length scale be L and the thickness be t. Thin means t is small beside L and beside a radius of curvature R. The teaching estimate of a bending boundary layer is sqrt(R t). It is a length, in metres."),
                _eq("edge length scale = sqrt(R t)"),
                _p("For R = 4 m and t = 0.01 m the scale is 0.2 m. Membrane force is a stress resultant in the tangent plane, in N/m. Bending moment is a couple resultant, in N m/m. A solid model keeps the three-dimensional stress and has no resultant on a reference surface."),
                _p("A load normal to a flat plate has no membrane resultant in small-deflection theory. The same load on a curved shell can be balanced by membrane forces whose directions follow the curvature. That is the structural distinction. It is not a claim that bending is absent."),
            ]),
            "engineering": [
                "Roofs, tanks, cooling towers, aircraft skins, and car panels are shells when the model uses a reference surface and a thickness. A folded plate is still a plate idealisation on each facet if curvature is concentrated in the folds.",
                "This course will not call a surface efficient because it is smooth. Later lessons compute resultants, a residual, and a buckling factor with a stated reference load.",
            ],
            "worked": [
                "Take R = 4 m and t = 0.01 m. Then R/t = 400 and sqrt(R t) = 0.2 m. The sheet is thin beside the radius. A band about 0.2 m wide at a restrained edge is where bending is expected to matter even if the middle of the shell is membrane-like. The 0.2 m figure is a scale, not a measured moment.",
            ],
            "python": [
                "<a href=\"../exercises/curvature.py\">curvature.py</a> prints the edge scale and the cylinder curvatures. The page does not run that file.",
            ],
            "lab_name": "Open the curvature laboratory",
            "practice": [
                "Name one load a flat plate carries by bending and a cylinder can carry by membrane force.",
                "Compute sqrt(R t) for R = 4 m and t = 0.01 m and state the unit.",
                "Write one sentence a fair render is not allowed to support.",
            ],
            "checks": _num("What is sqrt(R t) for R = 4 m and t = 0.01 m, in metres?", "edge_zone_m", "1e-9", "4") + choice_shell,
            "mistakes": [
                "Calling every curved drawing a shell analysis.",
                "Treating thickness as a visual weight rather than a length in the stiffness.",
                "Using a solid-looking render to avoid stating membrane and bending resultants.",
            ],
            "research": [
                "ShellForm, ShellBench, and the ribs study all use shell idealisations, and they are not the same implementation. This lesson does not open their results. The separation is in <a href=\"../applications.html\">applications.html</a>.",
            ],
            "summary": [
                "A shell is a thin curved body modelled on a reference surface. Membrane action uses curvature. Bending action uses curvature change. A fair surface is not yet either result.",
            ],
            "next": "Lesson 01 writes the cylinder as a map from parameters to space and computes a point and a normal.",
        },
        {
            "stand": "A parametric surface is a map. The teaching cylinder is r(x, phi) = (x, R sin phi, R cos phi). It is not a form-found network.",
            "objectives": [
                "Evaluate a parametric cylinder and its unit normal.",
                "Separate parameter directions from global axes.",
                "State principal, mean, and Gaussian curvature with the sign of the normal.",
            ],
            "previous": [
                "Course 06 built curves, surfaces, and normals. This lesson specialises that geometry to the cylinder and sphere used for the rest of the course. The Course 06 polynomial shell is a different surface and is not analysed here.",
            ],
            "intuition": [
                "x runs along the generator. phi runs around the hoop. At phi = 0 the point sits on the crown. The surface has two tangent directions and one normal.",
                "Bend a piece of paper into a cylinder. One direction was curved by the bending. The generator was not. A ball curves the same way in every direction. Those are different surfaces even when the radius looks similar.",
                "The normal has a sign. This course points it toward the convex side, so at the crown it is +z. The opposite choice is legal if you keep it everywhere.",
            ],
            "technical": "".join([
                _p("The map, with R in metres, x in metres, and phi in radians, is"),
                _eq("r(x, phi) = (x, R sin phi, R cos phi)"),
                _p("At R = 4 m and phi = 0 the crown is (x, 0, 4) m. The unit normal is n = (0, sin phi, cos phi). At the crown, n = (0, 0, 1)."),
                _p("Principal curvatures: the generator has kappa_1 = 0. The hoop, signed with this normal, has kappa_2 = -1/R. Gaussian curvature K is the product. Mean curvature H is the arithmetic mean."),
                _eq("K = kappa_1 kappa_2,    H = (kappa_1 + kappa_2) / 2"),
                _p("For R = 4 m, kappa_2 = -0.25 per metre, K = 0, and H = -0.125 per metre. The magnitude 0.25 per metre is not the mean. On a sphere of radius 4 m both principals are -0.25 per metre, so K = 0.0625 per square metre and H = -0.25 per metre."),
            ]),
            "engineering": [
                "A mesh is a later sampling of this map. The parameter (x, phi) is not an element number. A boundary is a curve in the parameter domain, or a set of nodes you choose to restrain.",
                "Gaussian curvature zero is why a cylinder can be unrolled. A sphere cannot. That geometric fact is not a buckling load.",
            ],
            "worked": [
                "R = 4 m, phi = 0, x = 0. The point is (0, 0, 4) m and the normal z-component is 1. kappa_1 = 0, kappa_2 = -0.25 per metre, H = -0.125 per metre. Units: curvature is 1/m, Gaussian curvature is 1/m squared.",
            ],
            "python": ["<a href=\"../exercises/curvature.py\">curvature.py</a> prints these values. The page does not run it."],
            "lab_name": "Open the curvature laboratory",
            "practice": [
                "Evaluate the crown and the normal at phi = 0.",
                "Compute H for the cylinder and state the sign convention.",
                "Say why this surface is not form-found.",
            ],
            "checks": _num("What is the mean curvature of the R = 4 m cylinder, in 1/m?", "cyl_mean_1_per_m", "1e-9", "4")
            + _choice("The teaching cylinder is defined by a formula. Which statement is allowed?", "parametric", [
                ("parametric", "No force density was solved.", "It is a parametric surface."),
                ("found", "Form-finding needs an equilibrium residual.", "It is form-found because it is curved."),
                ("shellform", "This map is not the ShellForm network.", "It is the ShellForm geometry."),
            ]),
            "mistakes": [
                "Reporting mean curvature as +0.125 per metre under this normal.",
                "Calling K the mean curvature.",
                "Treating a parameter domain as a finished mesh.",
            ],
            "research": [
                "ShellForm generates surfaces from a force-density network and a later fit. This cylinder is not that network. Do not cite this crown as a ShellForm result.",
            ],
            "summary": ["The cylinder map, the normal, and the signed curvatures are now fixed. K = 0 on the cylinder. H carries the sign of the normal."],
            "next": "Lesson 02 derives the first and second fundamental forms that produced those curvatures.",
        },
        {
            "stand": "E, F, and G measure lengths on the surface. The second fundamental form measures how the normal turns.",
            "objectives": [
                "Compute E, F, and G for the teaching cylinder.",
                "Compute the hoop coefficient of the second fundamental form.",
                "Recover kappa_phi = g / G and match Lesson 01.",
            ],
            "previous": ["Lesson 01 fixed the map and the normal. Partial derivatives are the new tool. No shell stress is required yet."],
            "intuition": [
                "Walk along the generator. A step dx is a step of length |dx|, because that parameter was already a length. Walk in phi. A step dphi is an angle, so the distance is R |dphi|, not |dphi|.",
                "The second fundamental form answers a different question: as you walk, does the normal tilt, and which way? Tilting of the normal is curvature.",
                "Orthogonal parameters (F = 0) make the algebra shorter. They do not make the surface flat.",
            ],
            "technical": "".join([
                _p("r_x = (1, 0, 0) and r_phi = (0, R cos phi, -R sin phi). Then"),
                _eq("E = r_x · r_x = 1,    F = r_x · r_phi = 0,    G = r_phi · r_phi = R^2"),
                _p("The first fundamental form is ds squared = E dx squared + 2 F dx dphi + G dphi squared. For R = 4 m, G = 16 square metres. The length of a hoop from phi = 0 to phi = pi/2 at fixed x is the integral of sqrt(G) dphi, which is R pi / 2."),
                _p("Differentiate again: r_phi phi = (0, -R sin phi, -R cos phi). With n = (0, sin phi, cos phi), the hoop coefficient is n · r_phi phi = -R. Call it g. For R = 4 m, g = -4 m."),
                _eq("kappa_phi = g / G = -R / R^2 = -1/R"),
                _p("That is -0.25 per metre, the same kappa_2 as Lesson 01. Reversing n reverses g and kappa_phi. E and G do not change."),
            ]),
            "engineering": [
                "Element Jacobians are discrete versions of this metric. A bad parameter spacing makes long, thin elements even when the surface is smooth. Lesson 10 and the mesh laboratory compute that spacing directly.",
                "Do not insert E, F, G into a stress table. They are geometry.",
            ],
            "worked": [
                "R = 4 m. E = 1, F = 0, G = 16 m squared, g = -4 m, kappa_phi = -0.25 per metre. The integral check: a quarter hoop has length 4 * pi / 2 = 2 pi metres, about 6.28 m.",
            ],
            "python": ["<a href=\"../exercises/curvature.py\">curvature.py</a> prints G and g. The page does not run it."],
            "lab_name": "Open the parametric surface laboratory",
            "practice": [
                "Compute G and g at R = 4 m and state the units.",
                "Explain why F = 0 does not mean zero curvature.",
                "Say which coefficients flip when the normal flips.",
            ],
            "checks": _num("What is G for the R = 4 m cylinder, in square metres?", "cyl_first_g_m2", "1e-9", "2")
            + _choice("The normal is reversed. Which quantity changes sign?", "kappa", [
                ("kappa", "The second form follows the normal.", "kappa_phi"),
                ("G", "G is a dot product of tangents.", "G"),
                ("E", "E is r_x · r_x.", "E"),
            ]),
            "mistakes": [
                "Calling E, F, and G stresses.",
                "Dividing g by R instead of by G and still quoting -0.25.",
                "Dropping the sign of g.",
            ],
            "research": ["A fitted surface used after form-finding has its own metric. It is not automatically the network you solved. That warning is Lesson 09."],
            "summary": ["Lengths come from the first fundamental form. Normal curvature comes from the second divided by the first. The teaching numbers are G = 16 m squared and g = -4 m."],
            "next": "Lesson 03 places a thickness on this reference surface and says what the thin-shell idealisation drops.",
        },
    ] + _rest()


def _rest():
    from lesson_rest import REST
    return REST
