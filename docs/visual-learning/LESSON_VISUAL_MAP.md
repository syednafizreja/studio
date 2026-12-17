# Lesson visual map

The registry in `src/learn/map.js` is the source of truth. The older expectation of 248 lessons in 14 courses is not this tree.

Count: 264 lessons in 16 courses.

The learning objective is the lesson's own stand paragraph, or its description when a stand is absent. The visual calls the course function named in the plan. It does not replace the lesson text.

## Course 01. Engineering Mathematics and Computational Foundations

9 lessons. From physical intuition to your first verified engineering program.

### 01-00 00-entering.html

- Lesson ID: 01-00
- Title: Entering computational engineering
- Actual learning objective: A calculation answers the question you wrote down. It does not replace the question.
- Main concept to visualise: The program has to print the same joint the figure shows.
- Best visual form: The worked cable joint beside the value a script must match.
- Whether interaction is useful: Yes
- Required inputs: None. The worked joint stays fixed so the program can be checked.
- Outputs: Tension A and tension B.
- Equations connected to the visual: The same sum Fx = 0 and sum Fy = 0 as the joint lesson.
- Expected learner action: Read the figure, then compare it with the program output.
- Verification check: The numbers are workedJoint, not a second formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 01-01 01-quantities.html

- Lesson ID: 01-01
- Title: Quantities, units and measurement
- Actual learning objective: A number without a unit is not yet an engineering quantity. Two numbers with different units are not yet a sum.
- Main concept to visualise: A quantity keeps its unit when it changes scale.
- Best visual form: A mass and its weight, with the unit named on both.
- Whether interaction is useful: Yes
- Required inputs: Mass in kilograms.
- Outputs: Weight in newtons.
- Equations connected to the visual: W = m g, with g = 9.80665 m/s^2 from the course module.
- Expected learner action: Change the mass and read the weight.
- Verification check: The weight equals the course function weightN.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table yes, code yes, marked equation or superscript yes.

### 01-02 02-coordinates.html

- Lesson ID: 01-02
- Title: Coordinates and vectors
- Actual learning objective: An arrow has a length and a way of pointing. A coordinate system is the agreement about which way is which.
- Main concept to visualise: A force has components on the stated axes.
- Best visual form: An arrow, its x component, and its y component.
- Whether interaction is useful: Yes
- Required inputs: Magnitude in kilonewtons and angle from the positive x axis.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Turn the angle and watch both components.
- Verification check: The components come from components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 01-03 03-components.html

- Lesson ID: 01-03
- Title: Vector components and trigonometry
- Actual learning objective: θ is measured from the positive x-axis, anticlockwise. The sign of a component is the direction.
- Main concept to visualise: A force has components on the stated axes.
- Best visual form: An arrow, its x component, and its y component.
- Whether interaction is useful: Yes
- Required inputs: Magnitude in kilonewtons and angle from the positive x axis.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Turn the angle and watch both components.
- Verification check: The components come from components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure yes, table yes, code yes, marked equation or superscript no.

### 01-04 04-equilibrium.html

- Lesson ID: 01-04
- Title: Vector addition and engineering equilibrium
- Actual learning objective: The cables pull. The joint stays. Equilibrium is the sum, not the absence of force.
- Main concept to visualise: Two cable tensions balance a downward load.
- Best visual form: Two arrows, a load arrow, and the residual.
- Whether interaction is useful: Yes
- Required inputs: Downward load in kilonewtons. Angles stay at the worked joint.
- Outputs: Two tensions and the residual magnitude.
- Equations connected to the visual: Sum Fx = 0 and sum Fy = 0.
- Expected learner action: Change the load. Predict the tensions before the numbers open.
- Verification check: The residual magnitude from twoCableJoint is at roundoff.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure yes, table no, code yes, marked equation or superscript yes.

### 01-05 05-python.html

- Lesson ID: 01-05
- Title: Python from absolute zero
- Actual learning objective: A program is a written procedure. The first names in it are a mass, a length, and a force.
- Main concept to visualise: The program has to print the same joint the figure shows.
- Best visual form: The worked cable joint beside the value a script must match.
- Whether interaction is useful: Yes
- Required inputs: None. The worked joint stays fixed so the program can be checked.
- Outputs: Tension A and tension B.
- Equations connected to the visual: The same sum Fx = 0 and sum Fy = 0 as the joint lesson.
- Expected learner action: Read the figure, then compare it with the program output.
- Verification check: The numbers are workedJoint, not a second formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 01-06 06-first-program.html

- Lesson ID: 01-06
- Title: Your first engineering calculation in Python
- Actual learning objective: The hand result from lesson 04 comes first. The program is that result, written so a computer can repeat it.
- Main concept to visualise: The program has to print the same joint the figure shows.
- Best visual form: The worked cable joint beside the value a script must match.
- Whether interaction is useful: Yes
- Required inputs: None. The worked joint stays fixed so the program can be checked.
- Outputs: Tension A and tension B.
- Equations connected to the visual: The same sum Fx = 0 and sum Fy = 0 as the joint lesson.
- Expected learner action: Read the figure, then compare it with the program output.
- Verification check: The numbers are workedJoint, not a second formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 01-07 07-verification.html

- Lesson ID: 01-07
- Title: Verification and engineering judgement
- Actual learning objective: Predict the change before you run the program. A correct solve of the wrong model is still the wrong model.
- Main concept to visualise: The program has to print the same joint the figure shows.
- Best visual form: The worked cable joint beside the value a script must match.
- Whether interaction is useful: Yes
- Required inputs: None. The worked joint stays fixed so the program can be checked.
- Outputs: Tension A and tension B.
- Equations connected to the visual: The same sum Fx = 0 and sum Fy = 0 as the joint lesson.
- Expected learner action: Read the figure, then compare it with the program output.
- Verification check: The numbers are workedJoint, not a second formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 01-08 08-mini-project.html

- Lesson ID: 01-08
- Title: Mini project and oral defence
- Actual learning objective: A new joint, done before the solution key. The mark is yours to apply. It is not a certificate.
- Main concept to visualise: The program has to print the same joint the figure shows.
- Best visual form: The worked cable joint beside the value a script must match.
- Whether interaction is useful: Yes
- Required inputs: None. The worked joint stays fixed so the program can be checked.
- Outputs: Tension A and tension B.
- Equations connected to the visual: The same sum Fx = 0 and sum Fy = 0 as the joint lesson.
- Expected learner action: Read the figure, then compare it with the program output.
- Verification check: The numbers are workedJoint, not a second formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table yes, code yes, marked equation or superscript yes.

## Course 02. Python for Engineering and Scientific Computing

14 lessons. From your first Python program to reproducible engineering computations.

### 02-00 00-environment.html

- Lesson ID: 02-00
- Title: The engineering computing environment
- Actual learning objective: A place where a force can be calculated again, by you or by someone else.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 02-01 01-variables.html

- Lesson ID: 02-01
- Title: Variables, types and expressions
- Actual learning objective: A name holds a number. The unit lives in the name only if you keep it there.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-02 02-decisions.html

- Lesson ID: 02-02
- Title: Decisions and repetition
- Actual learning objective: The same bar, six forces, and a rule for what counts as above a limit.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-03 03-functions.html

- Lesson ID: 02-03
- Title: Functions and modular programming
- Actual learning objective: One definition of elongation. Every later lesson calls it.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-04 04-structures.html

- Lesson ID: 02-04
- Title: Engineering data structures
- Actual learning objective: One bar is a dictionary. Six forces are a list. A section is a pair you do not reorder by accident.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-05 05-errors.html

- Lesson ID: 02-05
- Title: Errors, debugging and defensive programming
- Actual learning objective: A failed area is an error message. It is not a stress of zero.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 02-06 06-files.html

- Lesson ID: 02-06
- Title: Files, engineering data and reproducibility
- Actual learning objective: The input file stays the input. A run writes a result and a note about what it ran.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-07 07-numpy.html

- Lesson ID: 02-07
- Title: NumPy foundations
- Actual learning objective: The same six stresses, one array expression, checked against the loop.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-08 08-matplotlib.html

- Lesson ID: 02-08
- Title: Scientific visualisation with Matplotlib
- Actual learning objective: A figure is an argument about the numbers. The axis is part of the argument.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-09 09-scipy.html

- Lesson ID: 02-09
- Title: SciPy and numerical computation
- Actual learning objective: Every numerical call in this lesson has a hand result beside it.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 02-10 10-pandas.html

- Lesson ID: 02-10
- Title: pandas and engineering datasets
- Actual learning objective: A table can remember a missing cell. Filling that cell is a new claim.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-11 11-testing.html

- Lesson ID: 02-11
- Title: Automated testing and verification
- Actual learning objective: A test records an expectation. A passing suite is not a valid physical model.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-12 12-git.html

- Lesson ID: 02-12
- Title: Git, research projects and reproducibility
- Actual learning objective: A result that cannot be rerun from named files is a story, not a computation.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 02-13 13-project.html

- Lesson ID: 02-13
- Title: Integrated scientific computing project
- Actual learning objective: Build the bar study yourself. The page does not grade you and does not certify you.
- Main concept to visualise: A name in a program is a force with a unit, not a bare number.
- Best visual form: Boxes for the name, the value, and the components.
- Whether interaction is useful: Yes
- Required inputs: Force magnitude.
- Outputs: Fx and Fy.
- Equations connected to the visual: Fx = F cos theta, Fy = F sin theta.
- Expected learner action: Change F and see which box changes.
- Verification check: The page does not run Python. The boxes use components2d.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 03. Engineering Mathematics I: Calculus and differential equations

16 lessons. Understand change, accumulation and the mathematical laws governing engineering systems.

### 03-00 00-modelling.html

- Lesson ID: 03-00
- Title: Mathematical modelling and functions
- Actual learning objective: A symbol is a quantity with a role, a unit, and a domain.
- Main concept to visualise: The derivative is the slope of the course motion polynomial.
- Best visual form: The curve s(t), a secant, and the derivative value.
- Whether interaction is useful: Yes
- Required inputs: Time t in seconds.
- Outputs: s, the exact slope, and a central difference.
- Equations connected to the visual: s(t) from motion in maths.js. The slope is motionVelocity.
- Expected learner action: Move t and compare the difference with the exact slope.
- Verification check: The central difference uses centralDifference on motion.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-01 01-algebra.html

- Lesson ID: 03-01
- Title: Algebraic foundations
- Actual learning objective: Rearrange a relation without dropping its units.
- Main concept to visualise: The derivative is the slope of the course motion polynomial.
- Best visual form: The curve s(t), a secant, and the derivative value.
- Whether interaction is useful: Yes
- Required inputs: Time t in seconds.
- Outputs: s, the exact slope, and a central difference.
- Equations connected to the visual: s(t) from motion in maths.js. The slope is motionVelocity.
- Expected learner action: Move t and compare the difference with the exact slope.
- Verification check: The central difference uses centralDifference on motion.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-02 02-limits.html

- Lesson ID: 03-02
- Title: Limits and continuity
- Actual learning objective: An instantaneous rate is a limit, because the step cannot be zero inside the quotient.
- Main concept to visualise: The derivative is the slope of the course motion polynomial.
- Best visual form: The curve s(t), a secant, and the derivative value.
- Whether interaction is useful: Yes
- Required inputs: Time t in seconds.
- Outputs: s, the exact slope, and a central difference.
- Equations connected to the visual: s(t) from motion in maths.js. The slope is motionVelocity.
- Expected learner action: Move t and compare the difference with the exact slope.
- Verification check: The central difference uses centralDifference on motion.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-03 03-derivatives.html

- Lesson ID: 03-03
- Title: Derivatives from first principles
- Actual learning objective: Velocity is the limit of average velocity, derived before any shortcut.
- Main concept to visualise: The derivative is the slope of the course motion polynomial.
- Best visual form: The curve s(t), a secant, and the derivative value.
- Whether interaction is useful: Yes
- Required inputs: Time t in seconds.
- Outputs: s, the exact slope, and a central difference.
- Equations connected to the visual: s(t) from motion in maths.js. The slope is motionVelocity.
- Expected learner action: Move t and compare the difference with the exact slope.
- Verification check: The central difference uses centralDifference on motion.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-04 04-rules.html

- Lesson ID: 03-04
- Title: Differentiation rules
- Actual learning objective: Products, quotients and chains, then the second derivative as acceleration.
- Main concept to visualise: The derivative is the slope of the course motion polynomial.
- Best visual form: The curve s(t), a secant, and the derivative value.
- Whether interaction is useful: Yes
- Required inputs: Time t in seconds.
- Outputs: s, the exact slope, and a central difference.
- Equations connected to the visual: s(t) from motion in maths.js. The slope is motionVelocity.
- Expected learner action: Move t and compare the difference with the exact slope.
- Verification check: The central difference uses centralDifference on motion.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-05 05-applications.html

- Lesson ID: 03-05
- Title: Applications of derivatives
- Actual learning objective: A stationary point is where the derivative is zero. The second derivative says which kind.
- Main concept to visualise: The derivative is the slope of the course motion polynomial.
- Best visual form: The curve s(t), a secant, and the derivative value.
- Whether interaction is useful: Yes
- Required inputs: Time t in seconds.
- Outputs: s, the exact slope, and a central difference.
- Equations connected to the visual: s(t) from motion in maths.js. The slope is motionVelocity.
- Expected learner action: Move t and compare the difference with the exact slope.
- Verification check: The central difference uses centralDifference on motion.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-06 06-integration.html

- Lesson ID: 03-06
- Title: Integration from first principles
- Actual learning objective: An integral adds a density. The fundamental theorem ties that sum to a derivative.
- Main concept to visualise: Area under a curve is a sum of pieces.
- Best visual form: Rectangles under the motion curve and the Riemann sum.
- Whether interaction is useful: Yes
- Required inputs: Number of pieces.
- Outputs: A Riemann sum.
- Equations connected to the visual: The sum is riemann on the course motion function.
- Expected learner action: Add pieces and see the sum move.
- Verification check: The sum is the course function, not a picture estimate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-07 07-integral-applications.html

- Lesson ID: 03-07
- Title: Engineering applications of integration
- Actual learning objective: A resultant is the integral of a distributed load. Derive it before you code it.
- Main concept to visualise: Area under a curve is a sum of pieces.
- Best visual form: Rectangles under the motion curve and the Riemann sum.
- Whether interaction is useful: Yes
- Required inputs: Number of pieces.
- Outputs: A Riemann sum.
- Equations connected to the visual: The sum is riemann on the course motion function.
- Expected learner action: Add pieces and see the sum move.
- Verification check: The sum is the course function, not a picture estimate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-08 08-harmonic.html

- Lesson ID: 03-08
- Title: Trigonometric and exponential functions
- Actual learning objective: Oscillation and decay use functions that reproduce themselves under differentiation.
- Main concept to visualise: Area under a curve is a sum of pieces.
- Best visual form: Rectangles under the motion curve and the Riemann sum.
- Whether interaction is useful: Yes
- Required inputs: Number of pieces.
- Outputs: A Riemann sum.
- Equations connected to the visual: The sum is riemann on the course motion function.
- Expected learner action: Add pieces and see the sum move.
- Verification check: The sum is the course function, not a picture estimate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-09 09-multivariable.html

- Lesson ID: 03-09
- Title: Multivariable functions
- Actual learning objective: A partial derivative moves one input and holds the others fixed.
- Main concept to visualise: Area under a curve is a sum of pieces.
- Best visual form: Rectangles under the motion curve and the Riemann sum.
- Whether interaction is useful: Yes
- Required inputs: Number of pieces.
- Outputs: A Riemann sum.
- Equations connected to the visual: The sum is riemann on the course motion function.
- Expected learner action: Add pieces and see the sum move.
- Verification check: The sum is the course function, not a picture estimate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-10 10-multiple-integrals.html

- Lesson ID: 03-10
- Title: Multiple integration
- Actual learning objective: A section property is an integral of a density over an area, not a formula that arrives first.
- Main concept to visualise: Area under a curve is a sum of pieces.
- Best visual form: Rectangles under the motion curve and the Riemann sum.
- Whether interaction is useful: Yes
- Required inputs: Number of pieces.
- Outputs: A Riemann sum.
- Equations connected to the visual: The sum is riemann on the course motion function.
- Expected learner action: Add pieces and see the sum move.
- Verification check: The sum is the course function, not a picture estimate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-11 11-first-order.html

- Lesson ID: 03-11
- Title: First-order differential equations
- Actual learning objective: The law often gives a rate. The function of time is what you still have to find.
- Main concept to visualise: Mass and stiffness set the natural frequency.
- Best visual form: A mass on a spring and the frequency readout.
- Whether interaction is useful: Yes
- Required inputs: Mass scale.
- Outputs: Natural frequency in hertz.
- Equations connected to the visual: omega = sqrt(k/m) from naturalFrequency.
- Expected learner action: Increase the mass and predict the frequency.
- Verification check: The frequency is naturalFrequency from maths.js.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-12 12-second-order.html

- Lesson ID: 03-12
- Title: Second-order differential equations
- Actual learning objective: Every term in the oscillator equation is a force. The natural frequency is earned from that equation.
- Main concept to visualise: Mass and stiffness set the natural frequency.
- Best visual form: A mass on a spring and the frequency readout.
- Whether interaction is useful: Yes
- Required inputs: Mass scale.
- Outputs: Natural frequency in hertz.
- Equations connected to the visual: omega = sqrt(k/m) from naturalFrequency.
- Expected learner action: Increase the mass and predict the frequency.
- Verification check: The frequency is naturalFrequency from maths.js.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-13 13-vibrations.html

- Lesson ID: 03-13
- Title: Vibrations and dynamics foundations
- Actual learning objective: Natural frequency, damping ratio and resonance, derived again from the equation of motion.
- Main concept to visualise: Mass and stiffness set the natural frequency.
- Best visual form: A mass on a spring and the frequency readout.
- Whether interaction is useful: Yes
- Required inputs: Mass scale.
- Outputs: Natural frequency in hertz.
- Equations connected to the visual: omega = sqrt(k/m) from naturalFrequency.
- Expected learner action: Increase the mass and predict the frequency.
- Verification check: The frequency is naturalFrequency from maths.js.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-14 14-numerical.html

- Lesson ID: 03-14
- Title: Numerical solutions of differential equations
- Actual learning objective: A time step follows the slope. The analytical solution, when you have one, is the judge.
- Main concept to visualise: Mass and stiffness set the natural frequency.
- Best visual form: A mass on a spring and the frequency readout.
- Whether interaction is useful: Yes
- Required inputs: Mass scale.
- Outputs: Natural frequency in hertz.
- Equations connected to the visual: omega = sqrt(k/m) from naturalFrequency.
- Expected learner action: Increase the mass and predict the frequency.
- Verification check: The frequency is naturalFrequency from maths.js.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 03-15 15-project.html

- Lesson ID: 03-15
- Title: Integrated oscillator project
- Actual learning objective: One pedagogical oscillator, derived, solved, stepped, and defended.
- Main concept to visualise: Mass and stiffness set the natural frequency.
- Best visual form: A mass on a spring and the frequency readout.
- Whether interaction is useful: Yes
- Required inputs: Mass scale.
- Outputs: Natural frequency in hertz.
- Equations connected to the visual: omega = sqrt(k/m) from naturalFrequency.
- Expected learner action: Increase the mass and predict the frequency.
- Verification check: The frequency is naturalFrequency from maths.js.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 04. Linear Algebra and Numerical Methods for Engineers

16 lessons. From vectors and matrices to engineering systems, eigenvalues and computational solutions.

### 04-00 00-systems.html

- Lesson ID: 04-00
- Title: From equations to systems
- Actual learning objective: Two supports need two equilibrium statements. The reactions are 8 kN and 4 kN.
- Main concept to visualise: A spring stiffness is a 2 by 2 matrix.
- Best visual form: The local spring matrix and the two forces it relates.
- Whether interaction is useful: Yes
- Required inputs: Stiffness in newtons per metre.
- Outputs: The four entries of springLocal.
- Equations connected to the visual: k on the diagonal, minus k off the diagonal.
- Expected learner action: Change k and read the matrix.
- Verification check: The entries are springLocal.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-01 01-vectors.html

- Lesson ID: 04-01
- Title: Vectors and matrices
- Actual learning objective: A matrix is the coefficients in a fixed order. The shape is part of the meaning.
- Main concept to visualise: A spring stiffness is a 2 by 2 matrix.
- Best visual form: The local spring matrix and the two forces it relates.
- Whether interaction is useful: Yes
- Required inputs: Stiffness in newtons per metre.
- Outputs: The four entries of springLocal.
- Equations connected to the visual: k on the diagonal, minus k off the diagonal.
- Expected learner action: Change k and read the matrix.
- Verification check: The entries are springLocal.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-02 02-operations.html

- Lesson ID: 04-02
- Title: Matrix operations
- Actual learning objective: Multiplication is a sum of products. The other order is a different sum.
- Main concept to visualise: A spring stiffness is a 2 by 2 matrix.
- Best visual form: The local spring matrix and the two forces it relates.
- Whether interaction is useful: Yes
- Required inputs: Stiffness in newtons per metre.
- Outputs: The four entries of springLocal.
- Equations connected to the visual: k on the diagonal, minus k off the diagonal.
- Expected learner action: Change k and read the matrix.
- Verification check: The entries are springLocal.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-03 03-meaning.html

- Lesson ID: 04-03
- Title: Linear systems
- Actual learning objective: A x = b is every spring equation at once. The free nodes move 0.1 m and 0.2 m.
- Main concept to visualise: A fixed-free spring chain is a linear system.
- Best visual form: Two springs, a fixed left end, and the tip load.
- Whether interaction is useful: Yes
- Required inputs: Number of springs, from 1 to 4.
- Outputs: Displacements of the free nodes.
- Equations connected to the visual: The reduced system is solved by gaussianSolve inside classroomChain.
- Expected learner action: Add a spring and watch the tip move.
- Verification check: Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-04 04-elimination.html

- Lesson ID: 04-04
- Title: Gaussian elimination
- Actual learning objective: Elimination clears one unknown per column. Back substitution reads the rest.
- Main concept to visualise: A fixed-free spring chain is a linear system.
- Best visual form: Two springs, a fixed left end, and the tip load.
- Whether interaction is useful: Yes
- Required inputs: Number of springs, from 1 to 4.
- Outputs: Displacements of the free nodes.
- Equations connected to the visual: The reduced system is solved by gaussianSolve inside classroomChain.
- Expected learner action: Add a spring and watch the tip move.
- Verification check: Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-05 05-factor.html

- Lesson ID: 04-05
- Title: Pivoting and LU
- Actual learning objective: A tiny pivot can erase an unknown. A row exchange, then LU, keeps the matrix.
- Main concept to visualise: A fixed-free spring chain is a linear system.
- Best visual form: Two springs, a fixed left end, and the tip load.
- Whether interaction is useful: Yes
- Required inputs: Number of springs, from 1 to 4.
- Outputs: Displacements of the free nodes.
- Equations connected to the visual: The reduced system is solved by gaussianSolve inside classroomChain.
- Expected learner action: Add a spring and watch the tip move.
- Verification check: Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-06 06-rank.html

- Lesson ID: 04-06
- Title: Rank and invertibility
- Actual learning objective: A zero determinant means the columns do not span every load. The free chain is that case.
- Main concept to visualise: A fixed-free spring chain is a linear system.
- Best visual form: Two springs, a fixed left end, and the tip load.
- Whether interaction is useful: Yes
- Required inputs: Number of springs, from 1 to 4.
- Outputs: Displacements of the free nodes.
- Equations connected to the visual: The reduced system is solved by gaussianSolve inside classroomChain.
- Expected learner action: Add a spring and watch the tip move.
- Verification check: Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-07 07-conditioning.html

- Lesson ID: 04-07
- Title: Conditioning
- Actual learning objective: A small residual can sit beside a large error when the matrix is sensitive.
- Main concept to visualise: A fixed-free spring chain is a linear system.
- Best visual form: Two springs, a fixed left end, and the tip load.
- Whether interaction is useful: Yes
- Required inputs: Number of springs, from 1 to 4.
- Outputs: Displacements of the free nodes.
- Equations connected to the visual: The reduced system is solved by gaussianSolve inside classroomChain.
- Expected learner action: Add a spring and watch the tip move.
- Verification check: Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-08 08-least-squares.html

- Lesson ID: 04-08
- Title: Least squares
- Actual learning objective: The measurements need not lie on one line. Least squares finds the smallest residual.
- Main concept to visualise: A fixed-free spring chain is a linear system.
- Best visual form: Two springs, a fixed left end, and the tip load.
- Whether interaction is useful: Yes
- Required inputs: Number of springs, from 1 to 4.
- Outputs: Displacements of the free nodes.
- Equations connected to the visual: The reduced system is solved by gaussianSolve inside classroomChain.
- Expected learner action: Add a spring and watch the tip move.
- Verification check: Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-09 09-decompositions.html

- Lesson ID: 04-09
- Title: QR and SVD
- Actual learning objective: QR and SVD serve rank and least squares when the matrix is not a square factorisation.
- Main concept to visualise: A fixed-free spring chain is a linear system.
- Best visual form: Two springs, a fixed left end, and the tip load.
- Whether interaction is useful: Yes
- Required inputs: Number of springs, from 1 to 4.
- Outputs: Displacements of the free nodes.
- Equations connected to the visual: The reduced system is solved by gaussianSolve inside classroomChain.
- Expected learner action: Add a spring and watch the tip move.
- Verification check: Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-10 10-eigenvalues.html

- Lesson ID: 04-10
- Title: Eigenvalues
- Actual learning objective: An eigenvector is a direction the matrix only stretches. This one stretches by 3 and by 1.
- Main concept to visualise: The same chain is the check for eigenvalues, sparse storage, and iteration.
- Best visual form: The classroom spring chain.
- Whether interaction is useful: Yes
- Required inputs: Number of springs.
- Outputs: Nodal displacements.
- Equations connected to the visual: classroomChain.
- Expected learner action: Change the chain and compare the tip with the two-spring case.
- Verification check: The displacements are classroomChain, including the fixed zero.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-11 11-modes.html

- Lesson ID: 04-11
- Title: Modal analysis
- Actual learning objective: Two masses on the chain have two frequencies. Neither frequency belongs to a building.
- Main concept to visualise: The same chain is the check for eigenvalues, sparse storage, and iteration.
- Best visual form: The classroom spring chain.
- Whether interaction is useful: Yes
- Required inputs: Number of springs.
- Outputs: Nodal displacements.
- Equations connected to the visual: classroomChain.
- Expected learner action: Change the chain and compare the tip with the two-spring case.
- Verification check: The displacements are classroomChain, including the fixed zero.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-12 12-sparse.html

- Lesson ID: 04-12
- Title: Sparse assembly
- Actual learning objective: Each spring writes four entries. Distant nodes stay zero.
- Main concept to visualise: The same chain is the check for eigenvalues, sparse storage, and iteration.
- Best visual form: The classroom spring chain.
- Whether interaction is useful: Yes
- Required inputs: Number of springs.
- Outputs: Nodal displacements.
- Equations connected to the visual: classroomChain.
- Expected learner action: Change the chain and compare the tip with the two-spring case.
- Verification check: The displacements are classroomChain, including the fixed zero.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-13 13-iterative.html

- Lesson ID: 04-13
- Title: Iterative solvers
- Actual learning objective: Jacobi and Gauss-Seidel walk toward one solution. Conjugate gradient asks for more.
- Main concept to visualise: The same chain is the check for eigenvalues, sparse storage, and iteration.
- Best visual form: The classroom spring chain.
- Whether interaction is useful: Yes
- Required inputs: Number of springs.
- Outputs: Nodal displacements.
- Equations connected to the visual: classroomChain.
- Expected learner action: Change the chain and compare the tip with the two-spring case.
- Verification check: The displacements are classroomChain, including the fixed zero.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-14 14-quadrature.html

- Lesson ID: 04-14
- Title: Quadrature
- Actual learning objective: A quadrature rule is a weighted sum. Its error depends on the polynomial degree.
- Main concept to visualise: The same chain is the check for eigenvalues, sparse storage, and iteration.
- Best visual form: The classroom spring chain.
- Whether interaction is useful: Yes
- Required inputs: Number of springs.
- Outputs: Nodal displacements.
- Equations connected to the visual: classroomChain.
- Expected learner action: Change the chain and compare the tip with the two-spring case.
- Verification check: The displacements are classroomChain, including the fixed zero.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 04-15 15-project.html

- Lesson ID: 04-15
- Title: Stiffness project
- Actual learning objective: Assemble, restrain, solve, and check one chain that you can still do by hand.
- Main concept to visualise: The same chain is the check for eigenvalues, sparse storage, and iteration.
- Best visual form: The classroom spring chain.
- Whether interaction is useful: Yes
- Required inputs: Number of springs.
- Outputs: Nodal displacements.
- Equations connected to the visual: classroomChain.
- Expected learner action: Change the chain and compare the tip with the two-spring case.
- Verification check: The displacements are classroomChain, including the fixed zero.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 05. Engineering Statics and Structural Mechanics I

16 lessons. Understand how structures carry loads, develop internal forces, resist stress and deform.

### 05-00 00-loads.html

- Lesson ID: 05-00
- Title: How Structures Carry Loads
- Actual learning objective: A 12 kN apex load reaches two supports as 6 kN and 6 kN. The path is the truss, not the air under it.
- Main concept to visualise: A pin and a roller carry a point load.
- Best visual form: Beam, supports, load arrow, and two reactions.
- Whether interaction is useful: Yes
- Required inputs: Load position along the 6 m span.
- Outputs: Left and right reactions.
- Equations connected to the visual: Sum Fy = 0 and sum M = 0, from beamReactions.
- Expected learner action: Slide the load and predict which reaction grows.
- Verification check: The two reactions add to the 12 kN load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-01 01-supports.html

- Lesson ID: 05-01
- Title: Supports and Boundary Conditions
- Actual learning objective: A roller on a horizontal surface exerts one force. A pin exerts two. A fixed support exerts two forces and a moment.
- Main concept to visualise: A pin and a roller carry a point load.
- Best visual form: Beam, supports, load arrow, and two reactions.
- Whether interaction is useful: Yes
- Required inputs: Load position along the 6 m span.
- Outputs: Left and right reactions.
- Equations connected to the visual: Sum Fy = 0 and sum M = 0, from beamReactions.
- Expected learner action: Slide the load and predict which reaction grows.
- Verification check: The two reactions add to the 12 kN load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-02 02-equilibrium.html

- Lesson ID: 05-02
- Title: Free-Body Diagrams and Equilibrium
- Actual learning objective: The beam is at rest, so the forces sum to zero and the moments sum to zero. The reactions are 8 kN and 4 kN.
- Main concept to visualise: A pin and a roller carry a point load.
- Best visual form: Beam, supports, load arrow, and two reactions.
- Whether interaction is useful: Yes
- Required inputs: Load position along the 6 m span.
- Outputs: Left and right reactions.
- Equations connected to the visual: Sum Fy = 0 and sum M = 0, from beamReactions.
- Expected learner action: Slide the load and predict which reaction grows.
- Verification check: The two reactions add to the 12 kN load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-03 03-truss.html

- Lesson ID: 05-03
- Title: Truss Mechanics
- Actual learning objective: Each rafter carries 7.5 kN in compression. The bottom chord carries 4.5 kN in tension.
- Main concept to visualise: A pin-jointed triangle carries the course apex load.
- Best visual form: The course truss outline and the member forces from truss().
- Whether interaction is useful: Yes
- Required inputs: None. The course truss stays at its published size.
- Outputs: The member forces the function returns.
- Equations connected to the visual: Joint equilibrium inside truss().
- Expected learner action: Read which member is in tension.
- Verification check: The forces are the object returned by truss().
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-04 04-sections.html

- Lesson ID: 05-04
- Title: Method of Sections and Zero-Force Members
- Actual learning objective: One cut through the chord and one rafter returns the same 4.5 kN tension.
- Main concept to visualise: A pin-jointed triangle carries the course apex load.
- Best visual form: The course truss outline and the member forces from truss().
- Whether interaction is useful: Yes
- Required inputs: None. The course truss stays at its published size.
- Outputs: The member forces the function returns.
- Equations connected to the visual: Joint equilibrium inside truss().
- Expected learner action: Read which member is in tension.
- Verification check: The forces are the object returned by truss().
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-05 05-beams.html

- Lesson ID: 05-05
- Title: Beam Equilibrium and Internal Forces
- Actual learning objective: Just left of the 12 kN load the shear is 8 kN. Just right of it the shear is -4 kN. The moment at the load is 16 kN m.
- Main concept to visualise: Shear and moment follow the same point load.
- Best visual form: The beam and the moment value at midspan.
- Whether interaction is useful: Yes
- Required inputs: Load position.
- Outputs: Reactions and the midspan moment.
- Equations connected to the visual: V and M from shearPointN and momentPointNm.
- Expected learner action: Move the load and watch the midspan moment.
- Verification check: Moment at the load equals the left reaction times the position.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 05-06 06-diagrams.html

- Lesson ID: 05-06
- Title: Shear Force and Bending Moment Diagrams
- Actual learning objective: The shear diagram is a step. The moment diagram is two straight lines meeting at 16 kN m.
- Main concept to visualise: Shear and moment follow the same point load.
- Best visual form: The beam and the moment value at midspan.
- Whether interaction is useful: Yes
- Required inputs: Load position.
- Outputs: Reactions and the midspan moment.
- Equations connected to the visual: V and M from shearPointN and momentPointNm.
- Expected learner action: Move the load and watch the midspan moment.
- Verification check: Moment at the load equals the left reaction times the position.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 05-07 07-axial.html

- Lesson ID: 05-07
- Title: Axial Stress and Strain
- Actual learning objective: A 40 kN tension on 500 mm squared is 80 MPa. Over 2 m, at 200 GPa, the bar extends 0.8 mm.
- Main concept to visualise: Axial force, area, and length set stress and extension.
- Best visual form: A bar with an axial arrow.
- Whether interaction is useful: Yes
- Required inputs: Axial force scale.
- Outputs: Stress and extension from axialBar.
- Equations connected to the visual: sigma = N/A and delta = N L / (A E).
- Expected learner action: Increase the force and predict the stress.
- Verification check: The pair is axialBar. It is not a yield stress.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-08 08-torsion.html

- Lesson ID: 05-08
- Title: Shear Stress and Torsion
- Actual learning objective: Transverse shear peaks inside a rectangle. Torsion of a circular shaft peaks at the surface.
- Main concept to visualise: Torque on a round shaft produces shear stress.
- Best visual form: A shaft and the shear stress at the surface.
- Whether interaction is useful: Yes
- Required inputs: Torque scale.
- Outputs: Shear stress from torsionShearPa.
- Equations connected to the visual: tau = T r / J.
- Expected learner action: Increase the torque.
- Verification check: The stress is torsionShearPa at the course diameter.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 05-09 09-bending.html

- Lesson ID: 05-09
- Title: Section Properties and Bending Stress
- Actual learning objective: At the 16 kN m sagging moment, the top fibre is at 48 MPa in compression and the bottom fibre is at 48 MPa in tension.
- Main concept to visualise: Bending stress grows with moment and with distance from the centre.
- Best visual form: A rectangle and the stress at the extreme fibre.
- Whether interaction is useful: Yes
- Required inputs: Fraction of the depth.
- Outputs: Bending stress from bendingStressPa.
- Equations connected to the visual: sigma = M y / I.
- Expected learner action: Move y from the centre to the edge.
- Verification check: Stress at y = 0 is zero. Stress at the edge uses the course section.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-10 10-deflection.html

- Lesson ID: 05-10
- Title: Beam Deflection and Elastic Curves
- Actual learning objective: Under the 12 kN load the beam moves 6.4 mm downward. At 4 m it moves 5.6 mm downward.
- Main concept to visualise: The elastic curve is the course point-load deflection.
- Best visual form: The beam and a dashed downward curve.
- Whether interaction is useful: Yes
- Required inputs: Load position.
- Outputs: Downward displacement under the load.
- Equations connected to the visual: deflectionDownM. This is not the Course 14 uniform-load beam.
- Expected learner action: Move the load and read the displacement under it.
- Verification check: The value is deflectionDownM at the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-11 11-energy.html

- Lesson ID: 05-11
- Title: Energy Methods and Virtual Work
- Actual learning objective: The bar stores 16 J. Castigliano's derivative returns the 0.8 mm you already know.
- Main concept to visualise: Strain energy stores the work of the axial force.
- Best visual form: The same bar, with energy beside the extension.
- Whether interaction is useful: Yes
- Required inputs: Force scale.
- Outputs: Strain energy from barStrainEnergyJ.
- Equations connected to the visual: U = N^2 L / (2 A E).
- Expected learner action: Increase the force and predict the energy.
- Verification check: The energy is barStrainEnergyJ.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 05-12 12-combined.html

- Lesson ID: 05-12
- Title: Combined Stress and Structural Behaviour
- Actual learning objective: An extra 20 kN of tension moves the outer stresses from 48 MPa to -46 MPa and 50 MPa.
- Main concept to visualise: Axial stress and bending stress add at a fibre.
- Best visual form: A section with two stress contributions.
- Whether interaction is useful: Yes
- Required inputs: Distance y from the centre.
- Outputs: Combined stress from combinedStressPa.
- Equations connected to the visual: sigma = N/A + M y / I, as combinedStressPa defines it.
- Expected learner action: Move y and see the sign change.
- Verification check: The number is combinedStressPa.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-13 13-frames.html

- Lesson ID: 05-13
- Title: Determinate Frames and Structural Stability
- Actual learning objective: The tie carries 20 kN in tension. The boom carries 16 kN in compression. The lower pin has no vertical reaction.
- Main concept to visualise: A pin and a roller carry a point load.
- Best visual form: Beam, supports, load arrow, and two reactions.
- Whether interaction is useful: Yes
- Required inputs: Load position along the 6 m span.
- Outputs: Left and right reactions.
- Equations connected to the visual: Sum Fy = 0 and sum M = 0, from beamReactions.
- Expected learner action: Slide the load and predict which reaction grows.
- Verification check: The two reactions add to the 12 kN load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 05-14 14-computation.html

- Lesson ID: 05-14
- Title: Computational Structural Mechanics Foundations
- Actual learning objective: The same 8 kN and 4 kN, written as a matrix and solved only after the hand result.
- Main concept to visualise: A pin and a roller carry a point load.
- Best visual form: Beam, supports, load arrow, and two reactions.
- Whether interaction is useful: Yes
- Required inputs: Load position along the 6 m span.
- Outputs: Left and right reactions.
- Equations connected to the visual: Sum Fy = 0 and sum M = 0, from beamReactions.
- Expected learner action: Slide the load and predict which reaction grows.
- Verification check: The two reactions add to the 12 kN load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 05-15 15-project.html

- Lesson ID: 05-15
- Title: Integrated Structural Mechanics Project
- Actual learning objective: One beam and one truss, from the free-body diagram to a stress and a displacement, with the limits written down.
- Main concept to visualise: A pin and a roller carry a point load.
- Best visual form: Beam, supports, load arrow, and two reactions.
- Whether interaction is useful: Yes
- Required inputs: Load position along the 6 m span.
- Outputs: Left and right reactions.
- Equations connected to the visual: Sum Fy = 0 and sum M = 0, from beamReactions.
- Expected learner action: Slide the load and predict which reaction grows.
- Verification check: The two reactions add to the 12 kN load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 06. Computational Geometry and Parametric Modelling for Engineers

16 lessons. From coordinate systems and geometric equations to parametric structures and computational meshes.

### 06-00 00-what-is-geometry.html

- Lesson ID: 06-00
- Title: What Is Computational Geometry?
- Actual learning objective: The member from (0, 0, 0) m to (6, 4, 0) m is 7.211 m long. The drawing does not contain that length until it is calculated.
- Main concept to visualise: A point moves when the frame rotates.
- Best visual form: A point and its image after rotateXy.
- Whether interaction is useful: Yes
- Required inputs: Angle in degrees.
- Outputs: The rotated coordinates.
- Equations connected to the visual: rotateXy. Up is +y.
- Expected learner action: Rotate the point by 90 degrees and read the image.
- Verification check: The image is rotateXy of (1, 0).
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-01 01-coordinates.html

- Lesson ID: 06-01
- Title: Coordinates and Reference Frames
- Actual learning objective: A node is three signed distances from an origin you chose. The member has a second frame.
- Main concept to visualise: A point moves when the frame rotates.
- Best visual form: A point and its image after rotateXy.
- Whether interaction is useful: Yes
- Required inputs: Angle in degrees.
- Outputs: The rotated coordinates.
- Equations connected to the visual: rotateXy. Up is +y.
- Expected learner action: Rotate the point by 90 degrees and read the image.
- Verification check: The image is rotateXy of (1, 0).
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-02 02-transformations.html

- Lesson ID: 06-02
- Title: Geometric Transformations
- Actual learning objective: A 90 degree turn sends (4, 0) m to (0, 4) m. The matrix comes before the picture.
- Main concept to visualise: A point moves when the frame rotates.
- Best visual form: A point and its image after rotateXy.
- Whether interaction is useful: Yes
- Required inputs: Angle in degrees.
- Outputs: The rotated coordinates.
- Equations connected to the visual: rotateXy. Up is +y.
- Expected learner action: Rotate the point by 90 degrees and read the image.
- Verification check: The image is rotateXy of (1, 0).
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-03 03-lines-planes.html

- Lesson ID: 06-03
- Title: Lines, Planes and Intersections
- Actual learning objective: The brace meets the floor at (5, 0, 0) m. The parameter t is 5, and it is not an arc length.
- Main concept to visualise: A point moves when the frame rotates.
- Best visual form: A point and its image after rotateXy.
- Whether interaction is useful: Yes
- Required inputs: Angle in degrees.
- Outputs: The rotated coordinates.
- Equations connected to the visual: rotateXy. Up is +y.
- Expected learner action: Rotate the point by 90 degrees and read the image.
- Verification check: The image is rotateXy of (1, 0).
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 06-04 04-curves.html

- Lesson ID: 06-04
- Title: Parametric Curves
- Actual learning objective: The same three control points give a Bezier height of 2 m and a B-spline height of 3 m.
- Main concept to visualise: A point moves when the frame rotates.
- Best visual form: A point and its image after rotateXy.
- Whether interaction is useful: Yes
- Required inputs: Angle in degrees.
- Outputs: The rotated coordinates.
- Equations connected to the visual: rotateXy. Up is +y.
- Expected learner action: Rotate the point by 90 degrees and read the image.
- Verification check: The image is rotateXy of (1, 0).
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 06-05 05-curvature.html

- Lesson ID: 06-05
- Title: Tangents, Normals and Curvature
- Actual learning objective: The parabola turns at 0.25 per metre at the crown. The circular arch of the same rise turns at 0.2 per metre everywhere.
- Main concept to visualise: A parabola height is a function of x, span, and rise.
- Best visual form: The parabola and a point on it.
- Whether interaction is useful: Yes
- Required inputs: Position along the span.
- Outputs: Height from parabolaHeight.
- Equations connected to the visual: parabolaHeight. This is not the Course 06 shell surface and not ShellForm.
- Expected learner action: Move x from the support toward midspan.
- Verification check: The height is parabolaHeight.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-06 06-surfaces.html

- Lesson ID: 06-06
- Title: Parametric Surfaces
- Actual learning objective: A cylinder, a sphere, and a saddle do not share a curvature pair. The definition of mean curvature is part of the answer.
- Main concept to visualise: A parabola height is a function of x, span, and rise.
- Best visual form: The parabola and a point on it.
- Whether interaction is useful: Yes
- Required inputs: Position along the span.
- Outputs: Height from parabolaHeight.
- Equations connected to the visual: parabolaHeight. This is not the Course 06 shell surface and not ShellForm.
- Expected learner action: Move x from the support toward midspan.
- Verification check: The height is parabolaHeight.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-07 07-cad.html

- Lesson ID: 06-07
- Title: Engineering Geometry and CAD Concepts
- Actual learning objective: The educational shell is an open surface. A solid, a NURBS model, and a feature tree are different objects.
- Main concept to visualise: A parabola height is a function of x, span, and rise.
- Best visual form: The parabola and a point on it.
- Whether interaction is useful: Yes
- Required inputs: Position along the span.
- Outputs: Height from parabolaHeight.
- Equations connected to the visual: parabolaHeight. This is not the Course 06 shell surface and not ShellForm.
- Expected learner action: Move x from the support toward midspan.
- Verification check: The height is parabolaHeight.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 06-08 08-parameters.html

- Lesson ID: 06-08
- Title: Parametric Modelling and Design Variables
- Actual learning objective: Three rises give three arch radii. The grid centre is 1.5 m because the formula says so.
- Main concept to visualise: A parabola height is a function of x, span, and rise.
- Best visual form: The parabola and a point on it.
- Whether interaction is useful: Yes
- Required inputs: Position along the span.
- Outputs: Height from parabolaHeight.
- Equations connected to the visual: parabolaHeight. This is not the Course 06 shell surface and not ShellForm.
- Expected learner action: Move x from the support toward midspan.
- Verification check: The height is parabolaHeight.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 06-09 09-python.html

- Lesson ID: 06-09
- Title: Python Computational Geometry
- Actual learning objective: The equation reaches 2 m. The straight interpolant reaches 1.5 m. The plot is not the equation.
- Main concept to visualise: A parabola height is a function of x, span, and rise.
- Best visual form: The parabola and a point on it.
- Whether interaction is useful: Yes
- Required inputs: Position along the span.
- Outputs: Height from parabolaHeight.
- Equations connected to the visual: parabolaHeight. This is not the Course 06 shell surface and not ShellForm.
- Expected learner action: Move x from the support toward midspan.
- Verification check: The height is parabolaHeight.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 06-10 10-meshes.html

- Lesson ID: 06-10
- Title: From Continuous Geometry to Meshes
- Actual learning objective: Twenty nodes and twenty-four triangles describe a disk. A smaller chord gap is not a converged stress.
- Main concept to visualise: A parabola height is a function of x, span, and rise.
- Best visual form: The parabola and a point on it.
- Whether interaction is useful: Yes
- Required inputs: Position along the span.
- Outputs: Height from parabolaHeight.
- Equations connected to the visual: parabolaHeight. This is not the Course 06 shell surface and not ShellForm.
- Expected learner action: Move x from the support toward midspan.
- Verification check: The height is parabolaHeight.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 06-11 11-quality.html

- Lesson ID: 06-11
- Title: Mesh Quality and Geometric Reliability
- Actual learning objective: The flat triangle has a positive Jacobian and a poor skewness. Those are mesh facts, not an analysis.
- Main concept to visualise: A mesh samples a shape. It is not an analysis.
- Best visual form: A row of nodes on the parabola.
- Whether interaction is useful: Yes
- Required inputs: Number of segments.
- Outputs: Node count and the midspan height.
- Equations connected to the visual: The height is still parabolaHeight. No stiffness is formed.
- Expected learner action: Refine the row and see that the height equation does not change.
- Verification check: More nodes do not change the midspan height.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-12 12-gmsh.html

- Lesson ID: 06-12
- Title: Introduction to Gmsh
- Actual learning objective: Gmsh is a mesher you can run later. The checked file on this site is written by the course itself.
- Main concept to visualise: A mesh samples a shape. It is not an analysis.
- Best visual form: A row of nodes on the parabola.
- Whether interaction is useful: Yes
- Required inputs: Number of segments.
- Outputs: Node count and the midspan height.
- Equations connected to the visual: The height is still parabolaHeight. No stiffness is formed.
- Expected learner action: Refine the row and see that the height equation does not change.
- Verification check: More nodes do not change the midspan height.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-13 13-cad-tools.html

- Lesson ID: 06-13
- Title: FreeCAD, Rhino and Grasshopper Workflows
- Actual learning objective: FreeCAD, Rhino, and Grasshopper do different jobs. This course completes its work in Python and in the browser.
- Main concept to visualise: A mesh samples a shape. It is not an analysis.
- Best visual form: A row of nodes on the parabola.
- Whether interaction is useful: Yes
- Required inputs: Number of segments.
- Outputs: Node count and the midspan height.
- Equations connected to the visual: The height is still parabolaHeight. No stiffness is formed.
- Expected learner action: Refine the row and see that the height equation does not change.
- Verification check: More nodes do not change the midspan height.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 06-14 14-export.html

- Lesson ID: 06-14
- Title: Geometry Export, Inspection and Reproducibility
- Actual learning objective: A mesh file, a drawing file, and a building-information file do not carry the same facts.
- Main concept to visualise: A mesh samples a shape. It is not an analysis.
- Best visual form: A row of nodes on the parabola.
- Whether interaction is useful: Yes
- Required inputs: Number of segments.
- Outputs: Node count and the midspan height.
- Equations connected to the visual: The height is still parabolaHeight. No stiffness is formed.
- Expected learner action: Refine the row and see that the height equation does not change.
- Verification check: More nodes do not change the midspan height.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 06-15 15-project.html

- Lesson ID: 06-15
- Title: Integrated Project: Parametric Shell
- Actual learning objective: An 8 m by 6 m educational shell rises 1.2 m. The project reports the geometry and stops before a solver.
- Main concept to visualise: A mesh samples a shape. It is not an analysis.
- Best visual form: A row of nodes on the parabola.
- Whether interaction is useful: Yes
- Required inputs: Number of segments.
- Outputs: Node count and the midspan height.
- Equations connected to the visual: The height is still parabolaHeight. No stiffness is formed.
- Expected learner action: Refine the row and see that the height equation does not change.
- Verification check: More nodes do not change the midspan height.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 07. Finite Element Methods from First Principles

17 lessons. Understand, derive, implement, verify and build your first finite element solver.

### 07-00 00-what-is-fem.html

- Lesson ID: 07-00
- Title: What Is the Finite Element Method?
- Actual learning objective: A structure fills a region. A computer works with a finite list of unknowns.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-01 01-governing-equations.html

- Lesson ID: 07-01
- Title: Governing Equations and Boundary Conditions
- Actual learning objective: The bar is a field, a material law, and a balance of force, with two different kinds of boundary statement.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-02 02-weak-form.html

- Lesson ID: 07-02
- Title: From Strong Form to Weak Form
- Actual learning objective: Multiply the residual by a test function, integrate, and move one derivative onto that test function.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-03 03-shape-functions.html

- Lesson ID: 07-03
- Title: Shape Functions and Interpolation
- Actual learning objective: Two nodal values and two weights build a straight displacement between the nodes.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-04 04-bar-element.html

- Lesson ID: 07-04
- Title: Deriving the One-Dimensional Bar Element
- Actual learning objective: The weak form on the linear shapes is a 2 by 2 stiffness and a consistent load.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-05 05-assembly.html

- Lesson ID: 07-05
- Title: Element Assembly and Global Stiffness
- Actual learning objective: Each element writes its stiffness into the global rows named by its connectivity.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-06 06-solving.html

- Lesson ID: 07-06
- Title: Boundary Conditions and Solving the System
- Actual learning objective: Prescribe the essential displacements, solve the free equations, and recover the reactions.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-07 07-truss.html

- Lesson ID: 07-07
- Title: Two-Dimensional Truss Elements
- Actual learning objective: A pin-ended bar in the plane carries axial force only. Its four global degrees of freedom are the two displacements at each end.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-08 08-beam-element.html

- Lesson ID: 07-08
- Title: Euler-Bernoulli Beam Elements
- Actual learning objective: Transverse displacement and rotation are interpolated by a cubic. Shear deformation is left out.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-09 09-quadrature.html

- Lesson ID: 07-09
- Title: Numerical Integration and Gauss Quadrature
- Actual learning objective: Map the element to xi in [-1, 1], then replace the integral by a weighted sum at known points.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-10 10-continuum.html

- Lesson ID: 07-10
- Title: Two-Dimensional Continuum Mechanics Foundations
- Actual learning objective: A flat rectangle has two displacement components, three strain components, and a constitutive matrix. It is not a shell.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-11 11-cst.html

- Lesson ID: 07-11
- Title: Constant Strain Triangle Element
- Actual learning objective: Three nodes, a linear field, one strain for the whole triangle, and ke = t A B transpose D B.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-12 12-mesh.html

- Lesson ID: 07-12
- Title: Mesh Generation and Gmsh Integration
- Actual learning objective: A mesh is nodes, connectivity, and labels. Gmsh is optional. A skipped Gmsh run is not a mesh.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-13 13-architecture.html

- Lesson ID: 07-13
- Title: Finite Element Solver Architecture and Post-Processing
- Actual learning objective: Geometry, material, element, assembly, supports, the linear solve, and the recovery are separate jobs.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-14 14-verification.html

- Lesson ID: 07-14
- Title: Verification, Validation and Mesh Convergence
- Actual learning objective: A finer mesh checks the discrete problem you posed. It does not repair the wrong problem, and a contour is not a proof.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-15 15-limitations.html

- Lesson ID: 07-15
- Title: Common FEM Errors and Advanced Limitations
- Actual learning objective: A run that finishes can still be the wrong structure, the wrong units, or a theory this solver does not contain.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 07-16 16-project.html

- Lesson ID: 07-16
- Title: Integrated Project: Build and Verify a Finite Element Solver
- Actual learning objective: Build a documented linear-elastic teaching solver for a bar, a truss, and a plane-stress triangle, and defend the formulation.
- Main concept to visualise: A bar element has shape functions, a stiffness, and an assembled solution.
- Best visual form: Two nodes, the shape-function values, and the tip displacement.
- Whether interaction is useful: Yes
- Required inputs: Number of equal bars, from 1 to 4.
- Outputs: Shape values at mid-element and the tip displacement from assembleBar.
- Equations connected to the visual: barShape and assembleBar. This is not CalculiX and not OpenSees.
- Expected learner action: Add an element and compare the tip with one element.
- Verification check: The displacement vector is assembleBar with no distributed load and the course tip force.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 08. Computational Structural Simulation with CalculiX and OpenSeesPy

19 lessons. Turn geometry, materials, loads and boundary conditions into verified structural simulations.

### 08-00 00-software.html

- Lesson ID: 08-00
- Title: From FEM theory to engineering software
- Actual learning objective: Course 07 built a solver you can read. Production software hides that solver behind an input file.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-01 01-workflow.html

- Lesson ID: 08-01
- Title: The complete simulation workflow
- Actual learning objective: One bar, followed from the object on the bench to a number you can defend.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-02 02-elements.html

- Lesson ID: 08-02
- Title: Element selection and model idealisation
- Actual learning objective: The element is the theory you are willing to live with.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-03 03-materials.html

- Lesson ID: 08-03
- Title: Materials, sections and boundary conditions
- Actual learning objective: E, density, a thickness, and a support are different kinds of input.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-04 04-calculix.html

- Lesson ID: 08-04
- Title: Installing and understanding CalculiX
- Actual learning objective: CalculiX is a solver you run on an input deck. The deck is the model.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-05 05-input.html

- Lesson ID: 08-05
- Title: CalculiX input files from first principles
- Actual learning objective: A keyword is an instruction. The following lines are its data.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-06 06-static.html

- Lesson ID: 08-06
- Title: Linear static analysis
- Actual learning objective: Run the bar. Read the displacement, the reaction, and the stress. Then compare like with like.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-07 07-beam-truss.html

- Lesson ID: 08-07
- Title: Beam and truss modelling
- Actual learning objective: A truss carries force along its axis. A beam carries moment. The programs must be told which one you mean.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-08 08-continuum-shell.html

- Lesson ID: 08-08
- Title: Continuum and shell modelling foundations
- Actual learning objective: A plane-stress triangle lives in its plane. A shell has a thickness and a normal, and it can bend.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-09 09-buckling.html

- Lesson ID: 08-09
- Title: Buckling and eigenvalue analysis
- Actual learning objective: A buckling factor scales the reference load. It is not the collapse load of a real imperfect member.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-10 10-nonlinear.html

- Lesson ID: 08-10
- Title: Geometric and material nonlinearity
- Actual learning objective: Nonlinearity changes the tangent. A small bar with NLGEOM is still a small bar.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-11 11-output.html

- Lesson ID: 08-11
- Title: CalculiX output and a result viewer
- Actual learning objective: The number in the table is the result. The colour is a picture of a number.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-12 12-opensees.html

- Lesson ID: 08-12
- Title: The OpenSeesPy modelling framework
- Actual learning objective: OpenSeesPy builds a model by commands: dimension, nodes, elements, and an analysis the user assembles.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-13 13-systems.html

- Lesson ID: 08-13
- Title: Building structural systems
- Actual learning objective: A small frame is enough if the reactions close and the element is the one you named.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-14 14-nonlinear-material.html

- Lesson ID: 08-14
- Title: Materials and nonlinear structural response
- Actual learning objective: Yield, unload, and a residual strain are material facts. They are not automatically the frame's elements.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-15 15-diagnostics.html

- Lesson ID: 08-15
- Title: Static analysis and model diagnostics
- Actual learning objective: A failed analysis is a result. Read it. Do not delete it quietly.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-16 16-modal.html

- Lesson ID: 08-16
- Title: Eigenvalue and modal analysis
- Actual learning objective: A frequency is an eigenvalue of mass and stiffness. A mode is the shape that goes with it.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 08-17 17-transient.html

- Lesson ID: 08-17
- Title: Introductory transient analysis
- Actual learning objective: Time integration advances an equation of motion. The pulse in this lesson was written for the lesson.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 08-18 18-project.html

- Lesson ID: 08-18
- Title: Integrated computational simulation project
- Actual learning objective: Two models, two theories, two checks. Neither one is asked to impersonate the other.
- Main concept to visualise: A simulation is a sequence of checks, not a picture.
- Best visual form: The pipeline from geometry to verification, with one hand-check beam.
- Whether interaction is useful: Yes
- Required inputs: Which stage is in view.
- Outputs: The stage name and the Course 05 reactions as the hand check.
- Equations connected to the visual: beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.
- Expected learner action: Step through the pipeline.
- Verification check: The hand-check reactions still add to the load.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 09. Structural Dynamics and Earthquake Engineering

21 lessons. One mass on a spring, then modes, a response spectrum, a teaching hysteresis loop, and a small OpenSeesPy history. Not a design-code check, a multi-record campaign, or a fibre-section building.

### 09-00 00-why.html

- Lesson ID: 09-00
- Title: Why structures vibrate
- Actual learning objective: A load that changes in time asks the mass to accelerate. Statics is the special case in which that acceleration is negligible.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-01 01-equation.html

- Lesson ID: 09-01
- Title: Deriving the equation of motion
- Actual learning objective: The scalar equation is Newton's second law written on one coordinate, with a stated positive direction.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-02 02-undamped.html

- Lesson ID: 09-02
- Title: Undamped free vibration
- Actual learning objective: With no damper and no applied force, the mass and the spring set a single period.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-03 03-damped.html

- Lesson ID: 09-03
- Title: Damped free vibration
- Actual learning objective: A viscous damper pulls opposite the velocity. Whether the mass still oscillates depends on how large that force is beside the critical value.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-04 04-resonance.html

- Lesson ID: 09-04
- Title: Harmonic forced vibration and resonance
- Actual learning objective: A harmonic force at the natural frequency is amplified. Damping, not the stiffness alone, sets the resonant amplitude.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-05 05-base.html

- Lesson ID: 09-05
- Title: Base excitation and earthquake loading
- Actual learning objective: In an earthquake the ground accelerates. The force in the relative equation is minus mass times that ground acceleration, and it is not a static load of the same number.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-06 06-spectra.html

- Lesson ID: 09-06
- Title: Response spectra from first principles
- Actual learning objective: A response spectrum is the peak response of many single-degree oscillators to one ground motion, plotted against their period.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-07 07-records.html

- Lesson ID: 09-07
- Title: Ground-motion records and seismic input
- Actual learning objective: A ground motion used for a claim needs a source, a unit, a time step, and a licence. A synthetic series must not be dressed up as a record.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-08 08-mdof.html

- Lesson ID: 09-08
- Title: Multi-degree-of-freedom systems
- Actual learning objective: Two floors need two equations. The matrices are the bookkeeping of those equations, not a new physical law.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-09 09-modes.html

- Lesson ID: 09-09
- Title: Modal analysis and natural modes
- Actual learning objective: A mode is a shape that oscillates at one frequency. The frequencies and shapes come from a generalised eigenproblem, the same linear algebra as Course 04, with K and M in the structural seats.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-10 10-participation.html

- Lesson ID: 09-10
- Title: Modal participation and modal superposition
- Actual learning objective: Modal coordinates are a change of basis. A participation factor says how strongly the load, or the ground, drives each mode. Effective mass says how much of the mass that mode represents.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-11 11-combination.html

- Lesson ID: 09-11
- Title: SRSS and CQC modal combination
- Actual learning objective: A response spectrum gives a peak for each mode, not a history. Combining those peaks is a statistical rule about the peaks. It is not a way to add steps of a nonlinear analysis.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-12 12-damping-models.html

- Lesson ID: 09-12
- Title: Damping models in structural analysis
- Actual learning objective: Rayleigh damping builds a matrix from mass and stiffness so that two chosen frequencies have a chosen damping ratio. Other frequencies, and a changed stiffness, do not inherit that ratio for free.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-13 13-newmark.html

- Lesson ID: 09-13
- Title: Numerical integration of dynamic equations
- Actual learning objective: When the force is an arbitrary list of samples, or the stiffness changes, the differential equation is stepped in time. The step is part of the model.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-14 14-hysteresis.html

- Lesson ID: 09-14
- Title: Nonlinear dynamic response and hysteresis
- Actual learning objective: A yielded spring unloads on a different path from the one it followed while loading. The gap between those paths is dissipated energy. The peak force is limited.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-15 15-opensees-sdof.html

- Lesson ID: 09-15
- Title: An SDOF model in OpenSeesPy
- Actual learning objective: OpenSeesPy can represent the classroom oscillator. The comparison is fair only when mass, stiffness, damping, load, time step, and initial conditions match.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-16 16-opensees-mdof.html

- Lesson ID: 09-16
- Title: MDOF frames and modal analysis in OpenSeesPy
- Actual learning objective: A two-storey OpenSees model can be the shear building, or it can be a frame with joint rotation. Those are different structures. Only the first is required to match Lesson 09.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-17 17-history.html

- Lesson ID: 09-17
- Title: Ground-motion response-history analysis
- Actual learning objective: A response-history analysis finishes when the integrator completes every step inside the equilibrium tolerance. Credibility is a further argument about the model, the motion, and the checks.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-18 18-diaphragm.html

- Lesson ID: 09-18
- Title: Diaphragm behaviour and modelling assumptions
- Actual learning objective: A rigid diaphragm forces storeys to share one displacement. A flexible diaphragm lets them differ. The easier constraint is not automatically the adequate model.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-19 19-uncertainty.html

- Lesson ID: 09-19
- Title: Nonlinear interpretation and research uncertainty
- Actual learning objective: One finished nonlinear run is a single sample of a model. A suite is many motions. A validation needs evidence that is not the same data used to tune the model.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 09-20 20-project.html

- Lesson ID: 09-20
- Title: Integrated research-style project
- Actual learning objective: The project is one oscillator, one shear check, one OpenSees comparison when the library exists, and one modelling choice. It is small enough to finish, and it is not a seismic assessment.
- Main concept to visualise: Mass, stiffness, and damping set the oscillator.
- Best visual form: A mass, a spring, a damper, and a short free-response trace.
- Whether interaction is useful: Yes
- Required inputs: Mass scale and damping ratio.
- Outputs: Circular frequency and one displacement from freeResponse.
- Equations connected to the visual: circularFrequency and freeResponse. This is not a ground-motion record.
- Expected learner action: Increase mass, then increase damping.
- Verification check: The frequency is circularFrequency. The trace point is freeResponse.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 10. Shell Mechanics, Form-Finding and Structural Stability

20 lessons. Curvature, membrane and bending, force density, an educational shell, linear buckling, and a geometric nonlinear path. A local CalculiX run is not a design-code check, and this course is not ShellForm.

### 10-00 00-what.html

- Lesson ID: 10-00
- Title: What is a structural shell?
- Actual learning objective: A shell carries load through curvature. A fair drawing does not, by itself, tell you that it does.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-01 01-surfaces.html

- Lesson ID: 10-01
- Title: Geometry of curved surfaces
- Actual learning objective: A parametric surface is a map. The teaching cylinder is r(x, phi) = (x, R sin phi, R cos phi). It is not a form-found network.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-02 02-forms.html

- Lesson ID: 10-02
- Title: Surface differential geometry
- Actual learning objective: E, F, and G measure lengths on the surface. The second fundamental form measures how the normal turns.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-03 03-idealisation.html

- Lesson ID: 10-03
- Title: Shell geometry and structural behaviour
- Actual learning objective: The reference surface carries the geometry. The thickness is a length measured along the normal. Plate theory is the flat special case.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-04 04-membrane.html

- Lesson ID: 10-04
- Title: Membrane action in shells
- Actual learning objective: On a closed circular cylinder the hoop resultant is p R. That identity is equilibrium, not a finite element plot.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 10-05 05-bending.html

- Lesson ID: 10-05
- Title: Bending action and shell deformation
- Actual learning objective: Bending is the response to a change of curvature. Supports and imperfections ask for that change even when the designer wanted a membrane.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-06 06-material.html

- Lesson ID: 10-06
- Title: Material and geometric modelling of shells
- Actual learning objective: The teaching material is linear, isotropic, and constant through the thickness. It is not a concrete section and not a NiTi law.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-07 07-form-finding.html

- Lesson ID: 10-07
- Title: Equilibrium and form-finding
- Actual learning objective: Form-finding enforces equilibrium. A formula prescribes a shape. An optimiser chases an objective. They are different tasks.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-08 08-force-density.html

- Lesson ID: 10-08
- Title: Force-density method from first principles
- Actual learning objective: Force density makes a linear solve because q is data. The tripod free node is (1, 2/3, 1) m.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 10-09 09-laboratories.html

- Lesson ID: 10-09
- Title: Computational form-finding laboratories
- Actual learning objective: A network becomes a surface only after you decide how to connect it. Smoothing can leave the equilibrium you just proved.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 10-10 10-mesh.html

- Lesson ID: 10-10
- Title: From form-found geometry to shell models
- Actual learning objective: A surface, a mesh, a thickness, a material, a load, and a support are separate decisions. Gmsh is optional.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-11 11-elements.html

- Lesson ID: 10-11
- Title: Thin-shell finite element foundations
- Actual learning objective: A shell element needs membrane and bending kinematics. A constant-strain triangle has only the membrane part, and only in its plane.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-12 12-calculix.html

- Lesson ID: 10-12
- Title: CalculiX shell modelling
- Actual learning objective: The checked element is S8R. The cantilever tip is the beam formula. The Scordelis roof is a published numerical target. Neither file is ShellForm.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-13 13-static.html

- Lesson ID: 10-13
- Title: Linear static shell analysis
- Actual learning objective: Linear statics scales with the load on a fixed geometry. A reaction check is part of reading the answer.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-14 14-eigenvalue.html

- Lesson ID: 10-14
- Title: Linear buckling theory
- Actual learning objective: The course writes (K + lambda Kg) phi = 0. Lambda multiplies the reference load. It is not a measured capacity.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 10-15 15-shell-buckling.html

- Lesson ID: 10-15
- Title: Buckling of shell structures
- Actual learning objective: Shell buckling depends on curvature, thickness, stress path, and the edge. One roof benchmark does not license the next shape.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 10-16 16-imperfection.html

- Lesson ID: 10-16
- Title: Geometric imperfections and imperfection sensitivity
- Actual learning objective: A shallower stress-free arch peaks lower. That is an imperfection study of a two-bar model, not an eigenmode seeded into CalculiX.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-17 17-nonlinear.html

- Lesson ID: 10-17
- Title: Geometrically nonlinear shell analysis
- Actual learning objective: Geometric nonlinearity rebuilds equilibrium on the deformed shape. One Newton step is not the converged load. The cantilever NLGEOM run did not leave the linear tip.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-18 18-verification.html

- Lesson ID: 10-18
- Title: Verification, validation and mesh convergence
- Actual learning objective: A check names the quantity, the reference, the tolerance, and the limitation. A converged mesh is not an experiment.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 10-19 19-project.html

- Lesson ID: 10-19
- Title: Integrated research-style shell project
- Actual learning objective: The project is a short, reproducible shell argument. It is not a rerun of ShellForm or of the ribs study.
- Main concept to visualise: An elementary beam tip is a check, not a shell capacity.
- Best visual form: A cantilever line and the tip displacement from beamTip.
- Whether interaction is useful: Yes
- Required inputs: Thickness.
- Outputs: Tip displacement.
- Equations connected to the visual: beamTip in the shell course module. It is not ShellForm and not a design-code shell.
- Expected learner action: Increase the thickness and predict the tip movement.
- Verification check: The number is beamTip.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

## Course 11. Computational Materials and Constitutive Modelling

21 lessons. From material behaviour and stress-strain relationships to thermodynamically consistent computational material models.

### 11-00 00-what.html

- Lesson ID: 11-00
- Title: What is a constitutive model?
- Actual learning objective: A constitutive model turns strain and internal state into stress. A structural model still has to be built around it.
- Main concept to visualise: A classroom elastic line is not a calibrated material.
- Best visual form: Stress against strain, plus the shear modulus and a principal stress.
- Whether interaction is useful: Yes
- Required inputs: Axial strain.
- Outputs: Axial stress, shear modulus, and the major principal stress.
- Equations connected to the visual: sigma = E epsilon. elasticModuli and principal2d.
- Expected learner action: Increase the strain inside the elastic line.
- Verification check: The stress is E times the strain. No yield surface is applied.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-01 01-stress.html

- Lesson ID: 11-01
- Title: Stress: from force to the stress tensor
- Actual learning objective: Stress is force per area, then a traction on a face, then a tensor of those tractions.
- Main concept to visualise: A classroom elastic line is not a calibrated material.
- Best visual form: Stress against strain, plus the shear modulus and a principal stress.
- Whether interaction is useful: Yes
- Required inputs: Axial strain.
- Outputs: Axial stress, shear modulus, and the major principal stress.
- Equations connected to the visual: sigma = E epsilon. elasticModuli and principal2d.
- Expected learner action: Increase the strain inside the elastic line.
- Verification check: The stress is E times the strain. No yield surface is applied.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-02 02-strain.html

- Lesson ID: 11-02
- Title: Strain and deformation kinematics
- Actual learning objective: Engineering strain uses the original length. The tensor strain uses displacement gradients. Shear has two conventions.
- Main concept to visualise: A classroom elastic line is not a calibrated material.
- Best visual form: Stress against strain, plus the shear modulus and a principal stress.
- Whether interaction is useful: Yes
- Required inputs: Axial strain.
- Outputs: Axial stress, shear modulus, and the major principal stress.
- Equations connected to the visual: sigma = E epsilon. elasticModuli and principal2d.
- Expected learner action: Increase the strain inside the elastic line.
- Verification check: The stress is E times the strain. No yield surface is applied.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 11-03 03-elasticity.html

- Lesson ID: 11-03
- Title: Linear elasticity from first principles
- Actual learning objective: E, nu, G, K, and the Lame parameters are one isotropic law written in different tests.
- Main concept to visualise: A classroom elastic line is not a calibrated material.
- Best visual form: Stress against strain, plus the shear modulus and a principal stress.
- Whether interaction is useful: Yes
- Required inputs: Axial strain.
- Outputs: Axial stress, shear modulus, and the major principal stress.
- Equations connected to the visual: sigma = E epsilon. elasticModuli and principal2d.
- Expected learner action: Increase the strain inside the elastic line.
- Verification check: The stress is E times the strain. No yield surface is applied.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-04 04-energy.html

- Lesson ID: 11-04
- Title: Energy, work and thermodynamics of materials
- Actual learning objective: Elastic work can be stored. A loop that does not close can dissipate. The two are different accounts.
- Main concept to visualise: A classroom elastic line is not a calibrated material.
- Best visual form: Stress against strain, plus the shear modulus and a principal stress.
- Whether interaction is useful: Yes
- Required inputs: Axial strain.
- Outputs: Axial stress, shear modulus, and the major principal stress.
- Equations connected to the visual: sigma = E epsilon. elasticModuli and principal2d.
- Expected learner action: Increase the strain inside the elastic line.
- Verification check: The stress is E times the strain. No yield surface is applied.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-05 05-thermodynamics.html

- Lesson ID: 11-05
- Title: Thermodynamic restrictions on constitutive models
- Actual learning objective: At fixed temperature the mechanical inequality is stress power minus the rate of free energy.
- Main concept to visualise: A classroom elastic line is not a calibrated material.
- Best visual form: Stress against strain, plus the shear modulus and a principal stress.
- Whether interaction is useful: Yes
- Required inputs: Axial strain.
- Outputs: Axial stress, shear modulus, and the major principal stress.
- Equations connected to the visual: sigma = E epsilon. elasticModuli and principal2d.
- Expected learner action: Increase the strain inside the elastic line.
- Verification check: The stress is E times the strain. No yield surface is applied.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-06 06-plasticity.html

- Lesson ID: 11-06
- Title: Elasticity, plasticity and inelasticity
- Actual learning objective: Elastic strain can return. Plastic strain stays until the load path reverses it. Start in one dimension.
- Main concept to visualise: A trial stress outside the yield limit is returned to the limit.
- Best visual form: A stress-strain point before and after plasticUpdate.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Trial stress, returned stress, and whether the step yielded.
- Equations connected to the visual: plasticUpdate with the moduli passed in the scene. It is not a validated alloy.
- Expected learner action: Increase the strain through yield.
- Verification check: The returned state is plasticUpdate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-07 07-internal.html

- Lesson ID: 11-07
- Title: Internal variables and history-dependent material laws
- Actual learning objective: History is an internal variable. The current strain does not determine the stress.
- Main concept to visualise: A trial stress outside the yield limit is returned to the limit.
- Best visual form: A stress-strain point before and after plasticUpdate.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Trial stress, returned stress, and whether the step yielded.
- Equations connected to the visual: plasticUpdate with the moduli passed in the scene. It is not a validated alloy.
- Expected learner action: Increase the strain through yield.
- Verification check: The returned state is plasticUpdate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 11-08 08-return-map.html

- Lesson ID: 11-08
- Title: Constitutive update algorithms
- Actual learning objective: A trial freezes the state. A corrector moves it. The structural Newton calls that pair. It is not the same loop.
- Main concept to visualise: A trial stress outside the yield limit is returned to the limit.
- Best visual form: A stress-strain point before and after plasticUpdate.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Trial stress, returned stress, and whether the step yielded.
- Equations connected to the visual: plasticUpdate with the moduli passed in the scene. It is not a validated alloy.
- Expected learner action: Increase the strain through yield.
- Verification check: The returned state is plasticUpdate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-09 09-tangent.html

- Lesson ID: 11-09
- Title: Tangent moduli and numerical consistency
- Actual learning objective: The algorithmic tangent is the slope of the accepted update. A finite difference checks it only on the states and steps you actually ran.
- Main concept to visualise: A trial stress outside the yield limit is returned to the limit.
- Best visual form: A stress-strain point before and after plasticUpdate.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Trial stress, returned stress, and whether the step yielded.
- Equations connected to the visual: plasticUpdate with the moduli passed in the scene. It is not a validated alloy.
- Expected learner action: Increase the strain through yield.
- Verification check: The returned state is plasticUpdate.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-10 10-hysteresis.html

- Lesson ID: 11-10
- Title: Hysteresis and cyclic material response
- Actual learning objective: The enclosed area is net work. Dissipation is what remains after the free-energy change.
- Main concept to visualise: The educational return map updates an internal variable. It is not the structural fuse.
- Best visual form: Strain in, stress and the internal variable out.
- Whether interaction is useful: Yes
- Required inputs: Strain step.
- Outputs: Stress and z from nitiUpdate.
- Equations connected to the visual: nitiUpdate with nitiParams. The frame in the diagrid study does not call this function.
- Expected learner action: Step the strain and read z.
- Verification check: The pair is nitiUpdate. It is not an OpenSees material.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-11 11-sma.html

- Lesson ID: 11-11
- Title: Shape-memory alloys and superelasticity
- Actual learning objective: Superelasticity reverses on unloading. The shape-memory effect needs heat. This model has no temperature.
- Main concept to visualise: The educational return map updates an internal variable. It is not the structural fuse.
- Best visual form: Strain in, stress and the internal variable out.
- Whether interaction is useful: Yes
- Required inputs: Strain step.
- Outputs: Stress and z from nitiUpdate.
- Equations connected to the visual: nitiUpdate with nitiParams. The frame in the diagrid study does not call this function.
- Expected learner action: Step the strain and read z.
- Verification check: The pair is nitiUpdate. It is not an OpenSees material.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 11-12 12-superelastic.html

- Lesson ID: 11-12
- Title: One-dimensional superelastic constitutive modelling
- Actual learning objective: Derive the educational law first. Then read constitutive_sma.py and keep its omissions.
- Main concept to visualise: The educational return map updates an internal variable. It is not the structural fuse.
- Best visual form: Strain in, stress and the internal variable out.
- Whether interaction is useful: Yes
- Required inputs: Strain step.
- Outputs: Stress and z from nitiUpdate.
- Equations connected to the visual: nitiUpdate with nitiParams. The frame in the diagrid study does not call this function.
- Expected learner action: Step the strain and read z.
- Verification check: The pair is nitiUpdate. It is not an OpenSees material.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-13 13-free-energy.html

- Lesson ID: 11-13
- Title: Thermodynamic formulation of the NiTi return map
- Actual learning objective: The free energy, the trapezoidal work, and the discrete dissipation are taken from the source, including the coarse negative step.
- Main concept to visualise: The educational return map updates an internal variable. It is not the structural fuse.
- Best visual form: Strain in, stress and the internal variable out.
- Whether interaction is useful: Yes
- Required inputs: Strain step.
- Outputs: Stress and z from nitiUpdate.
- Equations connected to the visual: nitiUpdate with nitiParams. The frame in the diagrid study does not call this function.
- Expected learner action: Step the strain and read z.
- Verification check: The pair is nitiUpdate. It is not an OpenSees material.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-14 14-implement.html

- Lesson ID: 11-14
- Title: Implementing a NiTi return map in Python
- Actual learning objective: The implementation is a sequence of tests. The research file is the comparison, not a paste.
- Main concept to visualise: The educational return map updates an internal variable. It is not the structural fuse.
- Best visual form: Strain in, stress and the internal variable out.
- Whether interaction is useful: Yes
- Required inputs: Strain step.
- Outputs: Stress and z from nitiUpdate.
- Equations connected to the visual: nitiUpdate with nitiParams. The frame in the diagrid study does not call this function.
- Expected learner action: Step the strain and read z.
- Verification check: The pair is nitiUpdate. It is not an OpenSees material.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-15 15-testing.html

- Lesson ID: 11-15
- Title: Experimental materials testing and data processing
- Actual learning objective: A stress-strain curve is force and length turned into stress and strain, with a protocol and an uncertainty. The curves here are generated.
- Main concept to visualise: Changing a classroom parameter is not an inverse identification.
- Best visual form: Two return-map stresses from two values of E.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Stress and z for the course parameters, and stress for a larger E.
- Equations connected to the visual: nitiUpdate twice.
- Expected learner action: Compare the two stresses and read the limit.
- Verification check: Neither column is a fit to a laboratory curve.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-16 16-identification.html

- Lesson ID: 11-16
- Title: Inverse parameter identification
- Actual learning objective: An objective compares predicted and observed stress. Recovery on data the model generated is not a material test.
- Main concept to visualise: Changing a classroom parameter is not an inverse identification.
- Best visual form: Two return-map stresses from two values of E.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Stress and z for the course parameters, and stress for a larger E.
- Equations connected to the visual: nitiUpdate twice.
- Expected learner action: Compare the two stresses and read the limit.
- Verification check: Neither column is a fit to a laboratory curve.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-17 17-uncertainty.html

- Lesson ID: 11-17
- Title: Uncertainty, bootstrap and parameter confidence
- Actual learning objective: A close curve can hide a parameter that the data do not determine. The stored intervals are not calibrated coverage.
- Main concept to visualise: Changing a classroom parameter is not an inverse identification.
- Best visual form: Two return-map stresses from two values of E.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Stress and z for the course parameters, and stress for a larger E.
- Equations connected to the visual: nitiUpdate twice.
- Expected learner action: Compare the two stresses and read the limit.
- Verification check: Neither column is a fit to a laboratory curve.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-18 18-structural.html

- Lesson ID: 11-18
- Title: Material models inside structural simulation
- Actual learning objective: OpenSees integrates SelfCentering or Steel02. The Python return map is a different pathway, even where the stresses match.
- Main concept to visualise: Changing a classroom parameter is not an inverse identification.
- Best visual form: Two return-map stresses from two values of E.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Stress and z for the course parameters, and stress for a larger E.
- Equations connected to the visual: nitiUpdate twice.
- Expected learner action: Compare the two stresses and read the limit.
- Verification check: Neither column is a fit to a laboratory curve.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 11-19 19-response.html

- Lesson ID: 11-19
- Title: From material behaviour to structural response
- Actual learning objective: Same spring, same displacement, three laws. The comparison is not the diagrid campaign.
- Main concept to visualise: Changing a classroom parameter is not an inverse identification.
- Best visual form: Two return-map stresses from two values of E.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Stress and z for the course parameters, and stress for a larger E.
- Equations connected to the visual: nitiUpdate twice.
- Expected learner action: Compare the two stresses and read the limit.
- Verification check: Neither column is a fit to a laboratory curve.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 11-20 20-project.html

- Lesson ID: 11-20
- Title: Integrated project: develop, identify and verify a superelastic model
- Actual learning objective: Build, check, and label one educational superelastic model. Do not promote it to a validated law.
- Main concept to visualise: Changing a classroom parameter is not an inverse identification.
- Best visual form: Two return-map stresses from two values of E.
- Whether interaction is useful: Yes
- Required inputs: Strain.
- Outputs: Stress and z for the course parameters, and stress for a larger E.
- Equations connected to the visual: nitiUpdate twice.
- Expected learner action: Compare the two stresses and read the limit.
- Verification check: Neither column is a fit to a laboratory curve.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

## Course 12. Engineering Optimisation and Uncertainty Quantification

21 lessons. From design variables and constraints to surrogate-assisted, multi-objective engineering decisions under uncertainty.

### 12-00 00-what.html

- Lesson ID: 12-00
- Title: What is engineering optimisation?
- Actual learning objective: Optimisation is a decision with an objective, a feasible set, and a check. A folder of plots is not yet that decision.
- Main concept to visualise: Breadth and depth are design variables with two classroom limits.
- Best visual form: A grid of feasible and infeasible sections, plus the current stress and carbon.
- Whether interaction is useful: Yes
- Required inputs: Breadth and depth.
- Outputs: Stress, carbon, and whether both limits are met.
- Equations connected to the visual: response and feasible.
- Expected learner action: Change the depth and see the stress move.
- Verification check: Feasible means the course stress and deflection limits, not a code check.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-01 01-variables.html

- Lesson ID: 12-01
- Title: Design variables, objectives, and constraints
- Actual learning objective: A design variable is a choice. An objective is what the choice tries to improve. A constraint can reject the choice.
- Main concept to visualise: Breadth and depth are design variables with two classroom limits.
- Best visual form: A grid of feasible and infeasible sections, plus the current stress and carbon.
- Whether interaction is useful: Yes
- Required inputs: Breadth and depth.
- Outputs: Stress, carbon, and whether both limits are met.
- Equations connected to the visual: response and feasible.
- Expected learner action: Change the depth and see the stress move.
- Verification check: Feasible means the course stress and deflection limits, not a code check.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table yes, code yes, marked equation or superscript yes.

### 12-02 02-scaling.html

- Lesson ID: 12-02
- Title: Design spaces, units, and scaling
- Actual learning objective: A numerical method sees numbers. If one variable is in metres and another is in millimetres, a step of 0.1 is not the same kind of move.
- Main concept to visualise: Breadth and depth are design variables with two classroom limits.
- Best visual form: A grid of feasible and infeasible sections, plus the current stress and carbon.
- Whether interaction is useful: Yes
- Required inputs: Breadth and depth.
- Outputs: Stress, carbon, and whether both limits are met.
- Equations connected to the visual: response and feasible.
- Expected learner action: Change the depth and see the stress move.
- Verification check: Feasible means the course stress and deflection limits, not a code check.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 12-03 03-single.html

- Lesson ID: 12-03
- Title: Single-variable optimisation
- Actual learning objective: A stationary point is where the slope is zero. It is a minimum only when the function turns upwards, and only for the function you actually wrote.
- Main concept to visualise: Breadth and depth are design variables with two classroom limits.
- Best visual form: A grid of feasible and infeasible sections, plus the current stress and carbon.
- Whether interaction is useful: Yes
- Required inputs: Breadth and depth.
- Outputs: Stress, carbon, and whether both limits are met.
- Equations connected to the visual: response and feasible.
- Expected learner action: Change the depth and see the stress move.
- Verification check: Feasible means the course stress and deflection limits, not a code check.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-04 04-derivatives.html

- Lesson ID: 12-04
- Title: Numerical derivatives and sensitivity
- Actual learning objective: A finite difference audits a derivative. The step is part of the answer. A noisy structural solver can make a tiny step meaningless.
- Main concept to visualise: A central difference shows how stress moves with depth.
- Best visual form: The derivative of peak stress with respect to depth.
- Whether interaction is useful: Yes
- Required inputs: Depth.
- Outputs: The central difference and the stress.
- Equations connected to the visual: Central difference of peakStressMPa.
- Expected learner action: Move the depth and read the slope.
- Verification check: The slope is negative for this bending formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-05 05-gradient.html

- Lesson ID: 12-05
- Title: Gradient-based optimisation
- Actual learning objective: Gradient descent walks downhill. The step length decides whether it arrives, crawls, or steps over the bowl.
- Main concept to visualise: A central difference shows how stress moves with depth.
- Best visual form: The derivative of peak stress with respect to depth.
- Whether interaction is useful: Yes
- Required inputs: Depth.
- Outputs: The central difference and the stress.
- Equations connected to the visual: Central difference of peakStressMPa.
- Expected learner action: Move the depth and read the slope.
- Verification check: The slope is negative for this bending formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-06 06-kkt.html

- Lesson ID: 12-06
- Title: Constrained optimisation and KKT conditions
- Actual learning objective: At a constrained minimum the objective's desire to improve is balanced by the constraints that are actually holding the design.
- Main concept to visualise: A central difference shows how stress moves with depth.
- Best visual form: The derivative of peak stress with respect to depth.
- Whether interaction is useful: Yes
- Required inputs: Depth.
- Outputs: The central difference and the stress.
- Equations connected to the visual: Central difference of peakStressMPa.
- Expected learner action: Move the depth and read the slope.
- Verification check: The slope is negative for this bending formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-07 07-experiments.html

- Lesson ID: 12-07
- Title: Design of experiments
- Actual learning objective: A design of experiments spends evaluations on purpose. Four corners show extremes. A space-filling sample looks inside the box. Neither is free.
- Main concept to visualise: Breadth and depth are design variables with two classroom limits.
- Best visual form: A grid of feasible and infeasible sections, plus the current stress and carbon.
- Whether interaction is useful: Yes
- Required inputs: Breadth and depth.
- Outputs: Stress, carbon, and whether both limits are met.
- Equations connected to the visual: response and feasible.
- Expected learner action: Change the depth and see the stress move.
- Verification check: Feasible means the course stress and deflection limits, not a code check.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-08 08-sensitivity.html

- Lesson ID: 12-08
- Title: Sensitivity analysis
- Actual learning objective: A local slope is a tangent at one design. A global sensitivity is a statement about variation across a range, and it needs a distribution before it becomes a percentage.
- Main concept to visualise: A central difference shows how stress moves with depth.
- Best visual form: The derivative of peak stress with respect to depth.
- Whether interaction is useful: Yes
- Required inputs: Depth.
- Outputs: The central difference and the stress.
- Equations connected to the visual: Central difference of peakStressMPa.
- Expected learner action: Move the depth and read the slope.
- Verification check: The slope is negative for this bending formula.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-09 09-uncertainty.html

- Lesson ID: 12-09
- Title: Engineering uncertainty
- Actual learning objective: Uncertainty is not one thing. A load that varies, a constant you do not know, a wrong equation, and a noisy solver ask for different remedies.
- Main concept to visualise: A seed changes the sample, not the section.
- Best visual form: Stress samples from a live-load draw.
- Whether interaction is useful: Yes
- Required inputs: Seed.
- Outputs: Mean stress and the share above 120 MPa.
- Equations connected to the visual: monteCarloSeries.
- Expected learner action: Change the seed.
- Verification check: The section size stays fixed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 12-10 10-monte-carlo.html

- Lesson ID: 12-10
- Title: Monte Carlo simulation and uncertainty propagation
- Actual learning objective: Monte Carlo pushes input draws through the model. The output is a sample, not a reliability index, until the distribution and the sample size can carry that claim.
- Main concept to visualise: A seed changes the sample, not the section.
- Best visual form: Stress samples from a live-load draw.
- Whether interaction is useful: Yes
- Required inputs: Seed.
- Outputs: Mean stress and the share above 120 MPa.
- Equations connected to the visual: monteCarloSeries.
- Expected learner action: Change the seed.
- Verification check: The section size stays fixed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-11 11-surrogates.html

- Lesson ID: 12-11
- Title: Why surrogate models are needed
- Actual learning objective: A surrogate is a cheap model trained on expensive truths. It proposes. The original model still has to accept.
- Main concept to visualise: The surrogate approximates the beam. The beam is the check.
- Best visual form: Surrogate mean, beam stress, and the absolute gap.
- Whether interaction is useful: Yes
- Required inputs: Query depth.
- Outputs: Mean, truth, and absolute error from teachingGp.
- Equations connected to the visual: teachingGp against peakStressMPa.
- Expected learner action: Move the query depth off a training point.
- Verification check: Where the gap is not zero, keep the beam stress.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-12 12-gaussian.html

- Lesson ID: 12-12
- Title: Gaussian-process regression
- Actual learning objective: A Gaussian process is a distribution over functions, set by a mean and a kernel. The predictive variance is that distribution's spread, not a measured frequency.
- Main concept to visualise: The surrogate approximates the beam. The beam is the check.
- Best visual form: Surrogate mean, beam stress, and the absolute gap.
- Whether interaction is useful: Yes
- Required inputs: Query depth.
- Outputs: Mean, truth, and absolute error from teachingGp.
- Equations connected to the visual: teachingGp against peakStressMPa.
- Expected learner action: Move the query depth off a training point.
- Verification check: Where the gap is not zero, keep the beam stress.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 12-13 13-validation.html

- Lesson ID: 12-13
- Title: Surrogate validation and data leakage
- Actual learning objective: A random split of related designs can hide in the training set the very thing the test should have held out.
- Main concept to visualise: The surrogate approximates the beam. The beam is the check.
- Best visual form: Surrogate mean, beam stress, and the absolute gap.
- Whether interaction is useful: Yes
- Required inputs: Query depth.
- Outputs: Mean, truth, and absolute error from teachingGp.
- Equations connected to the visual: teachingGp against peakStressMPa.
- Expected learner action: Move the query depth off a training point.
- Verification check: Where the gap is not zero, keep the beam stress.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-14 14-acquisition.html

- Lesson ID: 12-14
- Title: Acquisition functions and active learning
- Actual learning objective: An acquisition function scores where to evaluate next. An upper confidence bound can explore or can screen. The same arithmetic is not a calibrated probability.
- Main concept to visualise: The surrogate approximates the beam. The beam is the check.
- Best visual form: Surrogate mean, beam stress, and the absolute gap.
- Whether interaction is useful: Yes
- Required inputs: Query depth.
- Outputs: Mean, truth, and absolute error from teachingGp.
- Equations connected to the visual: teachingGp against peakStressMPa.
- Expected learner action: Move the query depth off a training point.
- Verification check: Where the gap is not zero, keep the beam stress.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 12-15 15-pareto.html

- Lesson ID: 12-15
- Title: Multi-objective optimisation
- Actual learning objective: Two objectives compete when improving one hurts the other. The Pareto front is the set of compromises inside the set you actually searched.
- Main concept to visualise: Not dominated inside nine designs is not the global front.
- Best visual form: Nine teaching designs, cyan if not dominated.
- Whether interaction is useful: Yes
- Required inputs: None. The grid is fixed.
- Outputs: The count of designs that gridPoints does not mark dominated.
- Equations connected to the visual: gridPoints.
- Expected learner action: Read the count and the limit.
- Verification check: pymoo did not run.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-16 16-nsga.html

- Lesson ID: 12-16
- Title: NSGA-II
- Actual learning objective: NSGA-II keeps a population, sorts it into non-dominated layers, and uses crowding to avoid a collapsed front. One seed is one run.
- Main concept to visualise: Not dominated inside nine designs is not the global front.
- Best visual form: Nine teaching designs, cyan if not dominated.
- Whether interaction is useful: Yes
- Required inputs: None. The grid is fixed.
- Outputs: The count of designs that gridPoints does not mark dominated.
- Equations connected to the visual: gridPoints.
- Expected learner action: Read the count and the limit.
- Verification check: pymoo did not run.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-17 17-reliability.html

- Lesson ID: 12-17
- Title: Robust optimisation and reliability constraints
- Actual learning objective: A deterministic constraint polices one number. A chance constraint polices a fraction of outcomes. A small sample can satisfy either statement by luck.
- Main concept to visualise: A seed changes the sample, not the section.
- Best visual form: Stress samples from a live-load draw.
- Whether interaction is useful: Yes
- Required inputs: Seed.
- Outputs: Mean stress and the share above 120 MPa.
- Equations connected to the visual: monteCarloSeries.
- Expected learner action: Change the seed.
- Verification check: The section size stays fixed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 12-18 18-carbon.html

- Lesson ID: 12-18
- Title: Optimisation with embodied carbon
- Actual learning objective: A carbon objective is a number with a boundary, a functional unit, and a source. Change the unit and the optimum can change.
- Main concept to visualise: Not dominated inside nine designs is not the global front.
- Best visual form: Nine teaching designs, cyan if not dominated.
- Whether interaction is useful: Yes
- Required inputs: None. The grid is fixed.
- Outputs: The count of designs that gridPoints does not mark dominated.
- Equations connected to the visual: gridPoints.
- Expected learner action: Read the count and the limit.
- Verification check: pymoo did not run.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-19 19-diagrid.html

- Lesson ID: 12-19
- Title: Reading a real surrogate-assisted seismic optimisation study
- Actual learning objective: Read the expensive model, the surrogate, and the check as three different objects. Cite the file for each number.
- Main concept to visualise: Reading a study is not rerunning it.
- Best visual form: A sentence and a count of classroom designs.
- Whether interaction is useful: Yes
- Required inputs: None.
- Outputs: The classroom count and the statement that pymoo is not run.
- Equations connected to the visual: None.
- Expected learner action: Read the limit before treating a figure as the study.
- Verification check: No research search is executed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 12-20 20-project.html

- Lesson ID: 12-20
- Title: Integrated project
- Actual learning objective: Build one chain: a model, a sample, a surrogate, a split, a search, a reanalysis, and a report that knows its limits.
- Main concept to visualise: Reading a study is not rerunning it.
- Best visual form: A sentence and a count of classroom designs.
- Whether interaction is useful: Yes
- Required inputs: None.
- Outputs: The classroom count and the statement that pymoo is not run.
- Equations connected to the visual: None.
- Expected learner action: Read the limit before treating a figure as the study.
- Verification check: No research search is executed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

## Course 13. Sustainable Engineering and Carbon Assessment

21 lessons. A functional unit, a system boundary, and a synthetic member screen. The factors are teaching numbers, not EPDs, and this is not a building life-cycle assessment.

### 13-00 00-meaning.html

- Lesson ID: 13-00
- Title: What does sustainable engineering mean?
- Actual learning objective: A low-carbon kilogram is not yet a low-carbon structure. Safety, durability, and function stay in the decision.
- Main concept to visualise: The functional unit here is one member, and mass is not carbon.
- Best visual form: A labelled member and its steel mass.
- Whether interaction is useful: Yes
- Required inputs: Steel area.
- Outputs: Mass from steelMassKg.
- Equations connected to the visual: steelMassKg.
- Expected learner action: Change the area and read the mass.
- Verification check: No carbon factor is applied in this picture.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-01 01-lifecycle.html

- Lesson ID: 13-01
- Title: Life-cycle thinking
- Actual learning objective: Cradle-to-gate, cradle-to-site, cradle-to-grave, and beyond the boundary are different accounts.
- Main concept to visualise: The functional unit here is one member, and mass is not carbon.
- Best visual form: A labelled member and its steel mass.
- Whether interaction is useful: Yes
- Required inputs: Steel area.
- Outputs: Mass from steelMassKg.
- Equations connected to the visual: steelMassKg.
- Expected learner action: Change the area and read the mass.
- Verification check: No carbon factor is applied in this picture.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-02 02-functional-unit.html

- Lesson ID: 13-02
- Title: Functional units and reference study periods
- Actual learning objective: A declared unit scales a factor. A functional unit defines the job.
- Main concept to visualise: The functional unit here is one member, and mass is not carbon.
- Best visual form: A labelled member and its steel mass.
- Whether interaction is useful: Yes
- Required inputs: Steel area.
- Outputs: Mass from steelMassKg.
- Equations connected to the visual: steelMassKg.
- Expected learner action: Change the area and read the mass.
- Verification check: No carbon factor is applied in this picture.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-03 03-boundaries.html

- Lesson ID: 13-03
- Title: Goal, scope, and system boundaries
- Actual learning objective: A boundary is a list of what is inside. Change the list and the ranking can change.
- Main concept to visualise: Transport sits in A4. It does not rewrite A1-A3.
- Best visual form: A boundary with the product stage inside and the trip outside it.
- Whether interaction is useful: Yes
- Required inputs: Transport distance.
- Outputs: A1-A3 and A4 from steelModules.
- Equations connected to the visual: steelModules.
- Expected learner action: Lengthen the trip and see which term moves.
- Verification check: A1-A3 stays constant.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-04 04-epd.html

- Lesson ID: 13-04
- Title: Environmental Product Declarations
- Actual learning objective: An EPD is a product declaration under stated rules. It is not a building result.
- Main concept to visualise: Transport sits in A4. It does not rewrite A1-A3.
- Best visual form: A boundary with the product stage inside and the trip outside it.
- Whether interaction is useful: Yes
- Required inputs: Transport distance.
- Outputs: A1-A3 and A4 from steelModules.
- Equations connected to the visual: steelModules.
- Expected learner action: Lengthen the trip and see which term moves.
- Verification check: A1-A3 stays constant.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-05 05-metrics.html

- Lesson ID: 13-05
- Title: Carbon metrics and units
- Actual learning objective: GWP is a sum of quantity times a compatible factor. Units that do not match are a refusal, not a rounding.
- Main concept to visualise: Transport sits in A4. It does not rewrite A1-A3.
- Best visual form: A boundary with the product stage inside and the trip outside it.
- Whether interaction is useful: Yes
- Required inputs: Transport distance.
- Outputs: A1-A3 and A4 from steelModules.
- Equations connected to the visual: steelModules.
- Expected learner action: Lengthen the trip and see which term moves.
- Verification check: A1-A3 stays constant.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-06 06-a1a3.html

- Lesson ID: 13-06
- Title: Product-stage carbon: A1-A3
- Actual learning objective: A1 to A3 is raw material, transport to the manufacturer, and manufacturing. It is not the building.
- Main concept to visualise: The modules are separate terms. D is not inside A1-A3.
- Best visual form: A list of A1-A3, A4, A5, B, C, and D.
- Whether interaction is useful: Yes
- Required inputs: None. The course distance stays at 80 km.
- Outputs: Each module from steelModules.
- Equations connected to the visual: steelModules.
- Expected learner action: Read D separately from A to C.
- Verification check: The factors are teaching factors, not EPDs, and not a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-07 07-a4a5.html

- Lesson ID: 13-07
- Title: Transport and construction: A4-A5
- Actual learning objective: A4 is the haul. A5 in this course is a waste allowance, not a measured site energy.
- Main concept to visualise: The modules are separate terms. D is not inside A1-A3.
- Best visual form: A list of A1-A3, A4, A5, B, C, and D.
- Whether interaction is useful: Yes
- Required inputs: None. The course distance stays at 80 km.
- Outputs: Each module from steelModules.
- Equations connected to the visual: steelModules.
- Expected learner action: Read D separately from A to C.
- Verification check: The factors are teaching factors, not EPDs, and not a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-08 08-use.html

- Lesson ID: 13-08
- Title: Use stage: B modules
- Actual learning objective: Replacement is a count of extra products. Operational energy is a different module.
- Main concept to visualise: The modules are separate terms. D is not inside A1-A3.
- Best visual form: A list of A1-A3, A4, A5, B, C, and D.
- Whether interaction is useful: Yes
- Required inputs: None. The course distance stays at 80 km.
- Outputs: Each module from steelModules.
- Equations connected to the visual: steelModules.
- Expected learner action: Read D separately from A to C.
- Verification check: The factors are teaching factors, not EPDs, and not a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-09 09-end-of-life.html

- Lesson ID: 13-09
- Title: End-of-life and Module D
- Actual learning objective: End of life is inside C. A benefit to the next product is Module D and stays outside the sum.
- Main concept to visualise: The modules are separate terms. D is not inside A1-A3.
- Best visual form: A list of A1-A3, A4, A5, B, C, and D.
- Whether interaction is useful: Yes
- Required inputs: None. The course distance stays at 80 km.
- Outputs: Each module from steelModules.
- Equations connected to the visual: steelModules.
- Expected learner action: Read D separately from A to C.
- Verification check: The factors are teaching factors, not EPDs, and not a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-10 10-quantities.html

- Lesson ID: 13-10
- Title: Structural quantities and bill of materials
- Actual learning objective: A bill of materials is geometry, density, and a waste rule. It is not a carbon factor.
- Main concept to visualise: Two members can share a span without sharing an LCA.
- Best visual form: Steel and reinforced-concrete classroom responses.
- Whether interaction is useful: Yes
- Required inputs: None. The course sections stay fixed.
- Outputs: Feasibility flags and the concrete volume.
- Equations connected to the visual: steelResponse and rcResponse.
- Expected learner action: Compare the flags with the limits named in the equation.
- Verification check: Feasible is not a carbon result.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-11 11-concrete.html

- Lesson ID: 13-11
- Title: Reinforced-concrete structures
- Actual learning objective: A reinforced-concrete inventory is concrete plus steel bars, with a cracked section if deflection is part of the function.
- Main concept to visualise: Two members can share a span without sharing an LCA.
- Best visual form: Steel and reinforced-concrete classroom responses.
- Whether interaction is useful: Yes
- Required inputs: None. The course sections stay fixed.
- Outputs: Feasibility flags and the concrete volume.
- Equations connected to the visual: steelResponse and rcResponse.
- Expected learner action: Compare the flags with the limits named in the equation.
- Verification check: Feasible is not a carbon result.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-12 12-steel.html

- Lesson ID: 13-12
- Title: Steel and composite structures
- Actual learning objective: Structural steel does not have one carbon factor. This course uses one synthetic factor and says so.
- Main concept to visualise: Two members can share a span without sharing an LCA.
- Best visual form: Steel and reinforced-concrete classroom responses.
- Whether interaction is useful: Yes
- Required inputs: None. The course sections stay fixed.
- Outputs: Feasibility flags and the concrete volume.
- Equations connected to the visual: steelResponse and rcResponse.
- Expected learner action: Compare the flags with the limits named in the equation.
- Verification check: Feasible is not a carbon result.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-13 13-timber.html

- Lesson ID: 13-13
- Title: Timber, FRP, and alternative materials
- Actual learning objective: Timber and FRP are not a moral ranking. Biogenic carbon and durability can dominate the sentence.
- Main concept to visualise: Two members can share a span without sharing an LCA.
- Best visual form: Steel and reinforced-concrete classroom responses.
- Whether interaction is useful: Yes
- Required inputs: None. The course sections stay fixed.
- Outputs: Feasibility flags and the concrete volume.
- Equations connected to the visual: steelResponse and rcResponse.
- Expected learner action: Compare the flags with the limits named in the equation.
- Verification check: Feasible is not a carbon result.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-14 14-equivalence.html

- Lesson ID: 13-14
- Title: Structural systems and functional equivalence
- Actual learning objective: Two systems are alternatives only when the function matches, including the checks they can fail.
- Main concept to visualise: Two members can share a span without sharing an LCA.
- Best visual form: Steel and reinforced-concrete classroom responses.
- Whether interaction is useful: Yes
- Required inputs: None. The course sections stay fixed.
- Outputs: Feasibility flags and the concrete volume.
- Equations connected to the visual: steelResponse and rcResponse.
- Expected learner action: Compare the flags with the limits named in the equation.
- Verification check: Feasible is not a carbon result.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-15 15-quality.html

- Lesson ID: 13-15
- Title: Environmental data quality and uncertainty
- Actual learning objective: Data quality is geography, technology, time, and method. A synthetic label is a quality statement.
- Main concept to visualise: One scenario on transport is not a full uncertainty study.
- Best visual form: A4 at the chosen distance beside A4 at 800 km.
- Whether interaction is useful: Yes
- Required inputs: Distance.
- Outputs: A4 and A1-A3.
- Equations connected to the visual: steelModules.
- Expected learner action: Increase the distance.
- Verification check: A4 rises. A1-A3 does not. Neither is a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-16 16-monte-carlo.html

- Lesson ID: 13-16
- Title: Uncertainty propagation and Monte Carlo LCA
- Actual learning objective: Report a distribution. A mean hides the overlap that should stop a confident ranking.
- Main concept to visualise: One scenario on transport is not a full uncertainty study.
- Best visual form: A4 at the chosen distance beside A4 at 800 km.
- Whether interaction is useful: Yes
- Required inputs: Distance.
- Outputs: A4 and A1-A3.
- Equations connected to the visual: steelModules.
- Expected learner action: Increase the distance.
- Verification check: A4 rises. A1-A3 does not. Neither is a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 13-17 17-sensitivity.html

- Lesson ID: 13-17
- Title: Sensitivity and scenario analysis
- Actual learning objective: Sensitivity asks which assumption moves the ranking. A break-even is the value where the ranking ties.
- Main concept to visualise: One scenario on transport is not a full uncertainty study.
- Best visual form: A4 at the chosen distance beside A4 at 800 km.
- Whether interaction is useful: Yes
- Required inputs: Distance.
- Outputs: A4 and A1-A3.
- Equations connected to the visual: steelModules.
- Expected learner action: Increase the distance.
- Verification check: A4 rises. A1-A3 does not. Neither is a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-18 18-optimisation.html

- Lesson ID: 13-18
- Title: Carbon and structural optimisation
- Actual learning objective: Carbon can be an objective. It cannot repeal a structural constraint.
- Main concept to visualise: One scenario on transport is not a full uncertainty study.
- Best visual form: A4 at the chosen distance beside A4 at 800 km.
- Whether interaction is useful: Yes
- Required inputs: Distance.
- Outputs: A4 and A1-A3.
- Equations connected to the visual: steelModules.
- Expected learner action: Increase the distance.
- Verification check: A4 rises. A1-A3 does not. Neither is a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-19 19-studies.html

- Lesson ID: 13-19
- Title: Reading real structural-carbon studies
- Actual learning objective: A research carbon number is only as large as its file, its boundary, and its factor source.
- Main concept to visualise: A screening member is not a complete building LCA.
- Best visual form: The product-stage number with the limit written on the figure.
- Whether interaction is useful: Yes
- Required inputs: None.
- Outputs: A1-A3 for one steel member.
- Equations connected to the visual: steelModules product stage.
- Expected learner action: Read the limit before quoting the number.
- Verification check: The readout says this is not a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 13-20 20-project.html

- Lesson ID: 13-20
- Title: Integrated project: life-cycle carbon assessment of a structural system
- Actual learning objective: Defend a transparent comparison. Do not defend a universal winner.
- Main concept to visualise: A screening member is not a complete building LCA.
- Best visual form: The product-stage number with the limit written on the figure.
- Whether interaction is useful: Yes
- Required inputs: None.
- Outputs: A1-A3 for one steel member.
- Equations connected to the visual: steelModules product stage.
- Expected learner action: Read the limit before quoting the number.
- Verification check: The readout says this is not a building LCA.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

## Course 14. Research Software and Reproducibility

21 lessons. A script that runs and draws a plausible curve is not yet a research result. Another person should be able to see the question, the inputs, the method, the environment, the command, the outputs, and the limits.

### 14-00 00-reproducible.html

- Lesson ID: 14-00
- Title: What makes computational research reproducible?
- Actual learning objective: A program that runs, a test that passes, a repeated command, a checked equation, a comparison with the world, and a conclusion are six different claims.
- Main concept to visualise: A workflow is a sequence, and the reaction still follows the load.
- Best visual form: The named stages, with the reaction beside them.
- Whether interaction is useful: Yes
- Required inputs: Stage and uniform load.
- Outputs: The stage name and the left reaction.
- Equations connected to the visual: reactionsN.
- Expected learner action: Step the workflow and then change the load.
- Verification check: The page does not write a commit or run Git.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure yes, table no, code yes, marked equation or superscript yes.

### 14-01 01-script.html

- Lesson ID: 14-01
- Title: From a script to a research software project
- Actual learning objective: A single file that sets the load and prints a moment can be the right first draft. It is a poor final record.
- Main concept to visualise: A workflow is a sequence, and the reaction still follows the load.
- Best visual form: The named stages, with the reaction beside them.
- Whether interaction is useful: Yes
- Required inputs: Stage and uniform load.
- Outputs: The stage name and the left reaction.
- Equations connected to the visual: reactionsN.
- Expected learner action: Step the workflow and then change the load.
- Verification check: The page does not write a commit or run Git.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-02 02-anatomy.html

- Lesson ID: 14-02
- Title: Anatomy of a well-structured engineering repository
- Actual learning objective: Each kind of file has a job. Mixing the jobs is how a review misses a changed load.
- Main concept to visualise: A workflow is a sequence, and the reaction still follows the load.
- Best visual form: The named stages, with the reaction beside them.
- Whether interaction is useful: Yes
- Required inputs: Stage and uniform load.
- Outputs: The stage name and the left reaction.
- Equations connected to the visual: reactionsN.
- Expected learner action: Step the workflow and then change the load.
- Verification check: The page does not write a commit or run Git.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-03 03-git.html

- Lesson ID: 14-03
- Title: Git fundamentals: commits, branches, diffs, and history
- Actual learning objective: Git stores snapshots. The working tree, the staging area, and the commit are three different places.
- Main concept to visualise: A workflow is a sequence, and the reaction still follows the load.
- Best visual form: The named stages, with the reaction beside them.
- Whether interaction is useful: Yes
- Required inputs: Stage and uniform load.
- Outputs: The stage name and the left reaction.
- Equations connected to the visual: reactionsN.
- Expected learner action: Step the workflow and then change the load.
- Verification check: The page does not write a commit or run Git.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 14-04 04-commits.html

- Lesson ID: 14-04
- Title: Writing meaningful commits and reviewing changes
- Actual learning objective: The message is the index to the diff. A reviewer who trusts the message and skips the diff will still need the message to be true.
- Main concept to visualise: A workflow is a sequence, and the reaction still follows the load.
- Best visual form: The named stages, with the reaction beside them.
- Whether interaction is useful: Yes
- Required inputs: Stage and uniform load.
- Outputs: The stage name and the left reaction.
- Equations connected to the visual: reactionsN.
- Expected learner action: Step the workflow and then change the load.
- Verification check: The page does not write a commit or run Git.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure yes, table no, code yes, marked equation or superscript yes.

### 14-05 05-configuration.html

- Lesson ID: 14-05
- Title: Separating scientific inputs, configuration, and code
- Actual learning objective: The load is a decision about the question. The formula is a decision about the model. They do not belong on the same line.
- Main concept to visualise: The load is an input. The modulus is configuration.
- Best visual form: The configuration lines and the load control.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: The configured load and the modulus.
- Equations connected to the visual: DEFAULTS, with only the load replaced.
- Expected learner action: Change the load and watch the modulus stay.
- Verification check: The modulus stays at 210 GPa.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-06 06-environments.html

- Lesson ID: 14-06
- Title: Python environments, dependencies, and version control
- Actual learning objective: An environment is where code runs. A commit is which code you meant. You need both sentences.
- Main concept to visualise: The load is an input. The modulus is configuration.
- Best visual form: The configuration lines and the load control.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: The configured load and the modulus.
- Equations connected to the visual: DEFAULTS, with only the load replaced.
- Expected learner action: Change the load and watch the modulus stay.
- Verification check: The modulus stays at 210 GPa.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-07 07-lockfiles.html

- Lesson ID: 14-07
- Title: Lockfiles, dependency drift, and environment provenance
- Actual learning objective: A constraint says what you would accept. A lock says what you actually ran. Drift is the gap between them.
- Main concept to visualise: The load is an input. The modulus is configuration.
- Best visual form: The configuration lines and the load control.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: The configured load and the modulus.
- Equations connected to the visual: DEFAULTS, with only the load replaced.
- Expected learner action: Change the load and watch the modulus stay.
- Verification check: The modulus stays at 210 GPa.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-08 08-seeds.html

- Lesson ID: 14-08
- Title: Deterministic computation, random seeds, and stochastic studies
- Actual learning objective: A seed repeats a sequence. It does not make an uncertain load certain, and it does not name the generator.
- Main concept to visualise: The seed changes the sample, not the beam equation.
- Best visual form: The first row of samples.
- Whether interaction is useful: Yes
- Required inputs: Seed.
- Outputs: The first load factor and the first deflection.
- Equations connected to the visual: samples.
- Expected learner action: Change the seed.
- Verification check: The same seed repeats the same first row.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 14-09 09-hashes.html

- Lesson ID: 14-09
- Title: Data provenance, file integrity, and cryptographic hashes
- Actual learning objective: A hash names bytes. It does not know whether the bytes are the right science.
- Main concept to visualise: A fingerprint of the input changes when the input text changes.
- Best visual form: The load string and a teaching fingerprint.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: An 8-digit fingerprint.
- Equations connected to the visual: FNV-1a of the text. Not SHA-256.
- Expected learner action: Change the load and read the new fingerprint.
- Verification check: The page does not hash a file.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-10 10-tests.html

- Lesson ID: 14-10
- Title: Testing fundamentals: unit, integration, and regression tests
- Actual learning objective: A test is a question that is allowed to fail. The interesting part is which question you asked.
- Main concept to visualise: The integral checks the closed form. It does not validate the beam.
- Best visual form: Closed deflection, integrated deflection, and the gap.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Both deflections.
- Equations connected to the visual: midspanDeflectionClosedM and midspanDeflectionIntegratedM.
- Expected learner action: Raise the load and compare the two deflections.
- Verification check: A small gap is not an experiment.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 14-11 11-invariants.html

- Lesson ID: 14-11
- Title: Engineering tests: analytical benchmarks and numerical invariants
- Actual learning objective: The benchmark is a number you can derive. The invariant is a relation that survives a change of span.
- Main concept to visualise: The integral checks the closed form. It does not validate the beam.
- Best visual form: Closed deflection, integrated deflection, and the gap.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Both deflections.
- Equations connected to the visual: midspanDeflectionClosedM and midspanDeflectionIntegratedM.
- Expected learner action: Raise the load and compare the two deflections.
- Verification check: A small gap is not an experiment.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure yes, table no, code yes, marked equation or superscript yes.

### 14-12 12-metamorphic.html

- Lesson ID: 14-12
- Title: Property-based and metamorphic testing for numerical models
- Actual learning objective: You do not need a new closed form for every input if you know a relation between two runs.
- Main concept to visualise: The integral checks the closed form. It does not validate the beam.
- Best visual form: Closed deflection, integrated deflection, and the gap.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Both deflections.
- Equations connected to the visual: midspanDeflectionClosedM and midspanDeflectionIntegratedM.
- Expected learner action: Raise the load and compare the two deflections.
- Verification check: A small gap is not an experiment.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-13 13-notebooks.html

- Lesson ID: 14-13
- Title: Reproducible notebooks and separation of exploration from production code
- Actual learning objective: A notebook is a good place to think. It is a bad place to hide the only copy of a formula.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-14 14-logging.html

- Lesson ID: 14-14
- Title: Logging, diagnostics, exceptions, and failure transparency
- Actual learning objective: A failed analysis is a result about the input. It is not a deflection of zero.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-15 15-ci.html

- Lesson ID: 14-15
- Title: Continuous integration with GitHub Actions
- Actual learning objective: A workflow runs commands on a clean machine. A green mark means those commands exited successfully. It does not mean the science is true.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure yes, table no, code yes, marked equation or superscript no.

### 14-16 16-packaging.html

- Lesson ID: 14-16
- Title: Packaging Python research software and building a command-line interface
- Actual learning objective: A package is how the notebook, the test, and the command share one implementation. A command is how a stranger starts it.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-17 17-manifest.html

- Lesson ID: 14-17
- Title: Experiment metadata, provenance manifests, and result traceability
- Actual learning objective: The manifest is the index of a run. The report is the prose. The result file is the science. They are not one blob.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-18 18-containers.html

- Lesson ID: 14-18
- Title: Containers and portable computational environments
- Actual learning objective: A container pins a user-space snapshot. It does not pin the truth of a model, and this course does not ship one.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 14-19 19-archive.html

- Lesson ID: 14-19
- Title: Releases, archival, licensing, citation, and long-term preservation
- Actual learning objective: A branch name is a place to look today. An archive is a snapshot a stranger can still open later. A licence is not a citation.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 14-20 20-capstone.html

- Lesson ID: 14-20
- Title: Integrated capstone: build and audit a reproducible engineering experiment
- Actual learning objective: The bundle for this beam is the assessment. Repeating the number is not a claim that a structure was validated.
- Main concept to visualise: A manifest lists the inputs beside the result.
- Best visual form: Span, load, seed, and the closed-form deflection.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Those four fields.
- Equations connected to the visual: midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.
- Expected learner action: Change the load and see the seed stay.
- Verification check: No container and no paper are produced.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

## Course 15. Scientific Research and Publication

8 lessons. Write a claim another person can check, and say what the number does not establish. This course does not submit a paper.

### 15-00 00-question.html

- Lesson ID: 15-00
- Title: A question before a manuscript
- Actual learning objective: A manuscript starts by naming the object and the decision the number is for.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 15-01 01-evidence.html

- Lesson ID: 15-01
- Title: Evidence, units, and a checkable claim
- Actual learning objective: A claim that another person can check carries a number, a unit, and a method.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 15-02 02-beam.html

- Lesson ID: 15-02
- Title: The teaching beam, written as a manuscript
- Actual learning objective: The moment belongs in the same paragraph as the reaction, with the same assumptions.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 15-03 03-limits.html

- Lesson ID: 15-03
- Title: The stress the manuscript must not overclaim
- Actual learning objective: 72 MPa is the elastic bending stress of this section. It is not an allowable stress.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 15-04 04-figure.html

- Lesson ID: 15-04
- Title: A figure with units and a sign
- Actual learning objective: The downward deflection is 8/525 m. A curve without that sentence is not a figure.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 15-05 05-citation.html

- Lesson ID: 15-05
- Title: A repository is not a paper
- Actual learning objective: Cite the calculation you used. Do not invent a journal decision.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 15-06 06-limitations.html

- Lesson ID: 15-06
- Title: Limitations that stay in the paragraph
- Actual learning objective: A limitation that is only in a footnote the reader can miss has not been stated.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 15-07 07-defence.html

- Lesson ID: 15-07
- Title: Defend one claim without offering publication
- Actual learning objective: You can defend the teaching beam. You cannot leave this page with a submitted paper.
- Main concept to visualise: The manuscript beam is the Course 14 closed form.
- Best visual form: The uniform-load beam, supports, and the four readouts.
- Whether interaction is useful: Yes
- Required inputs: Uniform load.
- Outputs: Reactions, midspan moment, stress, and deflection.
- Equations connected to the visual: reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.
- Expected learner action: Change the load. At 12000 N/m the deflection is 8/525 m.
- Verification check: The four numbers are the Course 14 functions. Publication is not offered.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

## Course 16. Advanced Research Specialisations

8 lessons. Read every named specialisation against its classroom course and its research record. The studies are not rerun.

### 16-00 00-specialisation.html

- Lesson ID: 16-00
- Title: What a specialisation is
- Actual learning objective: A specialisation is a question with the door that is still closed written down.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 16-01 01-seismic.html

- Lesson ID: 16-01
- Title: Seismic models, without a shake table
- Actual learning objective: Course 09 teaches an oscillator. The diaphragm and diagrid studies are not that oscillator.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 16-02 02-shells.html

- Lesson ID: 16-02
- Title: Shells, form-finding, and what was not analysed
- Actual learning objective: Course 10 is an educational shell. It is not ShellForm and not the ribs study.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript yes.

### 16-03 03-materials.html

- Lesson ID: 16-03
- Title: The return map is not the fuse
- Actual learning objective: Course 11 teaches an educational return map. The diagrid frame does not call that map.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 16-04 04-optimisation.html

- Lesson ID: 16-04
- Title: A non-dominated set is not the global front
- Actual learning objective: Course 12 teaches a classroom search. The diagrid campaign is not that search.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 16-05 05-carbon.html

- Lesson ID: 16-05
- Title: The stored carbon count, with its boundary
- Actual learning objective: 5.7 percent is 0.0566346 written to one decimal. It is an A1-A3 screening median, not a life-cycle total.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 16-06 06-pavement.html

- Lesson ID: 16-06
- Title: A pavement model is not a pavement that was built
- Actual learning objective: The pavement record annualises carbon by a predicted life. No field measurement was opened.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.

### 16-07 07-next.html

- Lesson ID: 16-07
- Title: The next study, with the door still named
- Actual learning objective: Choose a next calculation only after you name what the present record does not establish.
- Main concept to visualise: A specialisation is a reading of a course and a record, not a new run.
- Best visual form: Three labelled doors: the classroom model, the research record, and what was not done.
- Whether interaction is useful: Yes
- Required inputs: Which door is open.
- Outputs: The sentence for that door.
- Equations connected to the visual: None. The studies are not rerun.
- Expected learner action: Open each door and read the limit.
- Verification check: No new result is computed.
- Accessibility fallback: The same numbers are written beside the figure. The picture is not the only carrier.
- Implementation status: interactive
- Already on the page: figure no, table no, code yes, marked equation or superscript no.
