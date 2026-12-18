"""Lesson text for Course 12. Numbers come from the classroom snapshot."""

from academy_opt.classroom import snapshot

S = snapshot()


def num(key: str, digits: int = 4) -> str:
    text = f"{float(S[key]):.{digits}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def paras(*items: str) -> str:
    return "\n".join(f"<p>{item}</p>" for item in items)


def table(rows: list[tuple[str, str, str]]) -> str:
    body = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (
        "<table><thead><tr><th>Symbol</th><th>Meaning</th><th>Unit</th></tr></thead><tbody>"
        + body
        + "</tbody></table>"
    )


def form(source: str, label: str, tol: str, digits: str) -> str:
    return f"""<form data-check="numeric" data-source="{source}" data-tol="{tol}" data-digits="{digits}">
        <label>{label} <input name="answer" inputmode="decimal"></label>
        <button type="submit">Check</button>
        <p class="check-result" role="status"></p>
      </form>"""


def choice(legend: str, correct: str, options: list[tuple[str, str, str]]) -> str:
    labels = []
    for value, why, label in options:
        labels.append(f'<label><input type="radio" name="answer" value="{value}" data-why="{why}"> {label}</label>')
    return (
        f'<form class="check" data-check="choice" data-correct="{correct}"><fieldset><legend>{legend}</legend>'
        + "".join(labels)
        + '</fieldset><button type="submit">Check</button><p class="check-result" role="status"></p></form>'
    )


def bodies() -> list[dict]:
    stress = num("stress_MPa", 6)
    carbon = num("carbon_kgco2e", 4)
    deflect = num("deflection_mm", 6)
    mass = num("mass_kg", 4)
    self_w = num("self_weight_N_per_m", 5)
    moment = num("moment_kNm", 6)
    scaled_b = num("scaled_b", 4)
    scaled_d = num("scaled_d", 6)
    slope = num("slope_MPa_per_m", 6)
    fd = num("finite_difference_MPa_per_m", 6)
    gap = num("slope_gap_MPa_per_m", 8)
    step = num("gradient_step_x", 4)
    mean = num("mc_mean_MPa", 6)
    q90 = num("mc_quantile90_MPa", 6)
    exceed = num("mc_exceedance", 6)
    gp_mean = num("gp_mean_MPa", 6)
    gp_std = num("gp_std_MPa", 6)
    gp_err = num("gp_abs_error_MPa", 6)
    gp_out = num("gp_std_outside_MPa", 6)
    random_r2 = num("random_r2", 6)
    grouped_r2 = num("grouped_r2", 4)
    cover = num("coverage", 4)
    covered = num("covered_count", 0)
    false_safe = num("false_safe_count", 0)
    false_cons = num("false_conservative_count", 0)
    ucb = num("ucb_MPa", 6)
    front = num("nondominated_count", 0)
    return [
        {
            "stand": "Optimisation is a decision with an objective, a feasible set, and a check. A folder of plots is not yet that decision.",
            "objectives": [
                "Separate a parametric study from an optimisation.",
                "Name the objective, the variables, and the evidence.",
                "Refuse a claim that the best of a handful of runs is the optimum.",
            ],
            "previous": ["Courses 01 to 11. A beam stress and a carbon factor are enough to begin. No optimality theory is assumed yet."],
            "intuition": [
                "A designer changes a beam until it looks acceptable. That search becomes an optimisation when the improvement is named, the limits are named, and the chosen beam is checked on the model that will be believed.",
                "The classroom beam is deliberately simple so the decision is visible. The diagrid canopy is the later case where the believable model is expensive and a surrogate only proposes.",
            ],
            "technical": paras(
                "Write the decision as minimise f(x), with x the design variables. A constraint g(x) at most 0 rejects a point. An equality h(x) = 0 pins a point to a surface. If you have not written f, you have a survey.",
                "For the reference steel beam, breadth 0.12 m and depth 0.30 m, span 6 m, the snapshot carbon is "
                + carbon
                + " kgCO2e and the peak stress is "
                + stress
                + " MPa. Those two numbers can be objectives or checks. The role is a choice. The number is not.",
                "Evidence is the independent evaluation that the chosen x really has the f you claimed. In this course that evaluation is the beam formula. In the diagrid study it is an OpenSees analysis. A plot of surrogate means is not that evidence.",
            ),
            "engineering": [
                "The beam is simply supported, rectangular, and elastic. Live load is 40 kN/m. Self-weight is added. Nothing here is a code combination.",
                "Pathway 08 is partly open. Course 12 is published. The path is partly open. The course does not claim a completed optimisation programme.",
            ],
            "worked": [
                f"Reference section: mass {mass} kg, self-weight {self_w} N/m, peak moment {moment} kNm, stress {stress} MPa, deflection {deflect} mm, A1-A3 carbon {carbon} kgCO2e. The carbon boundary is the steel of this one beam.",
            ],
            "python": [
                "response in academy_opt.beam returns the same dictionary. The page does not run that file. The JavaScript twin is js/opt.js.",
            ],
            "practice": [
                "Say whether carbon is your objective or your reported consequence, and why.",
                "Name one output you would not optimise even though the beam formula can compute it.",
            ],
            "checks": form("carbon_kgco2e", "Reference A1-A3 beam carbon, in kgCO2e.", "1e-2", "2")
            + choice(
                "A table of twenty stresses, with no stated objective, is which object?",
                "survey",
                [
                    ("survey", "A survey has results and no decision rule.", "A parametric survey."),
                    ("optimum", "An optimum needs an objective and a feasible set.", "The optimum."),
                    ("proof", "A table is not a proof of safety.", "A safety proof."),
                ],
            ),
            "mistakes": [
                "Calling the smallest stress in an unsorted batch the optimum.",
                "Treating a browser mark as evidence that a design was checked.",
            ],
            "research": [
                "The diagrid search minimises a predicted carbon intensity and negative span, then re-runs OpenSees on shortlisted points. Course 12 teaches the distinction. It does not rerun that search.",
            ],
            "summary": ["An optimisation names the decision, the objective, the constraints, and the model that will check the winner."],
            "next": "The next lesson writes the variables, the objectives, and the constraints for this beam.",
        },
        {
            "stand": "A design variable is a choice. An objective is what the choice tries to improve. A constraint can reject the choice.",
            "objectives": [
                "Write minimise f(x) with inequalities and equalities.",
                "Compute the reference stress from moment, section modulus, and the closed form.",
                "Mark one infeasible section.",
            ],
            "previous": ["Lesson 00 and the bending formula sigma = M y / I."],
            "intuition": [
                "Breadth and depth are choices a fabricator could make. The live load is not, unless the brief really lets you change the use of the room. Stress can be something you minimise, or a wall the design may not cross. Those are different problems.",
            ],
            "technical": paras(
                "The problem is minimise f(x) subject to g_i(x) at most 0 and h_j(x) = 0. For this beam, x = (b, d) in metres. There is no equality. Two inequalities use classroom limits, not code allowables.",
                "The line load is w = q + rho g b d. rho is 7850 kg/m3, g is 9.80665 m/s2, and q is 40000 N/m. The peak moment on a simple span is M = w L^2 / 8. The second moment is I = b d^3 / 12. The peak stress uses y = d/2, so sigma = M y / I = 0.75 w L^2 / (b d^2). Deflection is 5 w L^4 / (384 E I), positive downward, with E = 200 GPa.",
                "g1 = sigma - 120 MPa. g2 = delta - L/250. L/250 is 24 mm. Feasible means both g values are at most zero. Carbon C = rho b d L times 1.55 kgCO2e/kg. The 1.55 is the steel factor shared with the diagrid carbon module. The boundary here is this beam only.",
            )
            + table([
                ("b, d", "Breadth and depth", "m"),
                ("w", "Live load plus self-weight", "N/m"),
                ("sigma", "Peak bending stress", "MPa"),
                ("delta", "Midspan deflection", "mm"),
                ("C", "A1-A3 fossil carbon of the beam steel", "kgCO2e"),
            ]),
            "engineering": [
                f"At b = 0.12 m and d = 0.30 m, sigma = {stress} MPa and delta = {deflect} mm. Both classroom limits hold. At b = 0.08 m and d = 0.16 m the stress limit does not.",
                "Carbon and stress are both minimised in the later project. They are not collinear: the absolute cosine of their finite-difference gradients at the reference section is below 0.98.",
            ],
            "worked": [
                f"Self-weight is rho g b d = {self_w} N/m. Moment is {moment} kNm. The closed form and M y / I agree to the unit-test tolerance of 1e-9 MPa. Carbon is mass {mass} kg times 1.55 = {carbon} kgCO2e.",
            ],
            "python": [
                "peak_stress_MPa, deflection_m, and carbon_kgco2e live in academy_opt.beam. inequality in academy_opt.constraints returns the two g values. The page does not run them.",
            ],
            "practice": [
                "Write g1 and g2 for the reference section and say which sign means feasible.",
                "Explain why the live load is a parameter in this course rather than a design variable.",
            ],
            "checks": form("stress_MPa", "Reference peak stress, in MPa.", "1e-3", "3")
            + choice(
                "A classroom stress limit is which object?",
                "constraint",
                [
                    ("constraint", "It can reject a section.", "A constraint, once you write it as g at most 0."),
                    ("variable", "Breadth and depth are the variables.", "A design variable."),
                    ("code", "The number 120 was chosen for the classroom.", "A confirmed code allowable."),
                ],
            ),
            "mistakes": [
                "Dropping self-weight and still calling w the total line load.",
                "Treating 120 MPa or L/250 as a clause you have confirmed. You have not.",
            ],
            "research": [
                "The diagrid problem has five design variables and two inequalities written on upper confidence bounds, not on the raw OpenSees output. Lesson 19 returns to that file.",
            ],
            "summary": ["Write x, f, and g before you run a search. Keep the units on every term."],
            "next": "The next lesson maps the box of breadth and depth onto a unit square, and puts the metres back afterwards.",
        },
        {
            "stand": "A numerical method sees numbers. If one variable is in metres and another is in millimetres, a step of 0.1 is not the same kind of move.",
            "objectives": [
                "Map a bound interval onto the unit interval and invert the map.",
                "Say why a poor scale hurts a step or a kernel length.",
                "Keep the beam formula in physical units.",
            ],
            "previous": ["Lesson 01 and the bounds 0.08 m to 0.24 m and 0.16 m to 0.55 m."],
            "intuition": [
                "Depth spans more than twice the range of breadth. A Gaussian-process length of 1, applied to raw metres, means something different for each variable. Scaling first makes the length a fraction of each range. The beam still wants metres.",
            ],
            "technical": paras(
                "For a variable with lower bound L and upper bound U, the unit coordinate is u = (x - L) / (U - L). The inverse is x = L + u (U - L). Breadth 0.12 m sits at u = (0.12 - 0.08) / (0.24 - 0.08) = 0.25. Depth 0.30 m sits at (0.30 - 0.16) / (0.55 - 0.16) = 0.14 / 0.39.",
                "The snapshot stores those two coordinates as scaled_b = "
                + scaled_b
                + " and scaled_d = "
                + scaled_d
                + ". Any stress calculation must invert them first. A coordinate of 0.25 is not a breadth of 0.25 m.",
                "Nondimensional stress, sigma divided by 120 MPa, is a second and separate scaling. It changes the objective seen by a weighted sum. It does not change the physical stress. Report the physical value next to any scaled objective.",
            ),
            "engineering": [
                "The project standardises the scaled inputs again inside scikit-learn's StandardScaler, fit on the training rows of each fold. That second scaling is statistical. It is not a unit conversion, and it must be refit inside each fold rather than on the whole table before the split.",
                "The browser design explorer draws the physical box. It does not draw the unit square as if it were metres.",
            ],
            "worked": [
                f"Forward: b = 0.12 m gives u_b = {scaled_b}. Inverse: 0.08 + {scaled_b} * 0.16 = 0.12 m. The stress at that restored section is {stress} MPa.",
            ],
            "python": [
                "scale_unit, to_unit_square, and from_unit_square live in academy_opt.design_space and academy_opt.classroom. require_inside raises BeamInputError outside the box.",
            ],
            "practice": [
                "Convert depth 0.55 m to the unit interval and back.",
                "Say what a kernel length of 1 means if you forget to scale depth from millimetres.",
            ],
            "checks": form("scaled_b", "Unit-interval coordinate of breadth 0.12 m.", "1e-9", "4")
            + choice(
                "After scaling, which numbers enter the beam formula?",
                "metres",
                [
                    ("metres", "The formula is written in metres and newtons.", "The physical breadth and depth, in metres."),
                    ("unit", "The unit interval is an optimiser coordinate.", "The unit-interval coordinates."),
                    ("either", "The formula is not invariant to that substitution.", "Either, because scaling is only cosmetic."),
                ],
            ),
            "mistakes": [
                "Reporting an optimum in unit coordinates with no inverse map.",
                "Fitting a scaler on the full dataset and then claiming a fair holdout.",
            ],
            "research": [
                "The diagrid surrogate standardises features inside each GroupKFold fold and again for the full-data refit. The search sees scaled features. The OpenSees model sees metres and square millimetres.",
            ],
            "summary": ["Scale for the numerical method. Invert the scale before a physical formula or a reported dimension."],
            "next": "The next lesson finds a minimum of a function of one variable, and says when a stationary point is not enough.",
        },
        {
            "stand": "A stationary point is where the slope is zero. It is a minimum only when the function turns upwards, and only for the function you actually wrote.",
            "objectives": [
                "Differentiate a quadratic and apply the second-derivative test.",
                "Locate the minimum of (x - 0.4)^2.",
                "Keep this coordinate distinct from a beam dimension.",
            ],
            "previous": ["A first derivative and the idea of a local bowl. Lesson 02 is useful, not required, for this one-variable picture."],
            "intuition": [
                "On a smooth hill, a ball stops where the ground is level. It stays only if the ground curves up. A level ledge on the side of a constraint is a different story, saved for the KKT lesson.",
            ],
            "technical": paras(
                "Let f(x) = (x - 0.4)^2. Then f'(x) = 2(x - 0.4) and f''(x) = 2. Set the first derivative to zero: x = 0.4. Because f'' is positive, the stationary point is a local minimum. The second derivative never changes sign, so there is no other stationary point and the local minimum is global for this unconstrained quadratic.",
                "This x is a teaching coordinate. It is not a depth in metres. The snapshot name quadratic_minimizer is 0.4 for that reason.",
                "A structural objective is rarely this kind. Beam stress falls as depth grows, then self-weight pushes back, and constraints cut the box. A zero slope inside the box would still have to be checked against the bounds.",
            ),
            "engineering": [
                "Use the quadratic to learn the test. Do not publish its minimiser as a section size. The beam objectives are carbon and stress, evaluated in academy_opt.objectives.",
                "If a constraint removes x = 0.4, the second-derivative test at 0.4 no longer describes the constrained problem.",
            ],
            "worked": [
                "f(0.4) = 0. f(0.1) = 0.09. f'(0.1) = -0.6, so the function is still decreasing at 0.1 and the minimum is to the right. That fact is reused by the gradient lesson.",
            ],
            "python": [
                "The snapshot key quadratic_minimizer is the constant 0.4. gradient_step in academy_opt.classroom takes one step on the same function. The page does not run it.",
            ],
            "practice": [
                "Repeat the test for f(x) = -(x - 0.4)^2 and say what the stationary point is.",
                "Explain why a zero derivative at a bound needs a different argument.",
            ],
            "checks": form("quadratic_minimizer", "Unconstrained minimiser of (x - 0.4)^2.", "1e-12", "2")
            + choice(
                "A positive second derivative at a stationary point supports which conclusion?",
                "min",
                [
                    ("min", "The slope is increasing, so the graph turns up.", "A local minimum."),
                    ("max", "A maximum needs the opposite curvature.", "A local maximum."),
                    ("global", "The test is local unless you add a further argument, as on this quadratic.", "Automatically the global minimum of every engineering function."),
                ],
            ),
            "mistakes": [
                "Calling every stationary point a minimum.",
                "Giving the answer 0.4 m. This coordinate has no metre unit.",
            ],
            "research": [
                "A Gaussian-process mean can have many basins. One stationary point of that mean is not the diagrid Pareto set, which is a set of compromises rather than a single bowl.",
            ],
            "summary": ["Set the first derivative to zero, then use the second derivative, and say whether a constraint has already cut that point away."],
            "next": "The next lesson approximates a slope when the closed form is inconvenient, and checks the step size.",
        },
        {
            "stand": "A finite difference audits a derivative. The step is part of the answer. A noisy structural solver can make a tiny step meaningless.",
            "objectives": [
                "Write a central difference and its leading truncation.",
                "Compare it with the analytical depth slope of the beam.",
                "Choose a step for a smooth function and refuse it for a noisy one.",
            ],
            "previous": ["Lesson 03 and the stress formula from lesson 01."],
            "intuition": [
                "Rise over run is a slope if the run is small enough for the curve you have, and large enough that you are not subtracting two almost equal noisy numbers. The beam formula is smooth. A contact solver may not be.",
            ],
            "technical": paras(
                "The central difference is (f(x+h) - f(x-h)) / (2h). The Taylor series cancels the odd terms, so the leading error is proportional to h^2 f''' if that derivative exists. A forward difference keeps an error proportional to h. Halving h does not help if roundoff already dominates the subtraction.",
                "At the reference section the analytical depth slope of stress is "
                + slope
                + " MPa per metre. The central difference at h = 1e-4 m is "
                + fd
                + " MPa per metre. The absolute gap is "
                + gap
                + " MPa per metre, and the unit test requires the relative gap to stay below 1e-6.",
                "The negative sign is the engineering content: a small increase in depth reduces bending stress at this section, even after self-weight increases. The same sign need not hold in a different regime, for example if self-weight dominated a very deep solid.",
            ),
            "engineering": [
                "Prefer the analytical slope as the reference when you have it, and let the difference audit the implementation. When the only model is a solver, the difference is the slope, and the step must be chosen against that solver's noise.",
                "The sensitivity laboratory draws absolute slopes so the larger bar is visible. The readout keeps the sign.",
            ],
            "worked": [
                f"h = 0.0001 m, reference depth 0.30 m. Both neighbouring depths stay positive, which the function requires. Gap {gap} MPa per metre. That gap is a check of the derivative, not a new load effect.",
            ],
            "python": [
                "stress_depth_slope_MPa_per_m and central_difference_MPa_per_m live in academy_opt. sensitivity.depth_sensitivity returns both and the relative gap.",
            ],
            "practice": [
                "Recompute the central difference with h = 0.05 m in the laboratory's spirit and say whether you still trust it.",
                "Explain the failure mode if the solver stress jitters by 1 MPa.",
            ],
            "checks": form("finite_difference_MPa_per_m", "Central-difference depth slope at the reference section, in MPa per metre.", "1e-3", "3")
            + choice(
                "The step h in a finite difference is which kind of choice?",
                "numerical",
                [
                    ("numerical", "It controls truncation and roundoff.", "A numerical choice that can ruin the slope."),
                    ("physical", "The beam depth is physical. h is not a design change you would build.", "A physical design variable."),
                    ("free", "Too large and too small both fail, for different reasons.", "A free parameter with no consequence."),
                ],
            ),
            "mistakes": [
                "Reporting a slope without h.",
                "Taking a forward difference through a kink, such as a constraint that switches on, and calling it the derivative.",
            ],
            "research": [
                "The diagrid optimiser records a constitutive tangent check of niti_update with step 1e-7. That check is not the frame analysis and not this beam slope.",
            ],
            "summary": ["Match an analytical slope when you have one. Publish the step. Do not export a smooth-function step into a noisy solver without a new check."],
            "next": "The next lesson takes one gradient step and shows why a short step is not a minimum.",
        },
        {
            "stand": "Gradient descent walks downhill. The step length decides whether it arrives, crawls, or steps over the bowl.",
            "objectives": [
                "Write one gradient step and evaluate it on the quadratic.",
                "Distinguish a fixed step from an exact line search.",
                "State a stopping rule that is not 'the loop ended'.",
            ],
            "previous": ["Lessons 03 and 04. The derivative of (x - 0.4)^2."],
            "intuition": [
                "Face downhill and take a step. Too short, and you are still on the slope. Too long, and you are up the other side. On a long thin valley the same step length is short in one direction and long in another. Scaling, from lesson 02, is how you avoid that accident.",
            ],
            "technical": paras(
                "The iteration is x_new = x - eta f'(x), with eta the step size. For f(x) = (x - 0.4)^2, f'(x) = 2(x - 0.4). Start at 0.1 with eta = 0.2. The slope is -0.6. The step moves by 0.12. The new coordinate is 0.22, which the snapshot stores as gradient_step_x.",
                "The slope at 0.22 is 2(0.22 - 0.4) = -0.36. It is not zero. A stopping test on the gradient, or on the change in f, has not fired. Stopping because one iteration finished is not convergence.",
                "An exact line search minimises f along the downhill direction. From 0.1 the downhill direction is +0.6. The step length 0.5 lands on 0.4, the minimum, because the function is quadratic. A shorter trial length of 1/3 lands on 0.3. The snapshot stores that trial as line_search_x = 0.3. It is a trial point, not the exact minimiser. The exact minimiser remains 0.4.",
            ),
            "engineering": [
                "Beam stress is not this quadratic. A gradient on carbon and a gradient on stress point different ways. A single descent direction needs a stated combination, or a multi-objective method that does not collapse them.",
                "Ill-conditioning is why the unit-interval scaling exists. This one-dimensional picture hides it on purpose.",
            ],
            "worked": [
                f"Start 0.1, eta 0.2, slope -0.6, next point {step}. f falls from 0.09 to (0.22 - 0.4)^2 = 0.0324. The minimum value is 0, at x = 0.4.",
            ],
            "python": [
                "gradient_step(start, rate, centre) in academy_opt.classroom is the update. The laboratory uses the same arithmetic in JavaScript. It does not run a library optimiser.",
            ],
            "practice": [
                "Take the second step from 0.22 with the same eta and say whether you have reached 0.4.",
                "Explain why eta = 1 on this function jumps past the minimum.",
            ],
            "checks": form("gradient_step_x", "Coordinate after one step from 0.1 with eta 0.2.", "1e-9", "4")
            + choice(
                "A step that reduces f is which statement?",
                "descent",
                [
                    ("descent", "The value fell. The slope may still be nonzero.", "Evidence of descent, not of optimality."),
                    ("optimal", "Optimality needs a stationarity or KKT argument.", "Proof of the global minimum."),
                    ("feasible", "This quadratic had no constraint.", "Proof that a structural constraint is satisfied."),
                ],
            ),
            "mistakes": [
                "Equating a finished loop with a zero gradient.",
                "Calling the trial point 0.3 the exact line-search minimum. The exact search lands at 0.4.",
            ],
            "research": [
                "NSGA-II does not follow this one-dimensional step. It evolves a population. The quadratic is here so the step-size idea is visible before that algorithm.",
            ],
            "summary": ["Publish the start, the step size, and the gradient that remains. A decrease is not a minimum."],
            "next": "The next lesson puts a bound in the way and reads the multiplier as a rate of improvement.",
        },
        {
            "stand": "At a constrained minimum the objective's desire to improve is balanced by the constraints that are actually holding the design.",
            "objectives": [
                "Draw a bound and see why the unconstrained minimum can be illegal.",
                "Compute one multiplier from stationarity.",
                "Say what complementary slackness adds.",
            ],
            "previous": ["Lesson 03. A feasible set from lesson 01 helps, but the worked example is one-dimensional on purpose."],
            "intuition": [
                "You want to walk left, and a wall stops you. The push from the wall is the multiplier. If you are standing away from the wall, the wall pushes nothing. That is the geometry behind complementary slackness. Memorising four lines without the wall does not teach the condition.",
            ],
            "technical": paras(
                "Minimise f(x) = (x + 1)^2 subject to x at least 0. Write the inequality as g(x) = -x at most 0. Stationarity is written as 2(x + 1) - lambda = 0, so lambda is the push of the bound.",
                "The unconstrained minimum is x = -1, where f' = 0, and it is infeasible. On x at least 0 the best point is the bound x = 0. Stationarity then gives lambda = 2. The snapshot stores kkt_multiplier = 2. The constraint value is zero, so the product lambda times g is zero.",
                "If the minimum were at x = 1 for a different objective, the bound would be inactive, lambda would be zero, and the ordinary derivative would vanish by itself. A nonzero multiplier on a loose constraint is not a KKT point.",
            ),
            "engineering": [
                "For the beam, an active stress constraint means the design wants lower stress and the 120 MPa wall is what stops it. The multiplier would say how much the objective cares about loosening that wall. The course does not solve the full beam KKT system. The one-dimensional wall is the idea.",
                "A feasible beam that sits comfortably inside both limits has inactive constraints. Its multipliers, in this sense, are zero. Improving it further is then about the objective, not about the wall.",
            ],
            "worked": [
                "At x = 0, f = 1. At the infeasible point x = -1, f = 0. The wall costs 1 in objective value relative to the illegal point. lambda = 2 matches 2(x + 1) at x = 0. This lambda is not a stress and not a carbon.",
            ],
            "python": [
                "kkt_bound_multiplier in academy_opt.classroom returns 2. It does not call a constrained solver. The feasible-region laboratory shows the beam box, which is a different geometry with two inequalities.",
            ],
            "practice": [
                "Change the objective to (x - 1)^2 with the same bound and give the new lambda.",
                "Explain complementary slackness for a beam that uses only 80 MPa of a 120 MPa limit.",
            ],
            "checks": form("kkt_multiplier", "Multiplier at the bound for the worked example.", "1e-12", "1")
            + choice(
                "An inactive inequality at a KKT point has which multiplier?",
                "zero",
                [
                    ("zero", "The constraint is not pushing.", "Zero."),
                    ("any", "A nonzero multiplier on a loose constraint breaks the condition.", "Whatever the solver prints."),
                    ("two", "Two belongs to the active example, not to every constraint.", "Always 2."),
                ],
            ),
            "mistakes": [
                "Reciting stationarity, primal feasibility, dual feasibility, and slackness with no picture.",
                "Treating lambda = 2 as a property of the beam.",
            ],
            "research": [
                "The diagrid search enforces screens inside the optimiser as inequalities on upper confidence bounds. A later OpenSees check can still reject the point. KKT on the surrogate problem is not KKT on the OpenSees problem.",
            ],
            "summary": ["The multiplier belongs to an active wall. A loose constraint contributes nothing. The conditions describe the written problem only."],
            "next": "The next lesson asks where to spend expensive evaluations before any optimum is claimed.",
        },
        {
            "stand": "A design of experiments spends evaluations on purpose. Four corners show extremes. A space-filling sample looks inside the box. Neither is free.",
            "objectives": [
                "Count a two-level factorial.",
                "State what a Latin hypercube guarantees and what it does not.",
                "Record the seed and the count with the table.",
            ],
            "previous": ["The design box from lesson 02. The cost of one structural evaluation."],
            "intuition": [
                "If each analysis takes hours, you cannot try every depth. You choose a small set that will still teach the model. Corners are honest about extremes and blind to a bend in the middle. A stratified sample fills the margins and can still cluster in the square.",
            ],
            "technical": paras(
                "A full factorial at two levels of k variables has 2^k runs. For breadth and depth, k = 2, so the count is 4. The classroom corners are (0.10 m, 0.20 m), (0.10 m, 0.45 m), (0.18 m, 0.20 m), and (0.18 m, 0.45 m). The snapshot factorial_count is 4.",
                "A Latin hypercube in d = 2 places one point in each equal stratum of each variable. The project draws 32 points with SciPy, seed 12, then maps the unit square onto the beam bounds. A different seed is a different design. The construction does not maximise the minimum distance.",
                "The browser sampler is a smaller classroom stratified generator with its own recurrence. The page says it is not SciPy. Do not quote a browser spacing as the project hypercube.",
            ),
            "engineering": [
                "Each project row stores the beam response, not a surrogate prediction. The surrogate is trained afterwards. Generating the table by querying the surrogate would be circular.",
                "The diagrid study uses a five-dimensional Latin hypercube of 80 designs, seed 42, then two fuse analyses each. That is a different design. The number 80 in the classroom snapshot cites that row count. It is not the beam table.",
            ],
            "worked": [
                "Four factorial runs cannot see a response that peaks in the centre of the box. Thirty-two hypercube runs can see more and can still miss a thin ridge. The seed 12 table is reproducible only if the SciPy version and the mapping stay the same. The results file is the record of the run you actually did.",
            ],
            "python": [
                "factorial_corners and latin_hypercube live in academy_opt.sampling. build_dataset writes data/beam_doe.csv. The page does not run SciPy.",
            ],
            "practice": [
                "Add a third two-level factor and give the new factorial count.",
                "Explain why a hypercube seed belongs in the report next to the figure.",
            ],
            "checks": form("factorial_count", "Number of runs in the two-variable, two-level factorial.", "1e-12", "0")
            + choice(
                "A Latin hypercube guarantees which property?",
                "margins",
                [
                    ("margins", "Each variable is stratified.", "One point in each one-dimensional stratum."),
                    ("distance", "Minimum distance is a different design criterion.", "A maximum minimum distance."),
                    ("optimum", "The sample is not an optimisation.", "That the best point in the sample is optimal."),
                ],
            ),
            "mistakes": [
                "Calling four corners a space-filling design.",
                "Quoting the browser sample as the SciPy hypercube.",
            ],
            "research": [
                "dataset.py builds the 80 diagrid designs with qmc.LatinHypercube of dimension 5. Divisions are then snapped to a discrete set. The continuous draw is not the built division.",
            ],
            "summary": ["Write the design, the count, and the seed. Say which feature of the response the design cannot see."],
            "next": "The next lesson asks which variable moves the response, locally and then across the box.",
        },
        {
            "stand": "A local slope is a tangent at one design. A global sensitivity is a statement about variation across a range, and it needs a distribution before it becomes a percentage.",
            "objectives": [
                "Read the sign of a local stress slope.",
                "Refuse to call that slope a global index.",
                "State the assumption a variance-based index needs.",
            ],
            "previous": ["Lesson 04 for the derivative. Lesson 07 for the idea of a range."],
            "intuition": [
                "At a stocky beam, depth may dominate stress. At a very shallow beam, breadth and depth can trade differently because self-weight and section modulus do not scale the same way. One arrow at one point is not a ranking for the whole catalogue.",
            ],
            "technical": paras(
                "The local sensitivity of stress to depth at the reference section is the derivative computed in lesson 04: "
                + slope
                + " MPa per metre. The breadth derivative is a different number, shown as the cyan bar in the laboratory. Both are partial derivatives with the other variable held fixed.",
                "A variance-based index writes the output variance as a sum of contributions from each input, under a stated input distribution. Without that distribution the percentage is undefined. The course does not compute a Sobol index. The uniform live-load box in the next lessons is a distribution for a load, not a distribution for breadth and depth.",
                "Interaction means the depth slope itself depends on breadth. A factorial can see a two-level interaction. It cannot see a slope that changes sign between the corners.",
            ),
            "engineering": [
                "Use the local slope to decide a finite-difference step and to understand one section. Use a designed sample, not a single derivative, before you claim that depth matters more than breadth everywhere.",
                "Screening a surrogate on the wrong output is the same mistake at one remove. A sensitive carbon model does not certify a drift model.",
            ],
            "worked": [
                f"Reference slopes use h = 1e-4 m. Depth slope {slope} MPa per metre. The negative sign means stress falls as depth grows at this point. The laboratory recomputes both bars when you move the section, which is the demonstration that the ranking is local.",
            ],
            "python": [
                "depth_sensitivity in academy_opt.sensitivity returns the analytical slope, the central difference, and the gaps. The laboratory differentiates numerically in JavaScript at the section you set.",
            ],
            "practice": [
                "Move the laboratory to a shallow depth and say whether the depth bar remains the larger one.",
                "Write the sentence that would be required before you reported a variance percentage.",
            ],
            "checks": form("slope_MPa_per_m", "Analytical depth slope of stress at the reference section, in MPa per metre.", "1e-3", "3")
            + choice(
                "A variance-based sensitivity percentage requires which extra object?",
                "distribution",
                [
                    ("distribution", "Variance is taken under a distribution.", "A stated distribution of the inputs."),
                    ("slope", "A slope is local and has no percentage by itself.", "Only the local derivative."),
                    ("seed", "A seed repeats a sample. It does not define a variance decomposition.", "Only a random seed."),
                ],
            ),
            "mistakes": [
                "Ranking variables for the whole box from one reference section.",
                "Publishing a Sobol percentage you did not compute.",
            ],
            "research": [
                "The diagrid features include span, rise ratio, divisions, glulam depth, and fuse area. A strong carbon fit does not rank those variables for residual drift. The residual target is the one with a negative NiTi R2 in the artifact.",
            ],
            "summary": ["Say where the slope was taken. Do not promote it to a global index without a distribution and a sample."],
            "next": "The next lesson names the kinds of uncertainty before any random number is drawn.",
        },
        {
            "stand": "Uncertainty is not one thing. A load that varies, a constant you do not know, a wrong equation, and a noisy solver ask for different remedies.",
            "objectives": [
                "Separate aleatory variability from epistemic uncertainty.",
                "Place parameter error, measurement error, model-form error, and numerical error.",
                "Match the classroom live-load box to the right label.",
            ],
            "previous": ["A beam response from lesson 01. No probability course is assumed."],
            "intuition": [
                "If you weighed the same steel bar tomorrow and the reading scattered, that is one kind of trouble. If the formula ignores shear deflection, more weighings of the bar will not fix the formula. Sampling and modelling answer different complaints.",
            ],
            "technical": paras(
                "Aleatory variability is scatter treated as inherent in the phenomenon, given the model. Epistemic uncertainty is a lack of knowledge, and in principle more information could shrink it. The split is a modelling choice, not a property you can see in one number.",
                "Parameter uncertainty leaves the equation fixed and scatters an input. Measurement error scatters the observation you compare against. Model-form uncertainty means a different equation might be the right one. Numerical error is the gap between the mathematical model and the computed number: a finite-difference step, a solver tolerance, a unit mistake.",
                "The classroom Monte Carlo scatters the live load and keeps the beam equation. That is an assumed parameter uncertainty. It does not quantify model form. The self-weight at the reference section, "
                + self_w
                + " N/m, is deterministic in that study. It is not the uncertain input.",
            ),
            "engineering": [
                "A Gaussian-process predictive variance is uncertainty about the surrogate's latent function. It is not, by itself, any of the six labels until you say which error it is standing in for. In this course it stands in for not having evaluated the beam everywhere. It is not material variability.",
                "The diagrid seismic input is a generated motion at 0.40 g with seed 101. Changing the seed would be a different demand. The stored campaign does not sample that seed.",
            ],
            "worked": [
                "Label the classroom pieces: the uniform live-load box is parameter uncertainty under an assumption; the choice of Euler-Bernoulli beam theory instead of a shear-deformable beam is model form; the gap between the analytical slope and the central difference is numerical error; a real coupon of E would bring measurement error, and this course has no coupon.",
            ],
            "python": [
                "KINDS in academy_opt.uncertainty lists the six names. The Monte Carlo function does not claim to cover all six.",
            ],
            "practice": [
                "Give one change that reduces epistemic uncertainty and one change that only redraws aleatory scatter.",
                "Say which label a mesh-convergence study belongs to.",
            ],
            "checks": form("self_weight_N_per_m", "Reference self-weight, in N/m. It is not the random input.", "1e-3", "3")
            + choice(
                "Ignoring shear deflection in the beam formula is which uncertainty?",
                "model",
                [
                    ("model", "The equation itself is the choice.", "Model-form uncertainty."),
                    ("aleatory", "Aleatory scatter would remain inside one equation.", "Aleatory variability of depth."),
                    ("measurement", "No deflection was measured.", "Measurement error."),
                ],
            ),
            "mistakes": [
                "Calling every band of a Gaussian process a material safety factor.",
                "Drawing more live-load samples to repair a wrong equation.",
            ],
            "research": [
                "OpenSees numerical convergence, the 1800-step seismic requirement, is a numerical check. It is not a statement that the ground motion is the site motion.",
            ],
            "summary": ["Name the uncertainty before you sample. A sample answers only the uncertainty you put into the draw."],
            "next": "The next lesson pushes the live-load box through the stress formula and reads a quantile with its sample size.",
        },
        {
            "stand": "Monte Carlo pushes input draws through the model. The output is a sample, not a reliability index, until the distribution and the sample size can carry that claim.",
            "objectives": [
                "Propagate a uniform live-load box through the beam stress.",
                "Compute a mean, an empirical quantile, and an exceedance fraction.",
                "Keep the seed and the sample size next to the fraction.",
            ],
            "previous": ["Lesson 09. The stress formula. A sorted list."],
            "intuition": [
                "Shake the load, recompute the stress, and look at the pile of answers. The pile remembers the shake you chose. A different box, or a different seed, makes a different pile. Sixty-four shakes can show that the limit is not rare under this box. They cannot price a one-in-a-million event.",
            ],
            "technical": paras(
                "The classroom draw uses the shared linear congruential generator: next = (1664525 * state + 1013904223) mod 2^32, then a unit value next / 2^32. Seed 7. The live load is 20000 + 40000 * unit, in N/m, so the box is 20 kN/m to 60 kN/m. The section stays at 0.12 m by 0.30 m. Self-weight stays in the formula.",
                "With 64 samples the snapshot mean stress is "
                + mean
                + " MPa. The empirical 0.9 quantile, at index floor(0.9 * (n - 1)) of the ascending sample, is "
                + q90
                + " MPa. The fraction above 120 MPa is "
                + exceed
                + ".",
                "That fraction estimates an exceedance only inside the box. It is not a code reliability. The JavaScript laboratory uses the same generator, so the 64-sample numbers match. Changing the sample count in the laboratory changes the estimate on purpose.",
            ),
            "engineering": [
                "Report seed, n, the box, and the limit with any fraction. A reproducible sample can still be the wrong distribution.",
                "The nominal reference stress is "
                + stress
                + " MPa, below 120. The sampled mean is a different question from the nominal check. Both can be true.",
            ],
            "worked": [
                f"n = 64, seed 7, limit 120 MPa, exceedance {exceed}. Index for the 0.9 quantile: floor(0.9 * 63) = 56, using a zero-based sort. A different plotting position would move the reported quantile. The course keeps this one rule.",
            ],
            "python": [
                "monte_carlo in academy_opt.classroom and propagate in academy_opt.monte_carlo. The page does not draw its own random numbers from Math.random.",
            ],
            "practice": [
                "Explain why the nominal stress and the Monte Carlo mean are allowed to differ.",
                "Say what you would need before treating the exceedance as a design probability.",
            ],
            "checks": form("mc_mean_MPa", "Mean stress from 64 draws, seed 7, in MPa.", "1e-4", "3")
            + choice(
                "The classroom exceedance is conditioned on which assumption?",
                "box",
                [
                    ("box", "The live load is uniform on a chosen interval.", "The uniform live-load box and the fixed section."),
                    ("site", "No site survey is in the course.", "A measured site distribution."),
                    ("code", "No code combination was evaluated.", "A code load combination."),
                ],
            ),
            "mistakes": [
                "Hiding the sample size behind a smooth histogram.",
                "Using a fresh uncontrolled random stream and then failing to match the twin.",
            ],
            "research": [
                "The diagrid motion is one generated record, seed 101, PGA 0.40 g. It is not a Monte Carlo over records. Do not describe that study as a sampled seismic hazard.",
            ],
            "summary": ["A Monte Carlo answer carries its generator, seed, sample size, and input distribution. The fraction is only as meaningful as that list."],
            "next": "The next lesson explains why a cheap stand-in exists at all, and what it is not allowed to replace.",
        },
        {
            "stand": "A surrogate is a cheap model trained on expensive truths. It proposes. The original model still has to accept.",
            "objectives": [
                "Separate training data, prediction, interpolation, and extrapolation.",
                "Give one reason the beam does not need a surrogate, and one reason the canopy does.",
                "Keep a surrogate stress distinct from a beam stress.",
            ],
            "previous": ["Lessons 07 and 10. The cost of one evaluation."],
            "intuition": [
                "If the beam formula takes a millisecond, call it. If the OpenSees canopy takes a serious analysis, you may train a stand-in to suggest where to spend the next serious analysis. The stand-in is a map of the analyses you already ran. It is not a new theory of the structure.",
            ],
            "technical": paras(
                "Training data are pairs (x, y) with y computed by the original model. A prediction at a new x is a function of those pairs and of the assumptions of the approximator. Interpolation stays among the data. Extrapolation leaves them. The teaching process makes that departure visible: at depth 0.36 m, inside the training depths, the absolute error is "
                + gp_err
                + " MPa, while the standard deviation outside, at 0.08 m, rises to "
                + gp_out
                + " MPa.",
                "Those two numbers are not the same kind. The error compares the prediction with the beam. The standard deviation is the process talking about its own spread. Lesson 12 derives the spread. This lesson only insists that they stay in separate sentences.",
                "The original model for the teaching project is the analytical beam. The surrogate is a scikit-learn Gaussian process used only in the project script. The browser draws a smaller squared-exponential process and does not run scikit-learn.",
            ),
            "engineering": [
                "Do not train the surrogate on its own predictions. The design-of-experiments table stores beam responses. The search may use the surrogate. Every shortlisted candidate is evaluated with the beam again.",
                "A high training score is the model remembering its homework. It is not an independent check. The validation lesson separates the homework from the holdout.",
            ],
            "worked": [
                f"Inside query, depth 0.36 m, breadth 0.12 m: GP mean {gp_mean} MPa, absolute error {gp_err} MPa. The beam truth is not the mean. The difference is the error.",
            ],
            "python": [
                "The project function run_case fits the surrogate after build_dataset. teaching_gp is the browser-matched process and is not the project model. The page does not run either one.",
            ],
            "practice": [
                "Say which model you would quote in a design calculation for this beam, and why the answer is not the surrogate.",
                "Give an example of extrapolation on the depth axis.",
            ],
            "checks": form("gp_abs_error_MPa", "Absolute error of the teaching GP at depth 0.36 m, in MPa.", "1e-4", "3")
            + choice(
                "A surrogate prediction is which object?",
                "proposal",
                [
                    ("proposal", "The original model still has to be evaluated.", "A proposal to be checked."),
                    ("solver", "The solver, here, is the beam formula or OpenSees.", "A solver result."),
                    ("measurement", "No experiment was run.", "A measurement."),
                ],
            ),
            "mistakes": [
                "Replacing the beam check with the surrogate mean because the curve looks smooth.",
                "Calling a training residual an independent validation error.",
            ],
            "research": [
                "In the diagrid study the expensive model is OpenSeesPy and the stand-in is the Matérn Gaussian process. Certification runs OpenSees again. Course 12 does not.",
            ],
            "summary": ["Train on the original model. Predict only as a proposal. Check shortlisted designs on the original model again."],
            "next": "The next lesson derives the teaching Gaussian process and says what its variance is.",
        },
        {
            "stand": "A Gaussian process is a distribution over functions, set by a mean and a kernel. The predictive variance is that distribution's spread, not a measured frequency.",
            "objectives": [
                "Condition a squared-exponential process on five depths.",
                "Separate the mean prediction from the predictive standard deviation.",
                "Say how a Matérn 5/2 kernel differs, without pretending the browser ran one.",
            ],
            "previous": ["Lesson 11. A covariance that falls with distance. A linear solve."],
            "intuition": [
                "Nearby depths should have related stresses. The kernel says how fast that relation dies. Where the process has seen data, it stays close to those stresses and the band tightens. Where it has seen nothing, it falls back to the prior and the band opens. The open band is honesty, not a safety factor.",
            ],
            "technical": paras(
                "The teaching kernel is k(a, b) = s exp(-0.5 ((a - b) / length)^2), with length 0.08 m. The signal s is the population variance of the five training stresses, divided by the count, not by the count minus one. Training depths are 0.16, 0.24, 0.32, 0.40, and 0.48 m at breadth 0.12 m. The prior mean is the mean of those five stresses. A noise of 1e-6 is added only on the diagonal of K.",
                "The joint covariance of training points is K. For a query x, k_star holds the covariances with the training points. The latent mean shift is k_star transposed times K inverse times the centred observations. The latent variance is k(x, x) minus k_star transposed times K inverse times k_star. A tiny negative from roundoff, above -1e-8, is clipped to zero. A larger negative is an error, not a silent zero.",
                "At depth 0.36 m the snapshot mean is "
                + gp_mean
                + " MPa and the standard deviation is "
                + gp_std
                + " MPa. At depth 0.08 m the standard deviation is "
                + gp_out
                + " MPa. The Matérn family changes the smoothness. nu = 1/2 is rough. nu = 5/2, used by the research code and by the project script, is smoother than that and rougher than this squared exponential. The browser does not evaluate the Matérn kernel.",
            ),
            "engineering": [
                "Cholesky factorisation of K, then forward and back substitution, is the solve. The JavaScript twin uses the same loops. Agreement checks the arithmetic. It does not calibrate the band.",
                "The project Gaussian process is a different object: StandardScaler on the inputs, ConstantKernel times Matern(nu=2.5) plus WhiteKernel, normalize_y true, n_restarts_optimizer = 2, one process for carbon and one for stress. normalize_y is on because those targets are not order-1. Do not quote the teaching standard deviation as that model's standard deviation.",
            ],
            "worked": [
                f"Inside: mean {gp_mean} MPa, std {gp_std} MPa, absolute error {gp_err} MPa. Outside std {gp_out} MPa. The error and the standard deviation differ. Both belong in the report, in different columns.",
            ],
            "python": [
                "teaching_gp in academy_opt.classroom. matern_regressor in academy_opt.surrogates builds the project model and is not called by the page.",
            ],
            "practice": [
                "Explain why the outside standard deviation is larger, in terms of the kernel rather than as a slogan.",
                "Say what would be illegal about quoting this band as a 95 percent beam probability.",
            ],
            "checks": form("gp_std_MPa", "Teaching GP standard deviation at depth 0.36 m, in MPa.", "1e-4", "3")
            + choice(
                "The predictive standard deviation is which object?",
                "process",
                [
                    ("process", "It comes from the conditioned kernel.", "The process's own spread at that input."),
                    ("frequency", "No repeated experiments produced it.", "A measured failure frequency."),
                    ("error", "The error is the gap to the beam, a different number.", "The same number as the absolute error."),
                ],
            ),
            "mistakes": [
                "Calling the squared-exponential picture the diagrid Matérn model.",
                "Clipping a large negative variance to zero and continuing.",
            ],
            "research": [
                "surrogate_gp.py names ConstantKernel * Matern(nu=2.5) + WhiteKernel. The artifact gp_surrogate.json repeats that kernel string. Length-scale bounds in that file are the research bounds, not the classroom bounds.",
            ],
            "summary": ["The mean is a prediction. The variance is the kernel's remaining uncertainty. Calibration is a later measurement, not a property of the formula."],
            "next": "The next lesson shows a split that flatters a model by leaving siblings in the training set.",
        },
        {
            "stand": "A random split of related designs can hide in the training set the very thing the test should have held out.",
            "objectives": [
                "Compute the sibling-table scores for a random split and a grouped split.",
                "Report the train and test counts.",
                "Keep that demonstration distinct from the beam's own cross-validation.",
            ],
            "previous": ["Lesson 12. The idea of a test set. R2 as a comparison with the test mean."],
            "intuition": [
                "Four students share a solution, and the exam randomly picks one of them for the test. The marker still saw the solution. Holding out the whole group is a harder and fairer exam. Designs that share a span, a grid, or a depth family can cheat in the same way.",
            ],
            "technical": paras(
                "The table has four groups with centres 100, 220, 310, and 430, plus a within-group offset of 0, 1, 2, and 3. Sixteen rows. The random test indices are 3, 7, 11, and 15, so each test row still has three siblings in the twelve training rows. The predictor that sees a sibling returns that group's training mean. The random-split R2 is "
                + random_r2
                + ".",
                "The grouped split holds out group 3, indices 12 to 15, and trains on the twelve rows of groups 0 to 2. No sibling is available, so the predictor returns the mean of those twelve training rows, near the middle of 100, 220, and 310. The test values sit near 430. Their own variance is only the within-group scatter. R2 = 1 - SS_res / SS_tot becomes "
                + grouped_r2
                + ". The huge negative value is the lesson, not a numerical accident to be clipped in the report. The picture clips the bar at -2 so the other bar remains visible. The readout keeps the real value.",
                "Both tests have 4 rows. Both training sets have 12 rows. A pretty score with a sibling in training is not evidence that a new group will be predicted.",
            ),
            "engineering": [
                "The beam project uses GroupKFold on depth quartiles, four folds, and reports fold sizes in results.json. That split asks a different question from this synthetic table. A strong beam R2 would not cancel the negative score on the sibling table, and the sibling table does not describe the beam.",
                "The diagrid split is GroupKFold by span quartile, four folds of 20. Related spans stay together. A random split of that CSV would be a weaker claim.",
            ],
            "worked": [
                f"Random R2 {random_r2} on 4 test rows. Grouped R2 {grouped_r2} on 4 test rows. The training count is 12 in both splits. Quote both scores or do not quote the flattering one.",
            ],
            "python": [
                "split_scores and sibling_table in academy_opt.classroom. grouped_holdout_metrics in academy_opt.validation is the beam-project scorer and needs a caller-supplied predictor. The page does not run it.",
            ],
            "practice": [
                "Hold out group 0 in the laboratory and say whether the grouped score stays flattering.",
                "Explain why a training R2 is not either of these two numbers.",
            ],
            "checks": form("grouped_r2", "Grouped R2 when group 3 is held out.", "1e-6", "1")
            + choice(
                "Related geometries should be split so that the test set contains which rows?",
                "group",
                [
                    ("group", "The held-out family is the real test.", "A whole group unseen in training."),
                    ("random", "A random row can leave its siblings in training.", "One random row from each group, with siblings left in training."),
                    ("all", "Then there is no training set.", "Every row."),
                ],
            ),
            "mistakes": [
                "Publishing the random R2 and omitting the grouped R2.",
                "Clipping the reported score at zero to make the table look calmer.",
            ],
            "research": [
                "The diagrid search model is refit on all 80 rows after the out-of-fold scores are stored. The validation number and the search model are different objects. Say which one you are quoting.",
            ],
            "summary": ["If designs share a family, test a held-out family. A negative R2 on that test is a result. A training score is not a substitute."],
            "next": "The next lesson uses the predictive spread to decide where to look, and refuses to call that rule a calibrated guarantee.",
        },
        {
            "stand": "An acquisition function scores where to evaluate next. An upper confidence bound can explore or can screen. The same arithmetic is not a calibrated probability.",
            "objectives": [
                "Write UCB = mu + kappa sigma and change kappa.",
                "Use the upper side for a harmful response and the same expression differently for a benefit.",
                "Count false-safe and false-conservative calls on the classroom table.",
            ],
            "previous": ["Lessons 12 and 13. A limit of 120 MPa."],
            "intuition": [
                "If you are looking for a high benefit, an uncertain point might be worth a try. If you are trying not to break a beam, an uncertain point is a reason to be careful. Exploration and caution use the spread in opposite decisions.",
            ],
            "technical": paras(
                "Define UCB(x) = mu(x) + kappa sigma(x). Larger kappa trusts the mean less and walks further into the spread. For the teaching process at depth 0.36 m, kappa 1.96 gives UCB = "
                + ucb
                + " MPa. That number is below 120, so this particular inside query is not a false-safe example. Do not use it as one.",
                "The coverage table has 20 rows. A row is inside the band when the absolute gap from truth to mean is at most kappa times sigma. At kappa 1.96, "
                + covered
                + " of 20 rows are inside, coverage "
                + cover
                + ". False-safe means mu + kappa sigma is at most 120 while the truth is above 120. There are "
                + false_safe
                + " such rows. One of them is truth 140 MPa, mean 110 MPa, sigma 5 MPa, because 110 + 1.96 * 5 = 119.8. False-conservative means the screen calls the row unsafe while the truth is at most 120. There are "
                + false_cons
                + " of those.",
                "The classroom gate accepts a calibration-style claim only for at least 200 samples and coverage within 0.02 of the claim. This 20-row table fails. Passing the gate would still be a classroom rule, not a proof. A count of zero false-safe rows would not be zero risk.",
            ),
            "engineering": [
                "Harmful stress: call the design safe on the surrogate only if the upper side clears the limit, and then check the beam anyway. Beneficial capacity, if you were maximising it, would use the upper side as an optimistic acquisition. The diagrid search uses the upper side on drift and gravity deflection, and the mean on carbon.",
                "mu + 1.96 sigma is not labelled a 95 percent bound in this course. The diagrid artifact key ucb_95 is their label for the same arithmetic. The label is not a calibration.",
            ],
            "worked": [
                f"Inside-query UCB {ucb} MPa at kappa 1.96. Table coverage {cover}, false-safe count {false_safe}, false-conservative count {false_cons}, n = 20. The gate returns false for this table.",
            ],
            "python": [
                "upper_confidence_bound and coverage_report in academy_opt.classroom. harmful_screen in academy_opt.acquisition. accepts_classroom_calibration is the gate. The page does not run them.",
            ],
            "practice": [
                "Lower kappa in the coverage laboratory until a new false-safe row appears, and describe that row.",
                "Write the screen you would use if carbon were the harmful uncertain quantity.",
            ],
            "checks": form("ucb_MPa", "Teaching UCB at the inside query, kappa 1.96, in MPa.", "1e-4", "3")
            + choice(
                "mu + 1.96 sigma, with no coverage study, is which object?",
                "arithmetic",
                [
                    ("arithmetic", "It is a formula. Calibration is extra evidence.", "An arithmetic upper side, not yet a calibrated guarantee."),
                    ("guarantee", "The 20-row table already misses 0.95.", "A guaranteed 95 percent upper bound."),
                    ("zero", "A zero count is not a proof, and this table is not even zero.", "Proof that false-safe calls cannot occur."),
                ],
            ),
            "mistakes": [
                "Using the inside-query UCB as the false-safe example. The false-safe rows are in the 20-row table.",
                "Treating a zero false-safe count as a zero probability.",
            ],
            "research": [
                "Pooled diagrid held-out count 160, actual unsafe 72, mean false-safe rate 0.05, UCB false-safe rate 0.0, from pareto_canopies.json at the inspected commit. That zero is not a warranty.",
            ],
            "summary": ["Write kappa, the decision the upper side is serving, the coverage, and the false-safe count. Do not promote the formula to a guarantee."],
            "next": "The next lesson compares two objectives at once and reads a non-dominated set as a property of that set only.",
        },
        {
            "stand": "Two objectives compete when improving one hurts the other. The Pareto front is the set of compromises inside the set you actually searched.",
            "objectives": [
                "Apply Pareto dominance for two minimised objectives.",
                "Count the non-dominated designs on the classroom grid.",
                "Give one way a plotted front can mislead.",
            ],
            "previous": ["Carbon and stress from lesson 01. The fact that their gradients are not parallel."],
            "intuition": [
                "A heavier beam can be calmer. A lighter beam can be more highly stressed. If one design is worse in both, it is dominated and you need a reason to keep it. If every remaining design sacrifices something, the choice is a trade, not a single winner.",
            ],
            "technical": paras(
                "Both carbon and stress are minimised. Design A dominates design B if carbon_A is at most carbon_B, stress_A is at most stress_B, and at least one inequality is strict. The non-dominated set is what remains. On the grid b in {0.08, 0.14, 0.22} m and d in {0.18, 0.32, 0.50} m, the snapshot count is "
                + front
                + " non-dominated designs out of 9.",
                "That count is not 1 and not 9. A single winner would mean the objectives agreed. A full set of 9 would mean the grid had no dominated point. The actual count shows a real trade on this grid and nothing more. It is not a pymoo run and not the global front of the continuous box.",
                "A front misleads when the plotted set is small, when a constraint was forgotten, when the axes mix units so a small carbon change looks dramatic, or when a third requirement such as fabrication would delete the apparent compromise. Dominance does not know about a requirement you did not encode.",
            ),
            "engineering": [
                "The reference section can be feasible and still be dominated by another feasible section. Feasibility and non-dominance are different tests. The laboratory ring lets you inspect one index at a time.",
                "The diagrid objectives are predicted carbon intensity and negative span. A long span is a benefit written as a minimisation of its negative. Quoting the front without that sign will reverse the storey.",
            ],
            "worked": [
                f"Grid count 9, non-dominated count {front}. Carbon unit kgCO2e for one beam. Stress unit MPa. The picture does not normalise those axes into a weighted sum.",
            ],
            "python": [
                "pareto_count and the grid in academy_opt.classroom. dominates and nondominated in academy_opt.multiobjective. The page uses gridPoints in js/opt.js.",
            ],
            "practice": [
                "Pick a dominated index in the laboratory and name the objective on which it loses.",
                "Add a fabrication rule in words and say whether the cyan set would survive it.",
            ],
            "checks": form("nondominated_count", "Non-dominated count on the 3 by 3 classroom grid.", "1e-12", "0")
            + choice(
                "A non-dominated set is the front of which collection?",
                "searched",
                [
                    ("searched", "Dominance is only relative to the points in hand.", "The set that was evaluated."),
                    ("global", "The continuous box was not enumerated.", "Automatically the global Pareto front."),
                    ("feasible", "A non-dominated point can still violate a constraint you forgot.", "Automatically every practical design."),
                ],
            ),
            "mistakes": [
                "Collapsing carbon and stress into one sum and still calling the result a Pareto front.",
                "Treating the grid count as the diagrid front.",
            ],
            "research": [
                "The stored diagrid optimisation meta is one NSGA-II run per fuse, population 60, generations 60, seed 42. The certified points are a checked subset, not a proof that the front is complete.",
            ],
            "summary": ["Dominance removes designs that lose on every objective. The remaining set belongs to the points you evaluated. Say so on the figure."],
            "next": "The next lesson runs NSGA-II as a population method and compares seeds without crowning one of them.",
        },
        {
            "stand": "NSGA-II keeps a population, sorts it into non-dominated layers, and uses crowding to avoid a collapsed front. One seed is one run.",
            "objectives": [
                "Describe non-dominated sorting, crowding, and elitism in words.",
                "Report population, generations, seeds, and the software version.",
                "Re-evaluate the teaching candidates on the beam.",
            ],
            "previous": ["Lesson 15. A random seed. The difference between a surrogate and the beam."],
            "intuition": [
                "Instead of one point walking downhill, a population of designs competes. The better layer survives. Within a layer, crowded designs give way so the front does not clump. Mutation and crossover invent new designs from old ones. A different seed invents different ones.",
            ],
            "technical": paras(
                "Non-dominated sorting assigns rank 1 to the current non-dominated set, removes it, and repeats. Crowding distance prefers designs with more space to their neighbours on a front. Elitism keeps the best layer. Selection, crossover, and mutation are stochastic. A seed fixes them only for a stated software version.",
                "The teaching call is pymoo NSGA2 with population 16, 12 generations, eliminate_duplicates true, seeds 7, 19, and 42. Crossover and mutation are not arguments, so they are the library defaults. The results file records the imported version. The course does not invent SBX or polynomial-mutation numbers the call never set.",
                "The course keeps two pymoo calls. The unconstrained call minimises surrogate means of carbon and stress and passes no inequality. After that search, every candidate is re-evaluated with response(). Non-dominated sorting on beam carbon and beam stress does not remove a candidate that fails 120 MPa or L/250. That set is a re-evaluated non-dominated candidate set. It is not a feasible Pareto front. The results file counts those infeasible candidates.",
                "The constrained call passes n_ieq_constr = 2. g_stress is the analytical beam stress minus 120 MPa. g_deflection is the analytical beam deflection minus L/250. Feasible means both g values are at most 0. The objectives remain the surrogate means, so a surrogate stress is not the constraint. Every returned candidate is checked again with inequality(), independently of the flag pymoo stored. The feasible non-dominated set keeps only candidates that pass both classroom constraints, then sorts that subset. An infeasible candidate is not called a verified feasible design. Neither set is the global front, and neither is a code-compliant section.",
            ),
            "engineering": [
                "Compare the three seeds on the beam objectives, and keep the infeasible count separate from the feasible count. Agreement is reassuring and still not a global proof. Disagreement means one seed was a weak basis for a recommendation.",
                "The laboratory reads project/results.json. If the file is absent, it draws no pymoo front and says so. Absence is not a result. The page does not run pymoo.",
            ],
            "worked": [
                "Population 16 and 12 generations are teaching sizes so the script finishes in a test. They are not the diagrid sizes, which are population 60 and 60 generations, seed 42, one run per fuse. Do not mix the two settings in one sentence.",
            ],
            "python": [
                "run_nsga and run_constrained_nsga in academy_opt.multiobjective. engineering_case.run_case writes both searches for seeds 7, 19, and 42 after beam re-evaluation. The analytical grid of lesson 15 remains a separate, smaller picture.",
            ],
            "practice": [
                "Read one seed from the results file and separate the unconstrained infeasible count from the constrained feasible count.",
                "State one claim you will not make even if the three seeds agree.",
            ],
            "checks": form("teaching_population", "Teaching NSGA-II population size.", "1e-12", "0")
            + choice(
                "One NSGA-II seed establishes which statement?",
                "one-run",
                [
                    ("one-run", "It is one stochastic run at the recorded settings.", "The outcome of that run."),
                    ("global", "A population method with a finite budget is not an enumeration.", "The global Pareto front."),
                    ("safe", "The beam check is a separate step, and it is still not a code check.", "That the design is safe to build."),
                ],
            ),
            "mistakes": [
                "Calling an infeasible non-dominated candidate a verified feasible design.",
                "Reporting surrogate objectives as if they were beam stresses.",
                "Filling in crossover parameters that the call left at the library default.",
            ],
            "research": [
                "The diagrid call also uses NSGA2 with eliminate_duplicates true and does not pass crossover or mutation. Its meta records algorithm, population, generations, and seed. It does not record a pymoo version. The course therefore does not invent one.",
            ],
            "summary": ["Record the algorithm, the budget, the seeds, the version, and the original-model check. A non-dominated set is not the global front."],
            "next": "The next lesson asks when a single nominal constraint is the wrong requirement.",
        },
        {
            "stand": "A deterministic constraint polices one number. A chance constraint polices a fraction of outcomes. A small sample can satisfy either statement by luck.",
            "objectives": [
                "Write g(x) at most 0 next to a chance constraint.",
                "Compare the classroom exceedance with alpha = 0.1.",
                "Refuse a rare-event claim from 64 draws.",
            ],
            "previous": ["Lesson 10 for the sample. Lesson 06 for a deterministic wall."],
            "intuition": [
                "A beam that passes at the nominal load can fail in a third of the loads inside a wide box. The nominal pass is not a lie. It is a different question. Robust design then asks how far you must move the section before the bad fraction shrinks, and it asks whether the box was ever the right description of the load.",
            ],
            "technical": paras(
                "The deterministic statement is g(x) at most 0. For stress, g = sigma - 120 MPa. The chance statement is P[g(x, xi) at most 0] at least 1 - alpha, where xi is the uncertain input. Here xi is the live load. With alpha = 0.1 the requirement is an exceedance of at most 0.1.",
                "The 64-draw exceedance at the reference section is "
                + exceed
                + ", which is greater than 0.1. The chance requirement is missed even though the nominal stress "
                + stress
                + " MPa passes. A smaller sample can land below 0.1 without the beam having changed. That is luck, not a new design.",
                "Robustness here means the design still passes when the input moves inside a stated set. A chance constraint replaces the set with a probability. Both need the set or the distribution written down. Neither is implied by a factor of safety unless that factor was derived for this distribution.",
            ),
            "engineering": [
                "The laboratory compares the estimated rate with the alpha you set. Passing alpha at 16 samples is not a result you should defend. The classroom calibration gate, at least 200 samples, is still only a gate.",
                "No code reliability index is computed. If you cite a code clause later, cite the clause and let the author confirm it. Do not invent one in this course.",
            ],
            "worked": [
                f"Nominal stress {stress} MPa, limit 120 MPa, deterministic pass. Exceedance {exceed} against alpha 0.1, chance miss. Seed 7, n = 64, uniform box 20 kN/m to 60 kN/m.",
            ],
            "python": [
                "exceedance and chance_gap in academy_opt.reliability. The custom-limit path redraws with the same generator. The page uses monteCarloSeries in JavaScript.",
            ],
            "practice": [
                "Raise alpha in the laboratory until the estimate passes, and say whether the beam got safer.",
                "Write a robust statement that does not use a probability.",
            ],
            "checks": form("mc_exceedance", "Exceedance fraction for 64 draws at the reference section.", "1e-6", "4")
            + choice(
                "A deterministic pass and a chance-constraint miss can occur together because:",
                "different",
                [
                    ("different", "One uses the nominal load. The other uses the box.", "They ask different questions."),
                    ("bug", "The nominal stress really is below 120 MPa.", "The stress formula has failed."),
                    ("safe", "The chance requirement was missed.", "The design is therefore reliable."),
                ],
            ),
            "mistakes": [
                "Turning a factor of safety into a probability without a distribution.",
                "Claiming a very small alpha from a sample that never saw a rare event.",
            ],
            "research": [
                "The diagrid drift screen is a deterministic inequality on an upper confidence bound, not a chance constraint on a distribution of records. Do not rename it.",
            ],
            "summary": ["Write the nominal check and the probabilistic check as different sentences. Match the sample size to the strength of the sentence."],
            "next": "The next lesson puts a carbon objective under a stated boundary and a stated functional unit.",
        },
        {
            "stand": "A carbon objective is a number with a boundary, a functional unit, and a source. Change the unit and the optimum can change.",
            "objectives": [
                "Compute beam carbon from mass and the factor 1.55.",
                "Keep A1-A3 distinct from repair and from whole life.",
                "Show that carbon and stress are not the same trade written twice.",
            ],
            "previous": ["The mass formula from lesson 01. Pareto dominance from lesson 15."],
            "intuition": [
                "A kilogram of steel has a production burden. A longer beam has more kilograms. A beam that covers more floor might be allowed a larger burden if the question is per square metre. The arithmetic follows the question you asked. Ask a different question and a different beam wins.",
            ],
            "technical": paras(
                "Mass is rho b d L with rho = 7850 kg/m3 and L = 6 m. Carbon is mass times 1.55 kgCO2e/kg. At the reference section, mass "
                + mass
                + " kg and carbon "
                + carbon
                + " kgCO2e. The functional unit is one beam of span 6 m. The boundary is A1-A3 fossil carbon of that steel. Transport, construction, use, repair, and end of life are outside the number.",
                "Carbon per metre would divide by 6. Carbon per square metre would need an area the beam does not have. The diagrid objective divides A1-A3 plus a specified single-event repair by shaded area. That is a different functional unit and a wider boundary, and it is still not whole life. The factor 1.55 is the same steel factor as STEEL_FACTOR in the diagrid carbon module. Sharing a factor does not share an inventory.",
                "Along a line of increasing depth at fixed breadth, carbon rises because mass rises, while bending stress falls and then feels self-weight. The two curves are not proportional. The unit test checks that the objective gradients are not collinear. A Pareto picture of these two is a real trade on this model.",
            ),
            "engineering": [
                "Do not add the ShellBench whole-building count to this beam. That count is a different study, read on the homepage, and this course does not recompute it.",
                "Optimising an incomplete carbon metric can prefer a beam that saves production carbon and spends it elsewhere in the life you forgot to count.",
            ],
            "worked": [
                f"Reference: {carbon} kgCO2e, {stress} MPa, boundary A1-A3 beam steel, functional unit one 6 m beam, factor 1.55 kgCO2e/kg, source of the factor: the same numeric factor as the diagrid module, with this smaller inventory.",
            ],
            "python": [
                "carbon_kgco2e in academy_opt.beam. The carbon laboratory recomputes the curve in JavaScript as depth changes. It does not call a life-cycle database.",
            ],
            "practice": [
                "Recompute the reference carbon per metre of beam and say which comparisons would change.",
                "List two life-cycle modules this number omits.",
            ],
            "checks": form("carbon_kgco2e", "Reference beam carbon, in kgCO2e.", "1e-2", "2")
            + choice(
                "A1-A3 steel for one beam is which carbon claim?",
                "boundary",
                [
                    ("boundary", "Only the stated modules and the stated object.", "A result inside a stated boundary and functional unit."),
                    ("whole", "Use, repair, and end of life are absent.", "A whole-life result."),
                    ("building", "The inventory is one beam.", "The carbon of the building."),
                ],
            ),
            "mistakes": [
                "Calling the beam number a life-cycle total.",
                "Using the diagrid shaded-area intensity as if it were this beam's carbon.",
            ],
            "research": [
                "assess_lifecycle_carbon documents A1-A3 plus the specified single-event repair, then divides by shaded area. The optimiser minimises the predicted total intensity, mean only.",
            ],
            "summary": ["Every carbon objective in this course carries a boundary, a functional unit, a factor, and a source. A1-A3 is not whole life."],
            "next": "The next lesson reads the diagrid study from the files, and marks every number with the file that holds it.",
        },
        {
            "stand": "Read the expensive model, the surrogate, and the check as three different objects. Cite the file for each number.",
            "objectives": [
                "Name the OpenSees model and the model it is not.",
                "State the design variables, objectives, constraints, split, and verification step from the source.",
                "Mark one claim the source does not support.",
            ],
            "previous": ["Lessons 12 to 18. The source map in verification/SOURCE_MAP.md."],
            "intuition": [
                "A research repository is a chain: designs, analyses, a fitted stand-in, a search, and a return to the analysis. The chain breaks if you quote the stand-in as the analysis. Your job in this lesson is to walk the chain with a file path in your hand.",
            ],
            "technical": paras(
                "The checkout is commit 1f648409c1c8fdbcbcff52dff9a0b28097072113, branch main, working tree clean when read. dataset.py draws 80 Latin-hypercube designs, seed 42. Span runs from 14 m to 28 m, rise ratio from 0.08 to 0.22, divisions snap to 6, 8, 10, or 12, glulam depth from 0.22 m to 0.48 m, and NiTi fuse area from 60 mm2 to 260 mm2. Branch spread is 0.17 times the span and is not a free variable. The snapshot key dataset_rows is 80 because that file says so. Course 12 did not recount the campaign by rerunning it.",
                "solver_opensees.py builds elasticBeamColumn members and a corotTruss fuse with SelfCentering or Steel02. OpenSeesPy 3.8.0.0 is the solver name in pareto_canopies.json. niti_update is called from _constitutive_metadata in the optimiser file for a tangent and dissipation record. It is not the frame fuse and not a fibre section.",
                "The Gaussian process uses a Matérn 5/2 kernel. Validation is 4-fold GroupKFold by span quartile, fold sizes 20, 20, 20, and 20. NiTi residual-drift out-of-fold R2 is -0.1542986705252969. Steel peak-drift out-of-fold R2 is 0.37915444109508134. The search minimises predicted total carbon intensity and negative span, with UCB screens on peak drift and gravity deflection. NSGA-II uses population 60, 60 generations, seed 42. Certification attempted 8 exact front points and recorded 0 false-safe rejections. None of these sentences was recomputed here.",
            ),
            "engineering": [
                "The UCB false-safe rate of 0.0 on 160 held-out rows is an observed count. It does not calibrate a 95 percent bound and it does not prove the next design is safe. The mean false-safe rate on the same rows is 0.05.",
                "The classroom beam is not this canopy. Similar words, Gaussian process and NSGA-II, hide different variables, kernels, populations, and original models.",
            ],
            "worked": [
                "Question: what is verified? Answer from the meta: exact OpenSees checks on 8 attempted points, 4 accepted per fuse, 0 rejections in that stored file. Question: what is not verified? A new span, a new motion, a calibrated interval, and any geometry this course did not paste.",
            ],
            "python": [
                "The course package does not import diagrid_opt. SOURCE_MAP.md is the trace. The page does not open the research repository.",
            ],
            "practice": [
                "Answer, with a path, whether the fuse in the frame is niti_update.",
                "Say which stored R2 would stop you from trusting the NiTi residual surrogate.",
            ],
            "checks": form("dataset_rows", "Number of diagrid Latin-hypercube designs cited from dataset.py.", "1e-12", "0")
            + choice(
                "The diagrid frame analysis is which model?",
                "opensees",
                [
                    ("opensees", "elasticBeamColumn members and a corotational truss fuse.", "OpenSeesPy, as recorded in the solver file and the meta."),
                    ("niti", "niti_update is a constitutive check, not the frame.", "The standalone niti_update function."),
                    ("gp", "The Gaussian process proposes. It does not run the frame.", "The Gaussian process."),
                ],
            ),
            "mistakes": [
                "Quoting a diagrid number with no file.",
                "Describing one NSGA-II seed as the global canopy front.",
            ],
            "research": [
                "Every source-derived number used in this lesson is listed in verification/SOURCE_MAP.md. If a number is not there, it is not a course claim.",
            ],
            "summary": ["The expensive model, the surrogate, the search, and the verification are four sentences. Each sentence needs a path. A zero count needs its sample size."],
            "next": "The last lesson asks you to run the teaching chain yourself and to defend it without overclaiming.",
        },
        {
            "stand": "Build one chain: a model, a sample, a surrogate, a split, a search, a reanalysis, and a report that knows its limits.",
            "objectives": [
                "Run the classroom project and read results.json.",
                "Separate out-of-fold scores from the full-data search model.",
                "Defend the decision in four sentences and name one sentence you will not say.",
            ],
            "previous": ["Lessons 00 to 19. The rubric on the assessment page."],
            "intuition": [
                "A professor will not be persuaded by the name of an algorithm. They will ask what was minimised, what was held out, what the spread means, and whether the beam was asked again. This project is small enough that you can answer each of those questions by recomputing.",
            ],
            "technical": paras(
                "The original model is the analytical beam. The sample is a 32-point Latin hypercube, seed 12. Groups are depth quartiles formed with qcut on the whole depth column, four labels. That uses every depth to place the quartile edges. It is a grouping on a design variable, not a peek at the stress target, and it is still a choice to declare. GroupKFold then holds groups out. The search model is refit on all 32 rows after the out-of-fold scores are stored.",
                "NSGA-II uses population "
                + num("teaching_population", 0)
                + " and "
                + num("teaching_generations", 0)
                + " generations, seeds 7, 19, and 42, on surrogate means. A separate one-dimensional NiTi wire search minimises mass and minus cycle energy. The search can take the two thresholds fitted on a synthetic cycle. A whole-history stress offset is a common bias, not a confidence interval. Its force inequality is feasible when the gap is at most 0. It is not the beam surrogate and not a damper design. The page does not run that search. The unconstrained call passes no inequality. The constrained call passes the beam stress gap and the beam deflection gap, with g at most 0 meaning feasible. Each returned candidate is passed back through response(). The feasible non-dominated set uses only candidates that pass both classroom constraints. The report states the carbon boundary and refuses a whole-life claim and a code-compliant claim.",
                "The reference deflection "
                + deflect
                + " mm is a beam number, not a surrogate number. The project script does not start CalculiX. A missing solver number is not a deflection.",
            ),
            "engineering": [
                "Your oral defence should include: the decision, the split and the counts, one uncertainty number and one error number, the seeds and the version, the beam reanalysis, and the carbon boundary. It should refuse global optimality, a calibrated 95 percent safety claim, and any statement that the diagrid campaign was reproduced.",
                "A mark under academy-course-12 means you pressed a button in this browser. It is not the defence.",
            ],
            "worked": [
                "Run python -I project/run_project.py from the course directory. Then open project/REPORT.md and project/results.json. Quote the grouped stress R2, the fold sizes, the pymoo version, the unconstrained infeasible count, and one feasible candidate with its beam stress. If you cannot run the file, say that the run is missing. Do not invent the front.",
            ],
            "python": [
                "engineering_case.main is the entry point. The notebooks beam_checks.ipynb and surrogate_case.ipynb repeat the chain on your machine. Read <a href=\"../applications.html\">applications.html</a> before you defend a research number. The Academy page does not run Python, scikit-learn, or pymoo.",
            ],
            "practice": [
                "Write four sentences a professor could attack, and the file each sentence rests on.",
                "Change the functional unit to one metre and say which stored objective would have to be rebuilt.",
            ],
            "checks": form("deflection_mm", "Reference beam deflection, in mm. This is the original model, not the surrogate.", "1e-4", "3")
            + choice(
                "The number you design with, after the search, is which number?",
                "beam",
                [
                    ("beam", "The candidate is accepted only after the original model.", "The beam reanalysis."),
                    ("surrogate", "The surrogate proposed the candidate.", "The surrogate mean alone."),
                    ("mark", "A browser mark is not an analysis.", "The lesson-complete mark."),
                ],
            ),
            "mistakes": [
                "Submitting the surrogate front as the structural result.",
                "Claiming the tests prove mastery or experimental validation.",
            ],
            "research": [
                "Use the diagrid source map as the standard of citation, and keep its numbers out of the beam results file. The two studies meet in the oral, not in a shared output table.",
            ],
            "summary": ["A trustworthy result shows the model, the split, the uncertainty, the search, and the check, and it stops before the claims those objects cannot support."],
            "next": "Use the assessment rubric and the oral bank. Then stop where the evidence stops.",
        },
    ]
