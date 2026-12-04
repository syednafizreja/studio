"""Forty-five oral questions. The pages quote them. They are not a certificate."""

QUESTIONS = []


def add(title, intention, prior, answer, maths, weak, follow, defence):
    QUESTIONS.append((title, intention, prior, answer, maths, weak, follow, defence))


add(
    "What is engineering optimisation?",
    "The examiner wants a decision, not a pile of runs.",
    "An objective, a variable, and a constraint.",
    "Optimisation chooses design variables to improve a stated objective while respecting constraints, and it keeps the evidence that the chosen point was checked. Running many simulations is a survey until an objective and a feasible set exist.",
    "The statement is minimise f(x) subject to g_i(x) at most 0 and h_j(x) = 0. Without f, g, or h, a table of stresses is not an optimisation.",
    "Saying that the best of 20 plots is the optimum.",
    "Remove the constraint. Which of your plotted designs would you now refuse, and why?",
    "Name f, the unit of x, and the check that is not the optimiser.",
)

add(
    "Why is a batch of simulations not an optimisation?",
    "The examiner is separating exploration from a decision.",
    "The previous distinction.",
    "A batch can show behaviour. It becomes an optimisation only when the objective, the constraints, and the rule for choosing the next design are stated, and when the chosen design is checked on the model that matters.",
    "A set of evaluations gives samples of f. A minimiser is an argument of that function, not the sample list itself.",
    "Calling the smallest number in the table the optimum without naming the feasible set.",
    "The batch missed the region where the constraint binds. Is the smallest number still a candidate?",
    "State the feasible set before you point at the smallest number.",
)

add(
    "What belongs in x?",
    "The examiner wants variables a designer can choose.",
    "A section and a load.",
    "x holds decisions: here, breadth and depth in metres. Loads, E, and the carbon factor are parameters unless the decision really includes them. A parameter that the designer cannot change is not a design variable.",
    "The classroom box is breadth from 0.08 m to 0.24 m and depth from 0.16 m to 0.55 m. A point outside that box is not a candidate of this problem.",
    "Putting the live load into x because it appears in the formula.",
    "The fabricator can choose only discrete depths. What happens to your continuous x?",
    "Separate decisions, parameters, and outputs, each with a unit.",
)

add(
    "What is an objective?",
    "The examiner wants a quantity to improve, with a direction.",
    "Carbon and stress.",
    "An objective is a quantity the decision tries to minimise or maximise. The classroom problem minimises A1-A3 beam carbon and peak bending stress. They are not the same direction, so a single weighted sum needs a stated trade.",
    "At the reference section the finite-difference gradients of carbon and stress have absolute cosine below 0.98. That is the numerical reason they are not treated as one objective written twice.",
    "Adding carbon and stress in one sum without a scale or a reason.",
    "Change the functional unit from one beam to one metre of beam. Which objective changes, and which ranking can change with it?",
    "Give the unit of each objective and the direction of improvement.",
)

add(
    "What is a constraint?",
    "The examiner wants a requirement that can reject a design.",
    "A limit and a computed response.",
    "A constraint is a requirement the design must meet. Here g1 is stress minus 120 MPa and g2 is deflection minus L/250. Feasible means both are at most zero. The limits are classroom limits, not code allowables.",
    "For inequalities written as g at most 0, a positive g is a violation. The reference section passes both. The section 0.08 m by 0.16 m fails stress.",
    "Calling every output an objective, including a limit that was meant to reject designs.",
    "Raise the stress limit to 200 MPa. Which previously rejected section becomes feasible, and does that make it acceptable?",
    "Write g, its unit, and one point that violates it.",
)

add(
    "Why scale the design variables?",
    "The examiner wants the numerical reason, not a slogan about normalisation.",
    "Bounds in different units.",
    "Optimisers and surrogates see numbers, not unit labels. Breadth spans 0.16 m and depth spans 0.39 m. A step of 0.1 is a large move in one variable and a smaller move in the other. Mapping each variable onto the unit interval makes a step mean a comparable fraction of its own range.",
    "The map is (value - lower) / (upper - lower). Breadth 0.12 m becomes 0.25. Depth 0.30 m becomes 0.14 / 0.39. The inverse map returns the physical unit before any beam formula is evaluated.",
    "Saying that scaling is optional because the beam formula is analytical.",
    "Depth is now in millimetres while breadth stays in metres. What does an unscaled gradient step do?",
    "Show one forward map and the inverse that recovers the metres.",
)

add(
    "What does a unit interval hide?",
    "The examiner wants the physical unit back.",
    "The scaling map.",
    "A coordinate of 0.25 has no unit. It becomes a breadth only after the inverse map. Reporting an optimum as 0.25 without the metres is an unfinished answer.",
    "b = 0.08 + 0.25 * (0.24 - 0.08) = 0.12 m. The beam formulae must see 0.12 m, not 0.25.",
    "Leaving the optimiser output in scaled coordinates in the engineering table.",
    "The bounds change. Your stored 0.25 now refers to a different breadth. What must you recompute?",
    "Convert one scaled coordinate back to metres before you discuss stress.",
)

add(
    "When is a stationary point a minimum?",
    "The examiner wants the second-derivative test on a simple function.",
    "A derivative and a sign.",
    "For f(x) = (x - 0.4)^2 the first derivative is 2(x - 0.4). It is zero at x = 0.4. The second derivative is 2, which is positive, so the stationary point is a local minimum. On this quadratic it is also the only minimum.",
    "f'(x) = 0 is necessary for an interior unconstrained stationary point. The sign of f''(x) distinguishes a minimum from a maximum. A zero second derivative would need a further test. This example does not.",
    "Saying every stationary point is the global minimum.",
    "Replace the function with -(x - 0.4)^2. Where is the stationary point, and why is it no longer a minimum?",
    "Give f' and f'' at the claimed point, with no units because this x is a teaching coordinate.",
)

add(
    "What does the second derivative say?",
    "The examiner wants curvature, not a memorised label.",
    "The quadratic example.",
    "A positive second derivative means the slope is increasing, so the function turns upwards. A negative second derivative turns downwards. The test is local. It says nothing about a constraint sitting nearby.",
    "f''(x) = 2 everywhere on this quadratic. The curvature does not change with x, which is why one Newton step, or one exact line search, can finish it.",
    "Quoting f'' without evaluating the sign.",
    "Add a constraint that x is at most 0.2. The unconstrained minimum is now infeasible. What replaces the second-derivative test?",
    "State the sign and the decision it supports.",
)

add(
    "Why does the finite-difference step matter?",
    "The examiner wants truncation and noise, not a magic step.",
    "A derivative and a calculator.",
    "A central difference (f(x+h) - f(x-h)) / (2h) approximates the slope. Too large an h truncates the Taylor series. Too small an h can amplify roundoff or solver noise. For this smooth beam, h = 1e-4 m keeps the relative gap below 1e-6. That success does not travel to a noisy finite-element residual.",
    "The analytical depth slope at the reference section is negative: a deeper beam reduces stress. The central difference matches it closely at this h. The gap is the check, not a new physical constant.",
    "Using h = 0.1 m on a 0.30 m depth and calling the result the sensitivity.",
    "The stress now comes from a solver that jitters by 0.5 MPa. What happens to the difference as h shrinks?",
    "Quote h, the analytical slope, and the gap, each with MPa per metre.",
)

add(
    "When is an analytical slope preferred?",
    "The examiner wants the independent check made explicit.",
    "The closed-form beam.",
    "When the derivative exists in closed form, use it as the reference and let the finite difference audit the implementation. The analytical slope is not more physical. It is the same model, differentiated. A solver without an adjoint still needs a careful numerical slope.",
    "sigma = 0.75 w L^2 / (b d^2), with w depending on b d through self-weight. Differentiating in d is messy, which is why the code differentiates the stress function rather than asking the student to expand every term by hand. The finite difference then audits that derivative.",
    "Preferring the analytical slope because it looks exact, while the load model is still an assumption.",
    "Self-weight is removed, so w no longer depends on d. Which part of the derivative disappears, and does the sign stay negative?",
    "Say which slope is the reference and which slope is the audit.",
)

add(
    "Why can gradient descent stall?",
    "The examiner wants step size and conditioning, not a software complaint.",
    "One gradient step.",
    "A fixed step can overshoot, crawl, or stop on a flat region. From x = 0.1 on f(x) = (x - 0.4)^2, rate 0.2 moves to 0.22. The slope there is still not zero. Stopping because the step was small is not evidence of a minimum. A line search or a curvature step can do better on this quadratic, and still fail on a non-convex structural function.",
    "The update is x - rate * f'(x). Here f'(0.1) = -0.6, so the step is 0.12 and the new point is 0.22. The minimum remains 0.4.",
    "Stopping at the first iterate and calling it optimal.",
    "Double the rate. Do you pass the minimum, and how would you know?",
    "Give the start, the rate, the new point, and the value of the slope that remains.",
)

add(
    "What does one seed of a local search not prove?",
    "The examiner is blocking a global claim.",
    "A basin and a start point.",
    "A gradient method started at one point can find a local minimum in that basin. Another start can finish elsewhere when the function is not convex. One seed of NSGA-II has the same limitation: it is one run of a stochastic population method, not a certificate of the global Pareto front.",
    "The quadratic used here is convex, so the local minimum is global. The beam stress is not that quadratic. The course therefore refuses to export the quadratic result as a structural optimum.",
    "Saying the algorithm converged, therefore the design is the global best.",
    "Add a second basin by changing the objective. What extra evidence would you demand?",
    "Say convex or not, and match the claim to that fact.",
)

add(
    "What does a Lagrange multiplier mean on a bound?",
    "The examiner wants the geometry, not a memorised KKT list.",
    "A bound x at least 0.",
    "Minimise (x + 1)^2 subject to x at least 0. The unconstrained minimum is x = -1, which is infeasible. The constrained minimum is the bound x = 0. Stationarity of the Lagrangian, written so the inequality is -x at most 0, gives 2(x + 1) - lambda = 0. At x = 0, lambda = 2. The multiplier is the rate at which the optimal value would improve if the bound were loosened. It is not a stress.",
    "At the bound the constraint is active, so the multiplier may be nonzero. Inside the feasible region an inactive inequality has multiplier zero: that is complementary slackness. Here the constraint is active, and slackness holds because the constraint value is zero.",
    "Reciting all four KKT lines with no picture of the bound.",
    "Change the objective to (x - 1)^2 with the same bound. Where is the minimum, and what is lambda?",
    "Draw the feasible side, mark the active bound, and give lambda = 2 for this example only.",
)

add(
    "Why is complementary slackness not a slogan?",
    "The examiner wants the product of multiplier and constraint.",
    "The bound example.",
    "Complementary slackness says an inactive constraint exerts no force on the stationarity condition, and an active constraint may. The product of the multiplier and the constraint value is zero. If your optimum sits deep inside the stress limit, the stress multiplier should be zero. A nonzero multiplier on a loose constraint means the stationarity condition was assembled wrongly.",
    "For g = -x and x = 0, g is zero and lambda is 2. The product is zero. If a numerical report shows a large multiplier and a clearly negative g, the pair is not a KKT point of this problem.",
    "Saying slackness means the constraint does not matter.",
    "The stress constraint is violated by 5 MPa and the solver still reports a multiplier. Is that point optimal?",
    "Give one active constraint and one inactive constraint from a design you computed.",
)

add(
    "What does a factorial design buy, and what does it miss?",
    "The examiner wants the corner count and the hole in the middle.",
    "Two variables at two levels.",
    "Two variables at two levels give four corners. The classroom factorial uses breadth 0.10 m and 0.18 m with depth 0.20 m and 0.45 m. Those four runs show the extremes and the interaction of the two switches. They do not fill the interior, so a curve that bends between the corners is invisible.",
    "The count is 2^2 = 4. Adding a third two-level factor doubles it to 8. The cost is the point of the later surrogate: each new structural evaluation may be expensive.",
    "Treating four corners as a space-filling design.",
    "The interaction changes sign inside the box. Can the factorial see that sign change?",
    "State the four points and the region they do not cover.",
)

add(
    "Why is a Latin hypercube not a proof of coverage?",
    "The examiner wants stratification, not a magic sample.",
    "A unit square and a seed.",
    "A Latin hypercube places one point in each stratum of each variable. That avoids a collapsed one-dimensional margin. It does not guarantee a large minimum distance, and a different seed produces a different set. The project uses SciPy, 32 points, seed 12. The browser picture uses a smaller classroom stratified generator and says so.",
    "The map from the unit square uses the physical bounds. A point that leaves the unit square is rejected before it becomes a beam. Seed 12 must be reported with the count, or the table cannot be repeated.",
    "Saying the hypercube is random therefore it is unbiased for every purpose.",
    "The response depends on a ratio the margins do not control. What can the hypercube still miss?",
    "Give the count, the seed, and one property the design does not guarantee.",
)

add(
    "What is the difference between a local slope and a global sensitivity?",
    "The examiner wants the locality of the derivative.",
    "A derivative at one section.",
    "The depth slope at one section says how stress changes for a small move at that section. A global sensitivity asks how the output varies across the design box, often by attributing variance. The classroom bars are local. They are not Sobol indices. A variance-based index needs a stated input distribution; without that distribution the percentage is not defined.",
    "At the reference section the analytical depth slope is negative and large in MPa per metre. Moving to a shallow section can change both the value and the ranking of breadth versus depth. One point does not rank the variables for the whole box.",
    "Calling the larger bar the global driver of the design.",
    "The live load is now uncertain too. Does the local geometric slope answer that question?",
    "Say the point at which the slope was taken, and refuse a global percentage you did not compute.",
)

add(
    "Name the uncertainty before you sample it",
    "The examiner wants the six-way split, not the word uncertainty.",
    "A measurement and a model.",
    "Aleatory variability would still be there with a perfect model, such as a load that truly varies. Epistemic uncertainty is lack of knowledge. Parameter uncertainty, measurement error, model-form error, and numerical error are different members of that family. Sampling a uniform live-load box studies one assumed parameter uncertainty. It does not measure model-form error.",
    "The classroom box draws live load from 20 kN/m to 60 kN/m around the nominal 40 kN/m. The section stays fixed. The histogram is the push-forward of that box through the stress formula.",
    "Calling every scatter epistemic, or calling every scatter a code safety factor.",
    "The beam formula itself is wrong by 10 percent because shear deflection was ignored. Which uncertainty is that, and does a larger Monte Carlo fix it?",
    "Name one aleatory candidate and one model-form candidate in the beam study.",
)

add(
    "Why is a uniform box not site data?",
    "The examiner wants the assumption in the open.",
    "The Monte Carlo lesson.",
    "A uniform draw between two invented bounds is a teaching distribution. It is not a survey of site loads and not a code combination. Change the bounds and the exceedance rate changes. The seed makes the teaching draw repeatable. Repeatable is not the same as realistic.",
    "The generator is the shared linear congruential step used by the JavaScript twin, seed 7. Sixty-four samples are enough to show a spread. They are not enough to support a rare-event probability.",
    "Reporting the histogram as the load distribution of the building.",
    "The upper bound of the box doubles. What must you recompute before you talk about the 120 MPa limit?",
    "State the distribution, the bounds, and the fact that they were chosen.",
)

add(
    "What does a Monte Carlo exceedance rate mean at 64 samples?",
    "The examiner wants a fraction with a sample size.",
    "The uniform box and the stress limit.",
    "The exceedance rate is the fraction of the 64 draws whose stress exceeds 120 MPa. At the reference section and seed 7 that fraction is about 0.297. It is an estimate under the box assumption. It is not P[failure] in a code sense, and it is not stable in the last digit if the sample grows.",
    "The empirical 0.9 quantile uses the sorted sample at index floor(0.9 * (n - 1)). With n = 64 that index is fixed by the rule. A different quantile rule would move it. The course keeps one rule so the twin matches.",
    "Quoting 0.297 as a reliability index.",
    "You may draw only 16 samples. Could the exceedance fall below 0.1 by luck?",
    "Give the fraction, the sample size, the seed, and the limit in MPa.",
)

add(
    "Why can a small sample pass a chance constraint by luck?",
    "The examiner wants the difference between an estimate and a requirement.",
    "The exceedance rate.",
    "A chance constraint asks for P[g at most 0] at least 1 - alpha. An estimate from 16 or 64 draws can sit on the lucky side of alpha even when a larger sample would not. The classroom gate therefore refuses a calibration-style claim below 200 samples, and even then it is only a teaching gate.",
    "If the estimated exceedance is 0.297 and alpha is 0.1, the gap is positive and the requirement is missed. A later seed that produced 0.08 would still be 64 draws from an assumed box.",
    "Declaring the design reliable because one sample satisfied alpha.",
    "Alpha becomes 0.4. The same sample now passes. Did the beam become safer?",
    "Separate the estimated rate, alpha, and the sample size.",
)

add(
    "Why build a surrogate?",
    "The examiner wants the cost of the original model.",
    "An expensive analysis and a cheap formula.",
    "A surrogate is a cheap approximation trained on expensive evaluations, used to propose candidates. It does not replace the model that will accept the design. The classroom beam is cheap, so the surrogate is pedagogical. In the diagrid study the expensive model is the OpenSees analysis, and the Gaussian process is the stand-in used during search.",
    "Training data are pairs (x, y) from the original model. Prediction interpolates or smooths those pairs. Extrapolation leaves the convex hull or the sampled range and the uncertainty should grow. A prediction outside that range is a proposal, not a result.",
    "Saying the surrogate is the analysis because the plot looks smooth.",
    "The original model is now cheap enough to run for every candidate. What remains the reason to keep the surrogate?",
    "Name the original model and the approximation in one sentence each.",
)

add(
    "What does predictive variance in a Gaussian process actually mean?",
    "The examiner wants the formula's meaning, not a probability slogan.",
    "A kernel and a fitted process.",
    "The predictive variance is the process's own uncertainty about the latent function at x, after conditioning on the training pairs and the kernel. In the teaching model it is k(x,x) minus the quadratic form of the cross-covariance with the inverse kernel matrix. It grows when x leaves the training depths. It is not a calibrated probability that the beam stress falls inside a band, and it is not the error of a future OpenSees run unless that coverage has been measured.",
    "The teaching kernel is a squared exponential with length 0.08 m and a noise of 1e-6 on the diagonal. The prior mean is the training mean. At depth 0.36 m the standard deviation is about 10.5 MPa. At depth 0.08 m, outside the training depths, it is about 83 MPa. The Matérn 5/2 kernel in the research code is a different kernel.",
    "Calling one standard deviation a 68 percent chance.",
    "The noise term is increased by several orders of magnitude. Does the predictive variance away from the data have to shrink?",
    "Write the band as mean plus and minus kappa sigma, then say what was not calibrated.",
)

add(
    "Why does the teaching GP widen outside the training depths?",
    "The examiner wants extrapolation made visible.",
    "The five training depths.",
    "The training depths are 0.16, 0.24, 0.32, 0.40, and 0.48 m at breadth 0.12 m. A query at 0.08 m is outside that set. The squared-exponential correlation with every training point decays, so the process falls back toward the prior and the variance rises. A search that walks into that region is not using a confident interpolation.",
    "The absolute error at the inside query is a separate number from the standard deviation. Reporting only the standard deviation hides the bias. Reporting only the error hides the fact that a new point was not the training fit.",
    "Trusting the mean outside the training range because the curve is smooth.",
    "Add a training point at 0.08 m. What should happen to the outside standard deviation, and what must you not claim until you recompute it?",
    "Quote the inside and outside standard deviations and the training interval.",
)

add(
    "Why is the teaching kernel not the research kernel?",
    "The examiner wants the two programs kept apart.",
    "Both kernels by name.",
    "The browser and the classroom snapshot use a one-dimensional squared exponential so that JavaScript and Python can share the arithmetic. The project script and the diagrid study use a Matérn 5/2 kernel inside scikit-learn, with a white-noise kernel. Same word, Gaussian process, does not mean the same predictor. The page does not run scikit-learn.",
    "Matérn 5/2 has nu = 2.5. It is mean-square smoother than a once-differentiable Matérn and rougher than a squared exponential. The research artifact names ConstantKernel * Matern(nu=2.5) + WhiteKernel. The course does not claim the classroom kernel bounds equal the research bounds.",
    "Saying the pictures are the diagrid surrogate.",
    "You change nu to 1/2. Which qualitative behaviour of sample paths changes, and which beam result must you refuse to keep?",
    "Name the kernel in the picture and the kernel in the file you would cite.",
)

add(
    "When is grouped cross-validation more appropriate than random cross-validation?",
    "The examiner wants dependence between rows.",
    "A group label that is not the target.",
    "Use a grouped split when rows share a configuration, a geometry family, or a repeated analysis, so that a random split would put a sibling in the training set. The classroom table has four groups of four. A random test of indices 3, 7, 11, and 15 leaves siblings in training and produces an R2 near 1. Holding out group 3, whose values sit near 430, produces a large negative R2 because the predictor can only offer the mean of the other groups. The beam's own GroupKFold is a separate report and is not this table.",
    "R2 = 1 - SS_res / SS_tot on the test rows only. The grouped test has four rows. The train has twelve. A negative R2 means the predictions are worse than predicting the test mean. It is the right warning, not a bug to hide.",
    "Choosing the split that gives the prettier score.",
    "The groups are actually independent repeats. What might a grouped split then cost you, and how would you know?",
    "Give both scores, both test counts, and the reason the rows are related.",
)

add(
    "Why can a surrogate have a high R^2 but still be unsafe for candidate selection?",
    "The examiner wants the tail, not the average fit.",
    "R2 and a limit.",
    "R2 summarises squared error relative to the scatter of the test values. A model can track the cloud and still be on the wrong side of a limit for the designs you might build. The sibling table shows a high random-split R2 that disappears when the group is held out. The diagrid NiTi residual model has a negative out-of-fold R2 even while other targets look strong. Screening does not use that residual target, but a high carbon R2 is not evidence the residual model is safe.",
    "A candidate screen needs the error where the constraint binds, and it needs the split that matches how new designs differ from old ones. Average R2 does not locate that error.",
    "Accepting the search because the training R2 was 0.99.",
    "The high R2 was computed on the training rows. What do you report instead?",
    "Give one score that looked strong and one decision it cannot support.",
)

add(
    "Why is an upper-confidence-bound calculation not automatically a calibrated safety guarantee?",
    "The examiner wants coverage evidence before the 95 percent word.",
    "Mean, sigma, and kappa.",
    "mu + 1.96 sigma is an upper confidence bound only as arithmetic. It is a calibrated 95 percent upper bound if the predictive distribution is right and the coverage has been checked. The classroom 20-row table has coverage 0.75 at kappa 1.96, with 3 false-safe rows. The calibration gate rejects that table. The diagrid artifact labels the same arithmetic ucb_95 and records a UCB false-safe rate of 0 on 160 held-out rows. Zero observed false-safe rows is not a proof of zero risk.",
    "False-safe means the screen calls the response safe while the truth exceeds the limit. One teaching row is truth 140 MPa, mean 110 MPa, standard deviation 5 MPa: 110 + 1.96 * 5 = 119.8, which is at most 120, so the screen is false-safe. False-conservative is the opposite mistake.",
    "Saying 1.96 means 95 percent because a normal table says so.",
    "Kappa is raised until the false-safe count on this table is zero. Have you calibrated the interval?",
    "Quote coverage, the false-safe count, and the sample size before you use the word calibrated.",
)

add(
    "When do you maximise an uncertain benefit, and when do you raise the upper side of a harm?",
    "The examiner wants the sign of the decision.",
    "The UCB expression.",
    "If the quantity is a benefit you want to be large, mu + kappa sigma favours places that might be better than the mean, and larger kappa explores more. If the quantity is a harm you must keep below a limit, the conservative screen is mu + kappa sigma at most the limit. The arithmetic is the same. The decision is not. Using the lower side of a harmful stress is the optimistic screen.",
    "The classroom stress is a harm. The project screen on a harmful response asks whether the upper side clears 120 MPa. The diagrid search uses the upper side on peak drift and gravity deflection, and it uses the mean only on carbon.",
    "Maximising mu + kappa sigma of stress and calling that a safe search.",
    "Carbon is now the uncertain harm and drift is the benefit. Which side of which prediction do you constrain?",
    "Write one benefit rule and one harm rule with the same kappa.",
)

add(
    "How can a Pareto front be misleading?",
    "The examiner wants a front that is only non-dominated inside a bad set.",
    "Dominance for two minimised objectives.",
    "A point is dominated if another point is no worse in every objective and better in one. The non-dominated set of a grid, a population, or one seed is the front of that set. It can miss the true trade-off, hide an unstated constraint, or compare objectives whose units make the picture look decisive. The classroom 3 by 3 grid has 6 non-dominated designs out of 9. That count is not the global front.",
    "Both carbon and stress are minimised. A point with slightly higher carbon and much lower stress can be non-dominated and still be impractical if the stress is already far below the limit. Dominance does not know about the limit unless the limit is in the problem.",
    "Calling the plotted curve the optimal trade-off of the structure.",
    "A third objective, constructability, would reject half of the cyan points. What is the plotted front then?",
    "State the set the front belongs to, and one objective the picture omitted.",
)

add(
    "Why can a technically feasible optimum be impractical?",
    "The examiner wants a constraint that was never written down.",
    "A feasible point and a site.",
    "Feasible means the stated constraints are satisfied. The stated problem can omit fabrication, transport, architectural depth, cost of connections, or a code clause the author has not confirmed. The reference beam can pass 120 MPa and L/250 and still be a section nobody will roll. The optimum of the written problem is not the optimum of the unwritten one.",
    "The KKT conditions certify optimality for the constraints that were included. An omitted constraint is not inactive. It is absent. No multiplier will reveal it.",
    "Equating feasible with buildable.",
    "The only available plate is 10 mm thinner than the optimum. Is the computed point still the design you would defend?",
    "Name one constraint that was written and one that was not.",
)

add(
    "What does an NSGA-II seed comparison reveal?",
    "The examiner wants stability across runs, not a new optimum.",
    "Population, generations, and seeds.",
    "NSGA-II sorts a population into non-dominated fronts and uses crowding distance to spread a front. Selection, crossover, mutation, and elitism are stochastic unless a seed fixes them. Comparing seeds 7, 19, and 42 shows whether the re-evaluated candidates jump around. The unconstrained set can contain an infeasible design. The constrained feasible set cannot. Agreement does not prove the global front. Disagreement warns that one seed was a thin basis for a decision.",
    "The teaching calls use pymoo NSGA2 with population 16, 12 generations, and eliminate_duplicates true. The unconstrained call passes no inequality. The constrained call passes n_ieq_constr = 2, using the analytical beam stress and deflection gaps. Crossover and mutation are not arguments of those calls, so they are pymoo's defaults for the installed version. The version is recorded in the results file. One seed is not a certificate. An infeasible candidate is not a verified feasible design.",
    "Publishing the prettiest of three seeds as the answer.",
    "All three seeds agree to three significant figures. What do you still refuse to claim?",
    "Give the population, the generations, the seeds, and the version you actually imported.",
)

add(
    "What is missing when crossover and mutation are not set?",
    "The examiner wants an honest software report.",
    "The pymoo call.",
    "If the call does not pass a crossover or a mutation operator, a reader cannot recover those choices from the paper text alone. They are whatever the installed pymoo uses. The course records that omission instead of inventing SBX parameters. The diagrid meta records algorithm, population, generations, and seed, and does not record crossover or mutation either.",
    "Reproducibility needs the version because defaults can move. A results file that names pymoo's version is the evidence. A sentence that says standard NSGA-II is not.",
    "Filling in textbook SBX numbers that the call never set.",
    "You update pymoo and the front moves. Which record tells you the update is even a candidate cause?",
    "Say what was set, what was default, and where the version is written.",
)

add(
    "When would a deterministic constraint be inadequate?",
    "The examiner wants a requirement that is genuinely probabilistic.",
    "g(x) at most 0, and a random xi.",
    "A deterministic constraint treats the response as a single number. It is inadequate when the decision must survive a stated scatter in loads, materials, or model error, and when being safe at the nominal point does not imply being safe often enough. The chance form is P[g(x, xi) at most 0] at least 1 - alpha. That statement still needs a distribution for xi and a sample large enough for the probability you claim.",
    "The classroom exceedance near 0.3 at alpha 0.1 misses a chance requirement even though the nominal reference stress is below 120 MPa. The nominal check and the chance check answer different questions.",
    "Adding a factor of safety and calling it a probability.",
    "Alpha is 1 in a million. What sample, or what tail model, would you need before you would say the requirement was checked?",
    "Write both the deterministic g and the chance statement, and say which one you actually evaluated.",
)

add(
    "What sample size would you demand before a reliability claim?",
    "The examiner wants modesty about rare events.",
    "The 64-sample rate.",
    "A claim about a probability near alpha needs enough events, or a tail model with its own evidence. Sixty-four uniform draws can illustrate a miss. They cannot support a small alpha. The classroom calibration gate asks for at least 200 samples and coverage within 0.02 of the claim, and it still calls that a gate rather than a proof. Structural reliability codes are outside this course and must be cited from the clause, not invented.",
    "Zero failures in n trials does not prove the probability is zero. A crude upper sense of a rare rate still depends on a model. The course refuses to turn a zero count into a guarantee.",
    "Saying n = 64 is plenty because the histogram looks smooth.",
    "You observe zero exceedances in 64 draws. What sentence are you willing to say, and what sentence are you not?",
    "Match the sample size to the strength of the sentence.",
)

add(
    "How can a carbon objective change when the functional unit changes?",
    "The examiner wants the denominator.",
    "A mass, an area, and a life.",
    "Carbon per beam, per metre, per square metre of shaded canopy, or per year of service are different objectives. Rankings can reverse when the denominator changes. The classroom functional unit is one 6 m beam, and the boundary is A1-A3 fossil steel at 1.55 kgCO2e/kg. The diagrid objective is predicted total intensity per shaded square metre, including A1-A3 and one design-event repair. Neither is a whole-life result.",
    "If two beams have the same mass per metre but different spans, carbon per beam and carbon per metre rank them differently. The optimiser will follow the objective you wrote, including a denominator you did not mean.",
    "Calling every carbon number the carbon of the building.",
    "You divide by floor area instead of by beam count. Which designs become attractive, and what did you not measure?",
    "State the number, the unit, the boundary, and the functional unit in one sentence.",
)

add(
    "Why is A1-A3 not a whole-life result?",
    "The examiner wants the boundary kept visible.",
    "A factor and a life cycle.",
    "A1-A3 counts production of the materials in the stated inventory. It omits transport, construction, use, repair, and end of life unless those modules are added and named. The classroom beam stops at A1-A3 steel. The diagrid function adds a specified single-event repair and then divides by shaded area. Adding repair does not complete the life cycle. A homepage ShellBench count is a different study and is not recomputed here.",
    "The beam carbon is mass times 1.55. Mass is density times volume. At the reference section that product is the snapshot carbon. Changing the factor without changing the boundary still leaves the result inside A1-A3.",
    "Adding the words life cycle to an A1-A3 table.",
    "Operational energy dominates the life you care about. What can an A1-A3 optimum still get wrong?",
    "Point to the modules included and the modules not included.",
)

add(
    "What is the expensive model in the diagrid study?",
    "The examiner wants the solver, not the surrogate.",
    "The source map.",
    "The expensive model is OpenSeesPy 3.8.0.0: elastic beam-column members and a corotational truss fuse using SelfCentering or Steel02. It is not the standalone niti_update, which the optimiser calls only for a constitutive metadata check, and it is not a fibre section. Each of 80 designs, seed 42, is analysed for two fuse types, with a static equilibrium gate and a seismic run at 0.40 g, seed 101, for 1800 steps.",
    "The surrogate is trained on those outputs. Predicting from the Gaussian process does not execute OpenSees. Certification of a shortlisted point runs OpenSees again. The course did not repeat that campaign.",
    "Saying the Gaussian process is the structural model.",
    "The fuse material is changed but the surrogate is not retrained. Which object is now wrong?",
    "Name the element types and the file that builds them.",
)

add(
    "What does the diagrid validation split actually test?",
    "The examiner wants the group label and the refit.",
    "GroupKFold.",
    "The artifact says 4-fold GroupKFold by span quartile, with fold sizes 20, 20, 20, and 20. That asks whether a model trained on some span bands predicts the held-out span band. It does not test a new fuse type, a new ground motion, or a design outside the original bounds. The regressors used in the search are refit on all 80 rows, so the search model is not the out-of-fold model.",
    "Out-of-fold R2 for steel peak drift is 0.37915444109508134. For NiTi residual drift it is -0.1542986705252969. Those numbers are from pareto_canopies.json at the inspected commit. They are not Course 12 outputs.",
    "Reporting the full-data training score as the validation.",
    "The next canopy has a span outside 14 m to 28 m. What does the quartile split not tell you?",
    "Give the split, the fold size, and one target whose score is weak.",
)

add(
    "What does the diagrid acquisition prioritise?",
    "The examiner wants the constrained quantities named.",
    "The _evaluate function.",
    "The search minimises predicted carbon intensity, using the mean, and maximises span by minimising negative span. The upper confidence bound, mean + 1.96 standard deviations, is applied to peak drift and to gravity deflection, not to carbon. It prioritises candidates whose uncertain harmful responses still clear those screens. It does not prioritise exploration of carbon.",
    "G contains peak UCB minus 2, and gravity UCB minus span times 1000 / 250. A point can have an attractive mean drift and still be infeasible on the upper side. The JSON key ucb_95 names this arithmetic. It does not prove calibration.",
    "Saying the acquisition maximises uncertainty everywhere.",
    "You move the 1.96 factor onto carbon as well. What decision did you just change?",
    "Say which outputs use the mean and which use the upper side.",
)

add(
    "What happens when the optimiser searches outside the surrogate's training domain?",
    "The examiner wants extrapolation treated as a proposal.",
    "Training bounds and a predictive variance.",
    "Outside the sampled designs the kernel correlation falls and the predictive variance grows, as the teaching process shows at depth 0.08 m. The mean can look plausible and be wrong. A constraint written on that mean can pass a point the original model will reject. The diagrid decoder also snaps divisions onto {6, 8, 10, 12}; a continuous optimiser coordinate is not automatically a buildable division.",
    "The teaching outside standard deviation is much larger than the inside one. That is a warning light, not a corrected prediction. The repair is to evaluate the original model, or to add a point and refit, not to shrink kappa until the picture looks calm.",
    "Clipping the variance and keeping the mean.",
    "The search proposes a span of 40 m. The training spans stop at 28 m. What do you run before you discuss that span?",
    "Show one outside query and the original-model check you would require.",
)

add(
    "Why must expensive analyses verify selected candidates?",
    "The examiner wants the surrogate put back in its place.",
    "A shortlist and an original model.",
    "The surrogate proposes. The original model disposes. In the classroom, every NSGA-II candidate is re-evaluated with the beam formulae, and the non-dominated set is recomputed on those beam values. In the diagrid study, certification re-runs OpenSees and can reject a point the surrogate called safe. The stored meta records 8 attempts and 0 rejections. Eight quiet attempts are not a warranty for the next point.",
    "Optimisation is the search. Verification asks whether the chosen equations and program were solved for that candidate. Validation would ask whether the model matches the physical structure. A passing unit test is none of those three by itself.",
    "Skipping the reanalysis because the surrogate R2 was high.",
    "The reanalysis disagrees by more than the predictive standard deviation. Which number do you design with?",
    "Point to the file or function that repeats the original model.",
)

add(
    "Which diagrid conclusion is not supported by a zero false-safe count?",
    "The examiner wants the sample size kept next to the zero.",
    "The false-safe definition.",
    "A zero UCB false-safe rate on 160 held-out rows means that, on those rows, no actually unsafe case was called safe by mean + 1.96 sigma. It does not mean the probability is zero, the interval is calibrated, or the next design is safe. The mean screen on the same rows has rate 0.05. The course reports both.",
    "False-safe in that code is an unsafe truth together with a safe call. The denominator for the pooled rate is the held-out count, 160, not only the unsafe subset. Quoting the rate without the denominator changes the sentence.",
    "Writing that the UCB guarantees safety because the rate was zero.",
    "The next 160 rows contain one false-safe case. Was the original sentence a proof?",
    "Quote the rate, the count, and the sentence you will not add.",
)

add(
    "How would you defend a surrogate-assisted design decision to a structural engineering professor?",
    "The examiner wants a defence with limits, not a tour of the software.",
    "The whole course.",
    "State the decision, the original model, the training design and its seed, the split and the out-of-fold errors, the difference between predictive spread and observed error, the search settings and the version, the candidates re-analysed on the original model, the carbon boundary and functional unit, and the decision you still would not sign. Offer the source file for every research number. Do not offer a training score as validation or a browser picture as a solver run.",
    "The professor can change one assumption: the group label, kappa, the functional unit, or the seed. A defence that collapses under one of those changes was a fitted story. The classroom tools exist so each of those changes can be recomputed.",
    "Leading with the algorithm name and a plot of the front.",
    "The professor asks you to double the live load. Which objects must be rebuilt, and which sentences survive untouched?",
    "Give a four-sentence defence and one sentence you refuse to say.",
)

add(
    "What would you still refuse to sign?",
    "The examiner wants a limit that survives a successful run.",
    "A finished project file.",
    "Refuse to sign that the teaching front is the global Pareto front, that the Gaussian-process band is a calibrated 95 percent structural safety statement, that A1-A3 beam steel is the life-cycle carbon of a building, that the diagrid campaign was reproduced, or that a browser mark is evidence of engineering mastery. Sign the arithmetic you recomputed and the file you read.",
    "The results file can be deterministic given the seed and the versions, and still be the wrong model. Reproducibility is not validation. A clean test log is not a measured beam.",
    "Signing the report because the tests passed.",
    "A laboratory measurement arrives and disagrees with the beam formula. Which signature do you withdraw?",
    "List three sentences you will not put in the conclusion.",
)
