"""Lesson prose for Course 09. The renderer writes the HTML."""

from render_pages import bullets, choice, eq, numeric, p

BODIES = [
    {
        "stand": "A load that changes in time asks the mass to accelerate. Statics is the special case in which that acceleration is negligible.",
        "objectives": [
            "Separate a static balance of forces from dynamic equilibrium.",
            "Name mass, stiffness, damping, and the three kinematic quantities.",
            "Distinguish free vibration from forced vibration, and energy stored from energy dissipated.",
        ],
        "previous": [
            "Course 03 treated an oscillator as a differential equation. Course 05 drew free-body diagrams. Course 07 assembled a stiffness. This lesson does not repeat those courses. It asks what changes when the displacement is a function of time.",
            "The <a href=\"../prerequisites.html\">prerequisite map</a> names the earlier results this course uses.",
        ],
        "intuition": [
            "Hold a mass on a spring, pull it aside, and let go. The spring pulls it back. Because the mass has inertia, it does not stop at the unloaded position. It overshoots, and the motion continues until something removes energy.",
            "If you push the mass very slowly, the spring force nearly matches your hand at every instant. Acceleration is small, and a static calculation is enough. If you push and release quickly, the acceleration is part of the balance.",
            "Damping is the name for the mechanisms that turn mechanical energy into heat: material hysteresis, friction at connections, air, and devices added for that purpose. A first model treats damping as a force proportional to velocity.",
        ],
        "technical": "".join([
            p("Take displacement u positive to the right, velocity u_dot, and acceleration u_ddot. A linear spring force on the mass is -k u, with k in newtons per metre. A linear viscous damper force is -c u_dot, with c in newton seconds per metre. An applied force F(t) is positive to the right."),
            p("Newton's second law on the mass is m u_ddot = F(t) - c u_dot - k u. Rearrangement gives the equation used for the rest of the course."),
            eq("m u_ddot + c u_dot + k u = F(t)"),
            p("Each term is a force, in newtons. Mass is in kilograms. The same equation is dynamic equilibrium: spring, damper, applied force, and the inertia force -m u_ddot sum to zero. That inertia force is D'Alembert's way of writing Newton's law. It is not an extra physical force from a support."),
            p("Free vibration means F(t) = 0 after the initial displacement and velocity have been set. Forced vibration means F(t) is prescribed for t greater than zero. Energy in the undamped free problem is kinetic energy plus spring energy, and it stays constant. A damper does negative work on the mass over a cycle in which velocity and damping force oppose each other."),
        ]),
        "engineering": [
            "The classroom oscillator is one degree of freedom: m = 1000 kg, k = 1e6 N/m, and, when damping is present, a damping ratio of 0.05. It is a teaching mass, not a building.",
            "A structural model later replaces this scalar k with a stiffness matrix and this scalar m with a mass matrix. The meaning of each term does not change. Inertia still balances the other forces.",
            "Units must be consistent before a number is compared. A mass entered in tonnes and a stiffness entered in newtons per millimetre will not produce a period in seconds unless the conversion is written down.",
        ],
        "worked": [
            "Release the classroom mass from u(0) = 0.01 m with zero velocity and no damper. The spring energy at release is one half k u squared, which is 50 J. The kinetic energy is zero. At the quarter period the displacement is zero and the kinetic energy is 50 J. The total has not changed.",
            "A static force of 1000 N on the same spring gives u = F/k = 0.001 m. That number is the static benchmark for later amplification. It is not the dynamic displacement under a changing load of the same peak.",
        ],
        "python": [
            "<a href=\"../exercises/free_vibration.py\">free_vibration.py</a> prints the period and the energy at release. The page does not run that file.",
        ],
        "lab_name": "Open the free-vibration laboratory",
        "practice": [
            "Sketch the free-body diagram of the mass and mark the positive direction of u.",
            "Compute the spring energy at 0.01 m and state the unit.",
            "Write one sentence that says when a static model is no longer enough.",
        ],
        "checks": numeric("What is the mechanical energy at release, in joules?", "energy_start_j", "1e-6", "2")
        + choice(
            "A constant force is applied so slowly that acceleration is negligible. Which equation remains?",
            "static",
            [
                ("static", "Acceleration has been neglected, so the spring balances the force.", "k u = F"),
                ("inertia", "That term is the part you dropped.", "m u_ddot = F"),
                ("record", "No ground motion was defined.", "The equation of base excitation"),
            ],
        ),
        "mistakes": [
            "Calling mass the weight, and entering 9810 N where a solver expects 1000 kg.",
            "Treating D'Alembert's inertia force as a load applied by the ground.",
            "Using a static displacement as if it were the peak under a changing force of the same magnitude.",
        ],
        "research": [
            "Every later seismic model in this course starts from this balance. The diaphragm and diagrid studies solve much larger versions of it. This lesson does not run those studies. The classroom model and the source implementation are separated in <a href=\"../applications.html\">applications.html</a>.",
        ],
        "summary": [
            "Dynamic equilibrium keeps the inertia force. Stiffness stores energy, mass carries kinetic energy, and damping dissipates energy. Free motion is fixed by initial conditions. Forced motion is fixed by F(t) as well.",
        ],
        "next": "Lesson 01 derives the same equation from the free-body diagram and fixes the sign convention used in every later check.",
    },
    {
        "stand": "The scalar equation is Newton's second law written on one coordinate, with a stated positive direction.",
        "objectives": [
            "Derive m u_ddot + c u_dot + k u = F(t) from a free-body diagram.",
            "State the unit of every term and the sign convention.",
            "Explain D'Alembert's form without adding a fictitious support.",
        ],
        "previous": [
            "Lesson 00 named the four ingredients. Course 05 is the static free-body diagram. Course 03 is the idea that u_ddot is the second derivative of u.",
        ],
        "intuition": [
            "Draw the mass as a block. The spring pulls toward the origin when the block is to the right of the origin. The damper pulls opposite the velocity. Your hand, if you are still pushing, is F(t).",
            "If the block is accelerating to the right, the net force from spring, damper, and hand must point to the right. That is the whole derivation.",
        ],
        "technical": "".join([
            p("Positive u, positive u_dot, positive u_ddot, and positive F share one direction. The spring constitutive statement for a linear spring fixed at the other end is force on the mass = -k u. The viscous constitutive statement is force on the mass = -c u_dot. These minus signs are part of the material model, not an extra convention layered on afterwards."),
            p("Newton: sum of forces in the positive direction equals m u_ddot. The sum is F(t) - c u_dot - k u. Therefore"),
            eq("m u_ddot + c u_dot + k u = F(t)"),
            p("D'Alembert moves the inertia term to the force side: F(t) - c u_dot - k u - m u_ddot = 0. The diagram then looks like a static diagram that includes -m u_ddot. The physics is unchanged. Do not also apply Newton's law to that diagram or the inertia will be counted twice."),
            p("Initial conditions are u(0) and u_dot(0). They are data, not consequences of the differential equation. A support that fixes u = 0 for all time is a different structure: the degree of freedom has been removed."),
        ]),
        "engineering": [
            "In a program, the same equation is M u_ddot + C u_dot + K u = F(t). The classroom scalar case is the 1 by 1 version. OpenSees and the educational integrator must be given the same m, c, k, F(t), time step, and initial conditions before their displacements are compared.",
            "A sign error usually appears as a restoring force that pushes the mass further away. The static check F = 1000 N, k = 1e6 N/m, u = 0.001 m catches that error before any time stepping.",
        ],
        "worked": [
            "m = 1000 kg, c = 0, k = 1e6 N/m, F = 0, u(0) = 0.01 m, u_dot(0) = 0. The equation reduces to u_ddot + 1000 u = 0. The circular frequency is the square root of 1000, about 31.6228 rad/s. That square root is derived in the next lesson. Here it is only a check that k/m has the unit 1/s squared.",
        ],
        "python": [
            "<a href=\"../exercises/free_vibration.py\">free_vibration.py</a> evaluates omega_n = sqrt(k/m) from the shared functions. Compare it with a hand square root before trusting a later plot.",
        ],
        "lab_name": "Open the free-vibration laboratory",
        "practice": [
            "Rewrite the equation with the inertia force on the left of a static-looking sum, and say what you must not do next.",
            "State the unit of c if c u_dot is in newtons and u_dot is in metres per second.",
            "Give u(0) and u_dot(0) for a mass released from rest at 10 mm.",
        ],
        "checks": numeric("What is the static displacement under 1000 N, in metres?", "static_m", "1e-9", "4")
        + choice(
            "The spring force on the mass is written +k u, with u positive to the right and F positive to the right. What is wrong?",
            "sign",
            [
                ("sign", "The spring must pull back toward the origin.", "The restoring force has the wrong sign."),
                ("unit", "The units can still be newtons.", "The unit of k is wrong, but the sign is fine."),
                ("mass", "Mass does not repair a spring sign.", "The mass should be entered as a weight."),
            ],
        ),
        "mistakes": [
            "Mixing a positive spring force with a positive applied force and still expecting oscillation about the origin.",
            "Forgetting that initial velocity is an independent datum.",
            "Comparing two programs that were given different units.",
        ],
        "research": [
            "Project notebooks that call a solver still rest on this sign convention. A later comparison with OpenSees in Lesson 15 uses the same positive direction. It does not import a research frame.",
        ],
        "summary": [
            "Write the free-body diagram, state the positive direction, insert the constitutive minus signs, and apply Newton once. D'Alembert is the same statement rearranged.",
        ],
        "next": "Lesson 02 solves the undamped free equation and names period, frequency, and phase.",
    },
    {
        "stand": "With no damper and no applied force, the mass and the spring set a single period.",
        "objectives": [
            "Solve the undamped free equation for given initial conditions.",
            "Relate circular frequency, frequency in hertz, and period.",
            "Compute amplitude and phase, and check a numerical example by hand.",
        ],
        "previous": [
            "Lesson 01 produced u_ddot + (k/m) u = 0 when c and F are zero. Course 03 solved that constant-coefficient equation. The symbols here are the structural ones.",
        ],
        "intuition": [
            "A stiffer spring returns the mass faster. A heavier mass is harder to accelerate, so the same spring takes longer. Nothing in that sentence requires damping or an earthquake.",
            "The motion is a cosine or a sine, or a mixture fixed by how you released the mass. The shape repeats. The time of one repeat is the period.",
        ],
        "technical": "".join([
            p("Set c = 0 and F = 0. The equation is u_ddot + omega_n squared u = 0, where the undamped circular frequency is"),
            eq("omega_n = sqrt(k/m)    T_n = 2 pi / omega_n    f_n = 1/T_n = omega_n / (2 pi)"),
            p("omega_n is in radians per second. f_n is in hertz, which is cycles per second. T_n is in seconds. Calling omega_n a frequency in hertz is a unit error of 2 pi."),
            p("The general solution is u(t) = A cos(omega_n t) + B sin(omega_n t). For release from rest, B = 0 and A = u(0). Equivalently u(t) = R cos(omega_n t - phi), where R is the amplitude and phi is the phase. For u(0) = u0 and u_dot(0) = 0, R = u0 and phi = 0 if the cosine form without a minus is used. State which form you chose."),
            p("At t = T_n/4 the cosine is zero. At t = T_n/2 the cosine is -1, so u = -u0. Those two times are hand checks for any later plot."),
        ]),
        "engineering": [
            "Classroom values: k/m = 1000 s^-2, so omega_n = sqrt(1000) which is about 31.6227766 rad/s, and T_n is about 0.198691765 s. Frequency in hertz is about 5.033 Hz.",
            "Change the mass in the laboratory and watch the period. Doubling the mass multiplies the period by sqrt(2) if k is fixed. Doubling k divides the period by sqrt(2) if m is fixed.",
            "The closed form is the analytical result. A time stepper is a numerical result. They are allowed to differ by a stated tolerance. They are not the same object.",
        ],
        "worked": [
            "u0 = 0.01 m, v0 = 0. Then u(t) = 0.01 cos(omega_n t). At a quarter period, u = 0. At a half period, u = -0.01 m. Velocity at release is 0. Velocity at the quarter period has magnitude omega_n u0.",
            "A second example: m = 2000 kg, same k. omega_n falls by sqrt(2), and the period rises by sqrt(2). The amplitude is still the release displacement because the velocity is still zero.",
        ],
        "python": [
            "<a href=\"../exercises/free_vibration.py\">free_vibration.py</a> prints the period and the half-period displacement. The expected half-period value is -0.01 m.",
        ],
        "lab_name": "Open the free-vibration laboratory",
        "practice": [
            "Compute omega_n and T_n for m = 1000 kg and k = 1e6 N/m without using the page.",
            "Evaluate u at T_n/4 and at T_n/2.",
            "Repeat the period for m = 4000 kg and explain the factor.",
        ],
        "checks": numeric("What is the undamped displacement at half a period, in metres?", "free_half_m", "1e-9", "4")
        + choice(
            "Which quantity is in radians per second?",
            "omega",
            [
                ("omega", "Circular frequency carries radians per second.", "omega_n = sqrt(k/m)"),
                ("hertz", "That one is cycles per second.", "f_n = 1/T_n"),
                ("period", "A period is a time.", "T_n"),
            ],
        ),
        "mistakes": [
            "Reporting sqrt(k/m) as a frequency in hertz.",
            "Using the half-period displacement as zero. That instant is the quarter period.",
            "Letting a plotting library choose the phase and then reading the peak off the wrong axis.",
        ],
        "research": [
            "A natural period is the first number a modal analysis must recover. Shell vibration uses the same idea on many degrees of freedom. This lesson is still one mass.",
        ],
        "summary": [
            "Undamped free motion is harmonic at omega_n = sqrt(k/m). The period is 2 pi / omega_n. Initial conditions fix amplitude and phase. The half-period check on this oscillator is -0.01 m.",
        ],
        "next": "Lesson 03 adds viscous damping and shows when the motion still crosses zero.",
    },
    {
        "stand": "A viscous damper pulls opposite the velocity. Whether the mass still oscillates depends on how large that force is beside the critical value.",
        "objectives": [
            "Define the damping ratio and critical damping.",
            "Distinguish underdamped, critically damped, and overdamped free response.",
            "Compute the damped frequency and the logarithmic decrement.",
        ],
        "previous": [
            "Lesson 02 is the undamped solution. Course 03 solved a damped oscillator with different numbers. The definitions here are the ones used for spectra and for Rayleigh damping later.",
        ],
        "intuition": [
            "A door closer that is too light lets the door swing through and bounce. One that is very heavy lets the door creep shut without a swing. Between those extremes there is a closer that returns the door as fast as possible without a crossing. That boundary is critical damping.",
            "Structural damping ratios for elastic response are often small, a few percent. The motion still oscillates. The peaks fall.",
        ],
        "technical": "".join([
            p("Critical damping is the smallest c for which free motion does not oscillate: c_cr = 2 sqrt(k m). The damping ratio is"),
            eq("zeta = c / c_cr = c / (2 sqrt(k m))"),
            p("zeta is dimensionless. If zeta is less than 1 the motion is underdamped. If zeta equals 1 it is critical. If zeta is greater than 1 it is overdamped. The underdamped circular frequency is"),
            eq("omega_d = omega_n sqrt(1 - zeta^2)"),
            p("The underdamped free response from rest is an exponentially decaying cosine at omega_d, with a phase fixed by the initial velocity. Successive peaks a period apart have ratio exp(2 pi zeta / sqrt(1 - zeta^2)). The natural log of that ratio is the logarithmic decrement"),
            eq("delta = 2 pi zeta / sqrt(1 - zeta^2)"),
            p("For small zeta, delta is approximately 2 pi zeta. That approximation is not required here. The exact decrement is the check."),
        ]),
        "engineering": [
            "For the classroom pair, c_cr = 2 sqrt(1e6 * 1000) = 2e3 * sqrt(10) newton seconds per metre. At zeta = 0.05, c is 0.05 times that value. omega_d is only slightly below omega_n because zeta squared is 0.0025.",
            "A named 5 percent is an assumption for this exercise. It is not a measurement of a building, and it is not evidence that a yielded structure still dissipates energy at that viscous ratio. Lesson 12 returns to that limit.",
            "The laboratory draws three periods at the zeta you set and names the regime. The curve for zeta below 1 is analytical, not a time stepper.",
        ],
        "worked": [
            "u0 = 0.01 m, v0 = 0, zeta = 0.05. One damped half-cycle is the time at which omega_d t = pi. The displacement there is -u0 exp(-zeta pi / sqrt(1 - zeta^2)), about -0.008545 m. The undamped value at its own half period was -0.01 m. Damping has reduced the magnitude and slightly lengthened the half-cycle.",
            "At zeta = 1 the oscillatory formula is not used. The critical solution from rest is u = u0 (1 + omega_n t) exp(-omega_n t), which stays non-negative for u0 positive.",
        ],
        "python": [
            "<a href=\"../exercises/damping.py\">damping.py</a> prints zeta, omega_d, the logarithmic decrement, and the damped half-cycle displacement.",
        ],
        "lab_name": "Open the damping-ratio laboratory",
        "practice": [
            "Compute c_cr and c for zeta = 0.05.",
            "Evaluate the underdamped displacement at the first negative peak.",
            "Say what changes in the formula when zeta = 1.2.",
        ],
        "checks": numeric("What is the underdamped displacement at the first half-cycle, in metres?", "free_damped_half_cycle_m", "1e-6", "6")
        + choice(
            "zeta = 1.4 on this spring and mass. Which description is right?",
            "over",
            [
                ("over", "zeta greater than 1 does not oscillate.", "Overdamped"),
                ("under", "Underdamped requires zeta below 1.", "Underdamped, with a reduced frequency"),
                ("resonance", "Resonance is a forced-vibration statement.", "At resonance"),
            ],
        ),
        "mistakes": [
            "Using omega_n in the decaying cosine when the derivation produced omega_d.",
            "Treating a code default of 5 percent as a measured decrement.",
            "Quoting the log decrement without saying it compares peaks separated by the damped period.",
        ],
        "research": [
            "Modal damping in a later frame is a list of zeta values, one idea per mode. The scalar definition on this page is what that list means. It is not a Rayleigh matrix yet.",
        ],
        "summary": [
            "zeta = c / (2 sqrt(k m)). Below 1, the motion oscillates at omega_d and the peaks fall by the logarithmic decrement. At and above 1, the free motion does not oscillate.",
        ],
        "next": "Lesson 04 drives the same oscillator with a harmonic force and shows resonance.",
    },
    {
        "stand": "A harmonic force at the natural frequency is amplified. Damping, not the stiffness alone, sets the resonant amplitude.",
        "objectives": [
            "Separate the transient from the steady state.",
            "Derive the steady amplitude and phase of a damped oscillator.",
            "Explain resonance and read a frequency-response curve.",
        ],
        "previous": [
            "Lessons 02 and 03 give omega_n and zeta. Course 03 plotted a resonance curve for a different oscillator. The derivation below is self-contained.",
        ],
        "intuition": [
            "Push a swing at the same point in every cycle and the swing grows until the pushes and the losses balance. Push at the wrong rhythm and the swing never becomes large. The rhythm that matches the swing is resonance.",
            "More damping means a lower peak at that rhythm. It does not move the undamped natural frequency. It does move the frequency of the highest steady amplitude, slightly, for a displacement response.",
        ],
        "technical": "".join([
            p("Let F(t) = F0 cos(omega t). Define the frequency ratio r = omega / omega_n. The general solution is the homogeneous solution from Lesson 03, which dies out if zeta is positive, plus a particular solution that continues. The continuing part is the steady state: u_p = D cos(omega t - phi)."),
            p("Substitute the particular solution. The steady amplitude and phase are"),
            eq("D = (F0/k) / sqrt((1 - r^2)^2 + (2 zeta r)^2)"),
            eq("tan phi = 2 zeta r / (1 - r^2)"),
            p("The static displacement is F0/k. The dynamic amplification is D divided by that static displacement. At r = 1, D = (F0/k) / (2 zeta) and phi = pi/2. The displacement then peaks when the force is zero, a quarter cycle later."),
            p("The transient depends on initial conditions and on cancelling the steady state at t = 0. A plot that starts from rest is not the steady curve until the transient has decayed. At zero damping the transient does not decay, and the resonant particular solution grows in time. The formula for D is then not a bounded amplitude."),
        ]),
        "engineering": [
            "Classroom force amplitude F0 = 1000 N. Static displacement = 0.001 m. At r = 1 and zeta = 0.05, D = 0.01 m and the amplification is 10. Phase is pi/2.",
            "At r = 0.5 the amplitude is smaller than the resonant value. The laboratory draws the total solution from rest in cyan and the steady state in sand so the transient is visible.",
            "A building has many frequencies. Resonance of one mode is a warning about that mode, not a statement that every mode is at r = 1.",
        ],
        "worked": [
            "r = 1, zeta = 0.05, F0/k = 0.001 m. Denominator = 2 * 0.05 = 0.1. D = 0.01 m. If zeta were 0.02, D would be 0.025 m. The force did not change. The damping did.",
            "phi = pi/2 means the steady displacement is D cos(omega t - pi/2) = D sin(omega t) if F = F0 cos(omega t). State the force's phase before quoting a lag.",
        ],
        "python": [
            "<a href=\"../exercises/harmonic.py\">harmonic.py</a> prints the resonant amplitude, the phase, and the amplification.",
        ],
        "lab_name": "Open the resonance laboratory",
        "practice": [
            "Compute D at r = 1 for zeta = 0.05 and for zeta = 0.10.",
            "Explain why the cyan and sand curves differ at early time.",
            "Say what the amplitude formula does not give when zeta = 0 and r = 1.",
        ],
        "checks": numeric("What is the steady resonant amplitude, in metres, at zeta = 0.05?", "resonance_amp_m", "1e-8", "4")
        + choice(
            "At r = 1 and zeta = 0.05, what is the steady phase lag of displacement behind a cosine force?",
            "halfpi",
            [
                ("halfpi", "The formula gives pi/2 when the stiffness and inertia terms cancel.", "pi/2 radians"),
                ("zero", "Zero lag is the static end of the curve, r near 0.", "0"),
                ("pi", "pi is the high-frequency inertia-dominated lag.", "pi radians for every r"),
            ],
        ),
        "mistakes": [
            "Reading the first peak of a from-rest plot as the steady amplitude.",
            "Using the undamped resonant formula on a damped structure, or the reverse.",
            "Calling amplification the displacement in metres.",
        ],
        "research": [
            "A design spectrum is not this harmonic curve. It summarises peaks under a ground motion. Resonance explains why a period near a strong part of that motion is costly. The spectrum itself is Lesson 06.",
        ],
        "summary": [
            "Steady state at frequency ratio r has a closed-form amplitude and phase. At r = 1 the amplitude is the static displacement divided by 2 zeta. Here that is 0.01 m, ten times the static value.",
        ],
        "next": "Lesson 05 replaces the applied force by a moving base. That is the earthquake problem.",
    },
    {
        "stand": "In an earthquake the ground accelerates. The force in the relative equation is minus mass times that ground acceleration, and it is not a static load of the same number.",
        "objectives": [
            "Define absolute displacement, ground displacement, and relative displacement.",
            "Derive m u_ddot + c u_dot + k u = -m u_g_ddot.",
            "Explain why a recorded acceleration is the usual input.",
        ],
        "previous": [
            "Lesson 01 is the force equation. Lesson 04 is harmonic forcing. No ground motion has been used yet.",
        ],
        "intuition": [
            "If the ground moves slowly and the mass follows it, the spring barely stretches. The absolute motion can be large while the relative displacement, which stresses the spring, is small.",
            "If the ground jerks, the mass is late because of inertia. The spring stretch is the relative displacement. Damage follows the stretch, the storey drift, not the absolute wandering of the whole site.",
        ],
        "technical": "".join([
            p("Let u_g(t) be the ground displacement in a fixed frame, positive in the same direction as the structural coordinate. Let u_absolute be the displacement of the mass in that frame. The relative displacement is u = u_absolute - u_g. The spring and the damper see u and u_dot, because both ends of a rigid base move with the ground."),
            p("The absolute acceleration is u_g_ddot + u_ddot. Newton on the mass, with no other applied force, is m (u_g_ddot + u_ddot) = -c u_dot - k u. Rearrangement gives the relative equation"),
            eq("m u_ddot + c u_dot + k u = -m u_g_ddot"),
            p("The right-hand side has the unit of force. It is an inertial loading expressed in the relative coordinate. It is not a static force you may replace by its peak and then divide by k, except as a rough bound that ignores dynamics."),
            p("Instruments usually record acceleration. Velocity and displacement of the ground come from integration and need a baseline. The relative equation needs u_g_ddot directly, which is why an accelerogram is the natural input. The structural outputs you plot may still be relative displacement and absolute acceleration. They are different quantities."),
        ]),
        "engineering": [
            "A harmonic ground acceleration u_g_ddot = A cos(omega_n t) with A = 1 m/s^2 is a teaching check, not a record. At zeta = 0.05 the pseudo-acceleration of that case is A / (2 zeta) = 10 m/s^2. The true peak absolute acceleration is A times sqrt(1 + 1/(4 zeta^2)), which is sqrt(101), about 10.05 m/s^2. They are close and they are not equal.",
            "The half-sine pulse of amplitude 0.5 m/s^2 and duration 0.2 s is the debug pulse from Course 08. It is not a recorded earthquake. The laboratory integrates the relative equation under that pulse.",
        ],
        "worked": [
            "m = 1000 kg and a ground acceleration of 1 m/s^2 gives an instantaneous right-hand side of -1000 N. The static displacement under a constant 1000 N force would be 0.001 m. A ground acceleration that varies at the natural frequency produces a much larger relative displacement, as Lesson 04 would predict for a harmonic force of amplitude 1000 N. The constant-force answer is only the r = 0 limit.",
        ],
        "python": [
            "<a href=\"../exercises/base_excitation.py\">base_excitation.py</a> prints the harmonic-base pseudo-acceleration and the absolute-acceleration peak, and checks that they differ. <a href=\"../project/run_project.py\">run_project.py --solve</a> runs OpenSeesPy <code>UniformExcitation</code> on a synthetic half-sine of 0.5 m/s^2 and 0.2 s, for the single oscillator and for the three-storey shear building of 1000 kg and 1e6 N/m. Each storey dashpot uses the 5 percent formula of one oscillator, and the two nodes of each dashpot share a coordinate so the element length is zero. The damping matrix is proportional to the stiffness, so the modal ratios are about 0.0223, 0.0623, and 0.0901. They are not all 5 percent. The single-oscillator displacement matches an independent Newmark step with gamma = 1/2 and beta = 1/4. The three-storey histories are written to a CSV with units. Absolute acceleration is the recorded relative acceleration plus the ground acceleration. A coarser time step is a different history. Average-acceleration Newmark is unconditionally stable for this linear building, which does not make an arbitrary step exact. The pulse is synthetic. It is not a recorded earthquake. The page does not run OpenSeesPy.",
        ],
        "lab_name": "Open the base-excitation laboratory",
        "practice": [
            "Define u, u_g, and u_absolute in one sentence each.",
            "Write the right-hand side when u_g_ddot = 0.5 m/s^2 and m = 1000 kg.",
            "Explain why integrating a relative displacement does not recover the ground motion.",
        ],
        "checks": numeric("For harmonic base acceleration of amplitude 1 m/s^2 at omega_n and zeta 0.05, what is the pseudo-acceleration in m/s^2?", "harmonic_base_psa_m_per_s2", "1e-6", "4")
        + choice(
            "The right-hand side -m u_g_ddot is which of these?",
            "inertial",
            [
                ("inertial", "It appears because Newton was written on the absolute acceleration.", "An inertial loading in the relative equation"),
                ("static", "A static force would not carry the ground acceleration.", "An ordinary static force equal to the weight"),
                ("damper", "The damper is the c u_dot term.", "The damping force"),
            ],
        ),
        "mistakes": [
            "Plotting relative displacement and calling it the ground displacement.",
            "Replacing -m u_g_ddot by its peak and dividing by k, then calling the result a dynamic analysis.",
            "Changing the sign of u_g_ddot without saying which way the ground axis points.",
        ],
        "research": [
            "Response-history studies integrate this equation, or its matrix form, under a ground acceleration. The classroom pulse is not those records. Provenance is Lesson 07.",
        ],
        "summary": [
            "Relative displacement stretches the structure. Absolute acceleration enters Newton. The earthquake input in the relative equation is -m times ground acceleration. A harmonic check shows pseudo-acceleration and true absolute acceleration can differ.",
        ],
        "next": "Lesson 06 builds a response spectrum by repeating that solution over many periods.",
    },
    {
        "stand": "A response spectrum is the peak response of many single-degree oscillators to one ground motion, plotted against their period.",
        "objectives": [
            "Construct a displacement spectrum, a pseudo-velocity, and a pseudo-acceleration.",
            "Distinguish spectral displacement, pseudo-acceleration, and the true peak absolute acceleration.",
            "Say what a single ordinate does and does not claim.",
        ],
        "previous": [
            "Lesson 05 is the relative equation. Lesson 03 is zeta. The spectrum adds a loop over natural period. It does not add a new differential equation.",
        ],
        "intuition": [
            "Imagine a row of mass-spring models on the same shaking table, each tuned to a different period, all at the same damping. Write down the largest relative displacement each one reaches. Plot those peaks against period. That plot is the displacement spectrum of that motion.",
            "A second motion produces a different plot. A spectrum is a property of a motion and a damping ratio, not a property of a building.",
        ],
        "technical": "".join([
            p("Fix zeta. For each natural period T, set omega_n = 2 pi / T, choose m and k = m omega_n squared, and integrate m u_ddot + c u_dot + k u = -m a_g(t) from rest. The spectral displacement Sd(T, zeta) is the maximum of the absolute relative displacement."),
            p("Pseudo-velocity and pseudo-acceleration are definitions, not extra analyses:"),
            eq("PSV = omega_n Sd    PSA = omega_n^2 Sd"),
            p("The true peak relative velocity is not PSV in general. The true peak absolute acceleration is not PSA in general. Absolute acceleration of the mass is u_g_ddot + u_ddot. Its peak is often close to PSA for modest damping, and the harmonic check in Lesson 05 shows a visible gap: PSA = 10 m/s^2 and the absolute peak is sqrt(101) m/s^2."),
            p("An ordinate is one point on that curve. It is the peak of one linear oscillator. It is not the peak of a nonlinear building, and it is not a storey drift until a structural model gives a length to divide by."),
        ]),
        "engineering": [
            "The included motion is the synthetic modulated sine in data/synthetic_modulated.csv. At the oscillator period equal to the undamped classroom period, the educational spectrum gives a spectral displacement, a pseudo-acceleration, and a peak absolute acceleration that are not the same number. The laboratory prints all three.",
            "The generator uses the average-acceleration Newmark method. Refining the time step is part of trusting an ordinate. An ordinate without a stated motion, damping, and unit is not interpretable.",
            "Scaling a record so that its peak ground acceleration matches a target does not make the spectrum match a target spectrum. Lesson 07 states that limit again, because it is often lost.",
        ],
        "worked": [
            "Harmonic ground acceleration of amplitude 1 m/s^2 at omega_n and zeta = 0.05. The steady relative displacement has amplitude (A/omega_n^2) / (2 zeta). Multiplying back by omega_n squared recovers PSA = A/(2 zeta) = 10 m/s^2. The true absolute acceleration peak is higher. If a program prints only one of them, name which one.",
        ],
        "python": [
            "<a href=\"../exercises/spectrum.py\">spectrum.py</a> builds the ordinate at the classroom period for the synthetic series and prints Sd, PSA, and the absolute peak.",
        ],
        "lab_name": "Open the response-spectrum laboratory",
        "practice": [
            "State the three quantities and the multiplication that defines PSA from Sd.",
            "Explain why two motions with the same peak acceleration can have different spectra.",
            "Name the damping ratio used for the ordinate you quote.",
        ],
        "checks": numeric("At the classroom period on the synthetic motion, what is the pseudo-acceleration in m/s^2?", "spectrum_psa_m_per_s2", "1e-4", "4")
        + choice(
            "Pseudo-acceleration is defined as which quantity?",
            "omega2",
            [
                ("omega2", "PSA is omega_n squared times spectral displacement.", "omega_n squared times Sd"),
                ("peak", "That peak is a different output of the same analysis.", "The peak absolute acceleration, by definition"),
                ("pga", "Peak ground acceleration is a property of the record, not of an oscillator.", "The peak of the ground acceleration"),
            ],
        ),
        "mistakes": [
            "Using PSA and the true peak acceleration as interchangeable without a check.",
            "Calling a PGA-scaled record spectrum-compatible.",
            "Reading an ordinate at the wrong damping.",
        ],
        "research": [
            "Modal response-spectrum analysis uses these ordinates. Combination of modal peaks is Lesson 11. A nonlinear time history does not read this curve as a substitute for the integration.",
        ],
        "summary": [
            "One ground motion and many oscillators produce Sd(T, zeta). PSV and PSA rescale that displacement. They are not automatically the true peak velocity and the true peak absolute acceleration.",
        ],
        "next": "Lesson 07 says what a ground-motion file must contain before it is allowed to drive that calculation.",
    },
    {
        "stand": "A ground motion used for a claim needs a source, a unit, a time step, and a licence. A synthetic series must not be dressed up as a record.",
        "objectives": [
            "Read an accelerogram as a time series with metadata.",
            "Describe baseline correction, filtering, and scaling without pretending they were done when they were not.",
            "Separate a real record from the synthetic file shipped with this course.",
        ],
        "previous": [
            "Lesson 06 consumes a series. Course 02 read tables without filling empty cells. The same discipline applies to samples.",
        ],
        "intuition": [
            "An accelerogram is a list of accelerations, taken at a fixed time step, at a named instrument, during a named earthquake. Lose the instrument and the unit, and the list is only a wiggle.",
            "Archives do not all grant the right to copy the samples into another repository. A right to look is not a right to republish.",
        ],
        "technical": "".join([
            p("A usable teaching file states: event, station, component, unit, time step, duration, how the samples were processed, the scale factor, the licence, and a checksum of the bytes you actually read. Horizontal components are not the vertical component. A vertical record is not a second horizontal sample."),
            p("Baseline correction removes a drift that integration would turn into a false permanent ground displacement. Filtering removes frequencies the instrument or the noise does not support. Both change the motion. If they were not done, say so."),
            p("Peak ground acceleration is the maximum absolute sample, in the unit of the file. Arias intensity used here is pi/(2g) times the integral of acceleration squared, with g = 9.80665 m/s^2 stated as the conventional constant in the code, not as a cited experiment. Significant duration here is the time from 5 percent to 95 percent of the cumulative integral of squared acceleration."),
            p("Scaling multiplies every sample by a constant. Matching a target peak acceleration does not match a target spectrum. Spectrum matching is a different operation and is not performed in this course."),
        ]),
        "engineering": [
            "data/synthetic_modulated.csv is identity synthetic-modulated-sine-v1. It has no event and no station. The unit is m/s^2. The time step is 0.01 s. The duration is 10 s. There are 1001 samples. The mean is removed and the peak absolute value is then set to 1 m/s^2. The scale after mean removal is about 1.00665. The SHA-256 is in data/PROVENANCE.md. No Butterworth filter was applied.",
            "data/debug_half_sine.csv is the 0.5 m/s^2, 0.2 s pulse. It is not the modulated file and not a record.",
            "PEER NGA-West2, the USGS National Strong-Motion Project, and the Engineering Strong-Motion database are linked from the provenance note. Their waveforms are not in this repository.",
        ],
        "worked": [
            "Read the CSV header time_s,acceleration_m_per_s2. Confirm the first time is 0 and the step is 0.01 s. Confirm the peak absolute value is 1. Confirm the mean is zero within roundoff. Then, and only then, pass the column to a spectrum routine. A unit of g would make every ordinate wrong by the factor you forgot.",
        ],
        "python": [
            "<a href=\"../exercises/signal.py\">signal.py</a> reloads the CSV, checks the checksum against the provenance file, and prints the peak, the mean, and the significant duration.",
        ],
        "lab_name": "Open the signal inspector",
        "practice": [
            "List the metadata that this synthetic file does not have.",
            "Explain why a scale to 1 m/s^2 is not spectrum matching.",
            "Say where a licensed record would sit, and why it must not reuse this filename.",
        ],
        "checks": numeric("What is the target peak of the synthetic series, in m/s^2?", "pga_m_per_s2", "1e-9", "2")
        + choice(
            "The modulated CSV has been scaled to a peak of 1 m/s^2. What may you claim?",
            "peak",
            [
                ("peak", "Only the peak of this synthetic series was set.", "The peak absolute sample is 1 m/s^2. The series is not a record and not spectrum-compatible."),
                ("code", "No code spectrum was computed.", "The motion matches a design spectrum."),
                ("event", "The provenance says the event is none.", "It is the recording of a named earthquake."),
            ],
        ),
        "mistakes": [
            "Relabelling the synthetic file with a station name.",
            "Dropping the unit when the numbers are copied into a solver.",
            "Treating a public web page as permission to commit the waveform.",
        ],
        "research": [
            "The diaphragm study and the diagrid study use recorded suites under the licences of those repositories. This course does not copy those suites and does not rerun them. One synthetic series is not a suite.",
        ],
        "summary": [
            "A motion without provenance cannot support a seismic claim. The file in this course is synthetic, mean-removed, peak-scaled, and checksummed. It is not spectrum-matched and not a record.",
        ],
        "next": "Lesson 08 writes the same balance for more than one mass.",
    },
    {
        "stand": "Two floors need two equations. The matrices are the bookkeeping of those equations, not a new physical law.",
        "objectives": [
            "Assemble mass, stiffness, and damping for a two-storey shear building.",
            "Write M u_ddot + C u_dot + K u = F(t).",
            "Solve the static case by hand and use it as a check.",
        ],
        "previous": [
            "Course 04 multiplied matrices. Course 07 assembled a bar stiffness. Course 05 is equilibrium of a member. The shear building is the dynamic assembly of two springs and two masses.",
        ],
        "intuition": [
            "A two-storey frame that sways, with floors much stiffer than the columns, can be taught as two masses and two lateral springs. The lower spring connects the ground to the first floor. The upper spring connects the two floors. A floor moves less if both springs restrain it.",
            "The lower spring feels the difference between the first-floor displacement and zero. The upper spring feels the difference between the floors. That difference is why the stiffness matrix has off-diagonal terms.",
        ],
        "technical": "".join([
            p("Let u1 and u2 be the lateral displacements of the lower floor and the roof, positive in the same direction. Each storey stiffness is k and each mass is m. Equilibrium of each floor, including inertia, gives"),
            eq("m u1_ddot + c1_dot terms + (2k) u1 - k u2 = F1(t)"),
            eq("m u2_ddot + k (u2 - u1) = F2(t)"),
            p("In matrices, with a damping matrix C assembled in the same pattern when the dampers follow the storeys,"),
            eq("M u_ddot + C u_dot + K u = F(t)"),
            eq("M = diag(m, m)    K = [[2k, -k], [-k, k]]"),
            p("The ground is fixed, so it is not an unknown. A free base would be a different model. Positive forces and positive displacements share a direction, as in Lesson 01."),
        ]),
        "engineering": [
            "m = 1000 kg and k = 1e6 N/m at each storey. Equal static forces of 1000 N give u1 = 0.002 m and u2 = 0.003 m. You can check by spring forces: the upper spring carries 1000 N over a relative displacement of 0.001 m, and the lower spring carries 2000 N over 0.002 m.",
            "A lumped mass on the floor is an assumption. A consistent mass matrix from a beam element is a different assumption. Do not mix the static check of this shear building with a frame that has joint rotation and then call a mismatch a solver bug.",
        ],
        "worked": [
            "From the second equation, k (u2 - u1) = 1000, so u2 - u1 = 0.001 m. From the first, 2k u1 - k u2 = 1000. Substitute u2 = u1 + 0.001 to get k u1 = 2000, so u1 = 0.002 m and u2 = 0.003 m.",
        ],
        "python": [
            "<a href=\"../exercises/shear.py\">shear.py</a> solves the same two equations and prints both floors.",
        ],
        "lab_name": "Open the two-degree laboratory",
        "practice": [
            "Write K for three equal storeys by the same difference argument.",
            "Recover the storey shears from the 2 mm and 3 mm displacements.",
            "Say which degree of freedom was removed by the fixed base.",
        ],
        "checks": numeric("What is the static roof displacement, in metres, under two 1000 N forces?", "roof_static_m", "1e-9", "4")
        + choice(
            "Why does K have a minus k in the off-diagonal?",
            "relative",
            [
                ("relative", "The upper spring force depends on u2 - u1.", "The storey spring sees a relative displacement."),
                ("mass", "Mass is diagonal in this idealisation.", "The masses are coupled by inertia."),
                ("signbug", "The minus sign is required by equilibrium.", "It is a sign error that should be removed."),
            ],
        ),
        "mistakes": [
            "Using a diagonal stiffness for a shear building and losing the storey coupling.",
            "Applying the ground acceleration as F without the minus mass factor of Lesson 05.",
            "Checking a beam-column frame against this shear solution.",
        ],
        "research": [
            "Reduced-order storey models in the diaphragm work are cousins of this idealisation. The two-mass teaching model is not that building and not the 605-analysis matrix.",
        ],
        "summary": [
            "The multi-degree equation is the same force balance written once per free coordinate. For this shear building, K is tridiagonal with 2k and k on the diagonal pattern shown above, and the static roof check is 3 mm.",
        ],
        "next": "Lesson 09 finds the free-vibration shapes of that matrix pair.",
    },
    {
        "stand": "A mode is a shape that oscillates at one frequency. The frequencies and shapes come from a generalised eigenproblem, the same linear algebra as Course 04, with K and M in the structural seats.",
        "objectives": [
            "Derive (K - omega squared M) phi = 0.",
            "Compute the two frequencies and shapes of the shear building.",
            "State modal orthogonality and the fact that a mode's sign is arbitrary.",
        ],
        "previous": [
            "Lesson 08 built K and M. Course 04 defined a generalised eigenvalue problem. Course 07 used a stiffness matrix. Buckling in Course 08 is a different eigenproblem and is not this one.",
        ],
        "intuition": [
            "Pull both floors aside in just the right ratio and release them. If you chose a mode, they pass back through the origin together and keep that ratio. Any other shape is a mixture of the modes and looks more complicated.",
            "The lower frequency is usually a sway in which both floors move the same way. The higher frequency has a node: the floors move in opposite directions.",
        ],
        "technical": "".join([
            p("Free undamped motion is M u_ddot + K u = 0. Look for u = phi sin(omega t + phase), or the complex exponential of the same frequency. Then"),
            eq("(K - omega^2 M) phi = 0"),
            p("A nontrivial phi exists when det(K - omega^2 M) = 0. That algebraic equation supplies the natural circular frequencies. Each frequency has a shape phi. The sign of phi is arbitrary because the equation is homogeneous. Scaling is arbitrary until you normalise."),
            p("Mass normalisation asks phi transpose M phi = 1. Stiffness normalisation then gives phi transpose K phi = omega squared. Orthogonality of two different modes of this symmetric pair is phi_i transpose M phi_j = 0 and phi_i transpose K phi_j = 0."),
            p("For the equal shear building the frequencies have the closed form omega squared = (k/m) (3 plus or minus sqrt(5)) / 2. The roof-to-floor ratios are (1 plus or minus sqrt(5)) / 2, with the larger ratio on the first mode when the floor component is 1."),
        ]),
        "engineering": [
            "Numerically, omega_1 is about 19.544 rad/s and omega_2 is about 51.167 rad/s. The orthogonality product phi_1 transpose M phi_2 is on the order of 1e-13 kg for the shapes used in the code, which is roundoff, not a coupling.",
            "A three-storey uniform shear building uses omega_j = 2 sqrt(k/m) sin((2j-1) pi / (4n+2)). The shape component at floor i is sin(i (2j-1) pi / (2n+1)). The laboratory can draw that shape. The sign is still arbitrary.",
            "numpy.linalg.eigh in current NumPy does not accept a second matrix. A generalised solve uses scipy.linalg.eigh(K, M). The teaching code uses the closed form so the browser does not need an eigensolver.",
        ],
        "worked": [
            "Floor component 1, first-mode roof component (1+sqrt(5))/2 which is about 1.618. Second mode, (1-sqrt(5))/2 which is about -0.618. Both floors move together in mode 1. They oppose each other in mode 2.",
            "Check omega_1 squared against (k/m)(3-sqrt(5))/2. k/m = 1000. The product should match the square of the reported frequency.",
        ],
        "python": [
            "<a href=\"../exercises/modes.py\">modes.py</a> prints both frequencies, both ratios, and the orthogonality product.",
        ],
        "lab_name": "Open the mode-shape laboratory",
        "practice": [
            "Compute both values of omega squared from (3 plus or minus sqrt(5))/2 times k/m.",
            "Explain why flipping the sign of a shape is the same mode.",
            "Say how this eigenproblem differs from a buckling eigenproblem.",
        ],
        "checks": numeric("What is the first circular frequency of the two-storey shear building, in rad/s?", "omega_1_rad_s", "1e-4", "4")
        + choice(
            "phi transpose M phi for two different modes of this undamped pair should be",
            "zero",
            [
                ("zero", "Distinct modes of a symmetric K and M are mass-orthogonal.", "Zero, apart from roundoff"),
                ("mass", "That is phi transpose M phi for one mode only if you chose that normalisation.", "The total mass, always"),
                ("one", "One is a choice of normalisation, not a requirement of the eigenproblem.", "Exactly 1, before any normalisation"),
            ],
        ),
        "mistakes": [
            "Treating a buckling factor as a natural frequency. Buckling is (K + lambda K_g) phi = 0, not (K - omega squared M) phi = 0.",
            "Comparing a frame eigenmode that includes joint rotation with this shear shape.",
            "Forgetting that the solver may flip a sign between versions.",
        ],
        "research": [
            "Shell vibration frequencies come from the same generalised eigenproblem on a shell mass and stiffness. Shell buckling is the geometric eigenproblem. This course does not analyse a shell.",
        ],
        "summary": [
            "Free vibration of an undamped multi-degree system is a generalised eigenproblem. Frequencies are physical. Mode signs and scales are not, until you normalise. Orthogonality is the property that lets modes be coordinates.",
        ],
        "next": "Lesson 10 uses those orthogonal shapes as coordinates and asks how much mass each mode moves.",
    },
    {
        "stand": "Modal coordinates are a change of basis. A participation factor says how strongly the load, or the ground, drives each mode. Effective mass says how much of the mass that mode represents.",
        "objectives": [
            "Expand the displacement in modes and find the modal equation.",
            "Compute participation factors and effective modal mass.",
            "Explain when truncating the higher modes is honest, and when it is not.",
        ],
        "previous": [
            "Lesson 09 gives orthogonal modes. Course 04 is a change of basis. The algebra below is that change of basis applied to M and K.",
        ],
        "intuition": [
            "A ground motion pushes every mass the same way. A mode in which the floors already move together is easy for that push to excite. A mode in which the floors cancel is harder to excite with a uniform push. Effective mass measures that ease.",
            "Keeping only the first mode is like sketching a sway and ignoring the wiggle. For a tall building and a motion rich in short periods, the wiggle can dominate the acceleration even when the sway dominates the displacement.",
        ],
        "technical": "".join([
            p("Write u = Phi q, where the columns of Phi are modes and q holds the modal coordinates. Substitute into M u_ddot + C u_dot + K u = F, multiply by Phi transpose, and use orthogonality. If C is also orthogonal in these modes, each modal equation stands alone:"),
            eq("m_i q_i_ddot + c_i q_i_dot + k_i q_i = phi_i transpose F"),
            p("For a uniform support acceleration, F = -M iota u_g_ddot, where iota is a column of ones for the driven direction. The modal participation factor used here is gamma_i = (phi_i transpose M iota) / (phi_i transpose M phi_i). The effective modal mass is (phi_i transpose M iota) squared / (phi_i transpose M phi_i)."),
            p("Summed over a complete set of modes, the effective masses equal the mass that iota can excite. For this two-storey model that total is 2000 kg. A missing mode shows up as a missing part of that sum. The sum is a check on the basis, not a check on strength."),
        ]),
        "engineering": [
            "The static roof under equal 1000 N forces is 0.003 m. Rebuilding that displacement from both modes recovers 0.003 m. Mode 1 alone gives about 0.003065 m. The gap is about 0.065 mm. Equal forces happen to lie close to mode 1, so the second mode is a small correction for this load. A different load, or a displacement-sensitive local quantity, can make the second mode large. Do not generalise this one gap into a rule that higher modes are negligible.",
            "The laboratory draws the two effective masses. Their sum is 2000 kg.",
        ],
        "worked": [
            "If the first effective mass were 1800 kg and the second 200 kg, a first-mode-only model would still move 90 percent of the mass under a uniform ground acceleration. It would still miss the 200 kg part of the force, and it would miss the higher-frequency acceleration. Report the ratio and the quantity you care about.",
        ],
        "python": [
            "<a href=\"../exercises/participation.py\">participation.py</a> prints both effective masses, their sum, and the mode-1 roof beside the static roof.",
        ],
        "lab_name": "Open the participation laboratory",
        "practice": [
            "Compute the sum of effective masses and compare it with 2000 kg.",
            "Explain the 0.065 mm roof gap without calling higher modes irrelevant.",
            "Name a response quantity for which a high mode often matters more than it does for roof displacement.",
        ],
        "checks": numeric("What is the sum of the two effective modal masses, in kilograms?", "effective_sum_kg", "1e-6", "2")
        + choice(
            "Mode 1 alone, for the equal static forces, gives a roof that is",
            "close",
            [
                ("close", "The gap is about 0.065 mm on a 3 mm roof, and mode 1 is slightly high.", "Slightly different from 0.003 m. Both modes recover 0.003 m."),
                ("exact", "The second mode is small here, not absent.", "Exactly 0.003 m, so the second mode is zero."),
                ("half", "The first mode carries most of this particular load.", "About half of 0.003 m."),
            ],
        ),
        "mistakes": [
            "Quoting a participating-mass percentage without saying which direction iota points.",
            "Treating a small roof error on one static load as proof that higher modes never matter.",
            "Normalising modes one way in the factor and another way in the mass.",
        ],
        "research": [
            "Reduced-order seismic models live or die by which modes, or which Ritz vectors, they keep. The two-mode teaching sum is complete for this shear building. It is not a reduced model of a wall-frame building.",
        ],
        "summary": [
            "Physical coordinates are a sum of modal coordinates. Participation and effective mass say how a uniform inertia load sees each mode. A complete basis of this model sums to 2000 kg. Truncation must be judged for the response you will report.",
        ],
        "next": "Lesson 11 combines modal peaks when the signs and the timing are not kept, and it says when that combination is the wrong tool.",
    },
    {
        "stand": "A response spectrum gives a peak for each mode, not a history. Combining those peaks is a statistical rule about the peaks. It is not a way to add steps of a nonlinear analysis.",
        "objectives": [
            "Write the SRSS and CQC combinations and the correlation coefficient.",
            "Explain when SRSS is reasonable and when closely spaced modes need CQC.",
            "Keep modal combination separate from nonlinear time-history post-processing.",
        ],
        "previous": [
            "Lesson 10 produces one peak per mode if each modal oscillator is read from a spectrum. Course 04 is comfortable with a sum of squares. The correlation formula is new.",
        ],
        "intuition": [
            "Two modes that peak at unrelated times should not be added as if they peaked together. The square root of the sum of squares is a way to combine magnitudes when you refuse to pretend you know the signs.",
            "Two modes with almost the same frequency do peak together. Treating them as unrelated underestimates the combination. A correlation coefficient near 1 restores the addition.",
        ],
        "technical": "".join([
            p("Let r_i be the peak modal contribution to one response quantity, with its sign dropped. The square root of the sum of the squares is"),
            eq("R_srss = sqrt(sum r_i^2)"),
            p("The complete quadratic combination keeps a correlation rho_ij between modes i and j:"),
            eq("R_cqc = sqrt(sum_i sum_j r_i rho_ij r_j)"),
            p("For equal modal damping zeta, one standard coefficient is"),
            eq("rho_ij = 8 zeta^2 (1+beta) beta^(3/2) / ((1-beta^2)^2 + 4 zeta^2 beta (1+beta)^2)"),
            p("where beta = omega_i / omega_j. If beta = 1, then rho = 1. CQC then returns the absolute sum. If the frequencies are far apart and zeta is small, rho is small and CQC is close to SRSS."),
            p("These formulae combine peaks. A nonlinear time history already contains the simultaneous storey drifts. Combining those histories by SRSS or CQC is a category error."),
        ]),
        "engineering": [
            "Peaks 0.012 m and 0.004 m give SRSS = sqrt(0.000144 + 0.000016) = sqrt(0.00016), about 0.012649 m. The absolute sum is 0.016 m. SRSS is smaller because it does not assume the peaks coincide.",
            "Equal damping 0.05, frequencies 10 and 10.5 rad/s, peaks 1 and 1. The frequency ratio is 10/10.5. The correlation is about 0.807. CQC is about 1.901, against SRSS = sqrt(2) which is about 1.414. The absolute sum is 2. CQC sits between SRSS and the absolute sum for this positive pair.",
            "The laboratory varies the frequency ratio. At a ratio of 1, CQC equals 2 for these unit peaks.",
        ],
        "worked": [
            "Separated classroom frequencies from Lesson 09 are not close: 19.5 against 51.2 rad/s. Rho is small. SRSS and CQC nearly agree. The close pair 10 and 10.5 rad/s is the example that shows why the distinction exists. Use the pair that matches the structure in front of you, not the pair that makes the method look necessary.",
        ],
        "python": [
            "<a href=\"../exercises/combine.py\">combine.py</a> prints SRSS for 0.012 and 0.004, and CQC for the close pair.",
        ],
        "lab_name": "Open the SRSS and CQC laboratory",
        "practice": [
            "Compute SRSS of 0.012 and 0.004 by hand.",
            "Evaluate rho at beta = 1 and state the CQC result for two peaks of 1.",
            "Write a sentence that refuses to SRSS two storeys of one nonlinear history.",
        ],
        "checks": numeric("What is the SRSS of modal peaks 0.012 m and 0.004 m, in metres?", "srss_m", "1e-6", "5")
        + choice(
            "CQC is the appropriate extra care when",
            "close",
            [
                ("close", "Correlation grows as the frequencies approach each other.", "Modes are closely spaced and their peaks may occur together."),
                ("nonlinear", "Nonlinear histories are already simultaneous.", "You need to combine storey drifts from one nonlinear time history."),
                ("static", "Statics keeps signs and equilibrium.", "The analysis was linear static."),
            ],
        ),
        "mistakes": [
            "Adding signed modal maxima and calling the sum SRSS.",
            "Using CQC on a pair of nonlinear response histories.",
            "Inserting a correlation formula whose damping assumption does not match the modal damping you used.",
        ],
        "research": [
            "A CQC discrepancy model in the diaphragm repository is a research statement about modal combination error. The two-number example on this page is not that model and does not rerun the repository.",
        ],
        "summary": [
            "SRSS combines uncorrelated peaks. CQC raises the combination when modes are close. Neither rule is a post-processor for nonlinear time history.",
        ],
        "next": "Lesson 12 builds a damping matrix that tries to hit a chosen zeta at two frequencies, and shows where that attempt fails.",
    },
    {
        "stand": "Rayleigh damping builds a matrix from mass and stiffness so that two chosen frequencies have a chosen damping ratio. Other frequencies, and a changed stiffness, do not inherit that ratio for free.",
        "objectives": [
            "Derive the two-frequency Rayleigh coefficients.",
            "Plot the damping ratio between and beyond the anchor frequencies.",
            "Explain why a nominal 5 percent input is not 5 percent in every mode or every yielded state.",
        ],
        "previous": [
            "Lesson 03 defined zeta. Lesson 09 gave two frequencies. A damping matrix C is the missing object in the multi-degree equation.",
        ],
        "intuition": [
            "You can mix a damper that is stronger at high speed of the whole mass with a damper that is stronger when the spring force is large. The first grows with frequency in one way, the second in another. Two mixes can be set to pass through two points you care about. The curve between those points is then no longer yours to choose freely.",
        ],
        "technical": "".join([
            p("Rayleigh damping is C = alpha_M M + beta_K K. For a mode with circular frequency omega, the damping ratio is"),
            eq("zeta(omega) = alpha_M / (2 omega) + beta_K omega / 2"),
            p("Ask for the same zeta at two frequencies omega_i and omega_j. Solving the two equations gives"),
            eq("alpha_M = 2 zeta omega_i omega_j / (omega_i + omega_j)"),
            eq("beta_K = 2 zeta / (omega_i + omega_j)"),
            p("At the two anchors, zeta(omega) returns the value you set. At the geometric mean the value is lower for this classical curve. Above the higher anchor, stiffness-proportional damping keeps rising. Below the lower anchor, mass-proportional damping rises as frequency falls."),
            p("If the stiffness used in C is the initial stiffness, a yielded element does not reduce the stiffness-proportional damper. If C uses the committed or tangent stiffness, the damper changes when the stiffness changes, and the energy in the damper is no longer the viscous model you calibrated on the elastic modes. None of these choices is '5 percent everywhere'."),
        ]),
        "engineering": [
            "Anchors are the two shear frequencies, both set to zeta = 0.05. The coefficients are alpha_M = 2 zeta omega_1 omega_2 / (omega_1 + omega_2) and beta_K = 2 zeta / (omega_1 + omega_2). At both anchors the ratio returns 0.05. At the geometric mean the ratio is about 0.0447, a gap of about 0.0053. That gap is the numerical reason a single 5 percent input is not a property of every frequency.",
            "OpenSees stores Rayleigh as rayleigh(alphaM, betaK, betaKinit, betaKcomm). For a linear elastic element the three stiffness forms coincide. The argument order still matters. Lesson 15 does not turn this into a claim about a yielded wall.",
        ],
        "worked": [
            "Suppose the anchors were 10 and 40 rad/s at zeta = 0.05. alpha_M = 2 * 0.05 * 400 / 50 = 0.8 s^-1. beta_K = 0.1 / 50 = 0.002 s. At 10 rad/s, alpha/(2 omega) = 0.04 and beta omega / 2 = 0.01, and the sum is 0.05. At 20 rad/s the two contributions are 0.02 and 0.02, and the sum is 0.04. The middle is quieter than the anchors.",
        ],
        "python": [
            "<a href=\"../exercises/rayleigh.py\">rayleigh.py</a> prints alpha, beta, the anchor ratios, and the ratio at the geometric mean.",
        ],
        "lab_name": "Open the Rayleigh laboratory",
        "practice": [
            "Compute alpha and beta for the two shear frequencies at zeta = 0.05.",
            "Evaluate zeta at the geometric mean and compare it with 0.05.",
            "Say what happens to beta_K K if K is replaced by a tangent stiffness after yield.",
        ],
        "checks": numeric("What damping ratio does Rayleigh damping return at the first anchor frequency?", "rayleigh_zeta_1", "1e-6", "3")
        + choice(
            "A solver input of 5 percent Rayleigh damping, anchored at two elastic frequencies, proves that",
            "anchors",
            [
                ("anchors", "Only the two calibrated frequencies are guaranteed.", "Those two elastic frequencies sit at 5 percent. Other frequencies and a yielded stiffness are a further question."),
                ("all", "The curve between the anchors dips.", "Every mode, elastic or yielded, is at 5 percent."),
                ("energy", "Viscous Rayleigh energy is not the hysteretic loop.", "The hysteretic energy equals 5 percent of critical viscous damping."),
            ],
        ),
        "mistakes": [
            "Reporting a single zeta after yield because the elastic input said 0.05.",
            "Swapping alpha and beta, which carry different units.",
            "Using initial-stiffness damping and calling it energy-equivalent to the hysteresis.",
        ],
        "research": [
            "Nonlinear wall models are sensitive to this choice. The classroom curve is the elastic two-frequency formula. It is not a calibration of the diaphragm study.",
        ],
        "summary": [
            "alpha_M and beta_K are fixed by two frequencies and one zeta. The resulting ratio is correct at the anchors, lower between them for equal zeta, and not a property of a yielded tangent.",
        ],
        "next": "Lesson 13 integrates the equation in time when a closed form is no longer available.",
    },
    {
        "stand": "When the force is an arbitrary list of samples, or the stiffness changes, the differential equation is stepped in time. The step is part of the model.",
        "objectives": [
            "State why a closed form is not the general tool.",
            "Derive the average-acceleration Newmark step, with gamma = 1/2 and beta = 1/4.",
            "Separate linear stability from nonlinear convergence, and name the central-difference limit.",
        ],
        "previous": [
            "Lesson 04 gave a closed form for a harmonic force. Lesson 05 gave a ground acceleration that is usually a list. Course 03 stepped a first-order equation. Newmark steps the second-order structural equation.",
        ],
        "intuition": [
            "A closed form needs a force the mathematician can integrate. A recorded acceleration is a column of numbers. The integrator walks from one sample to the next, using the equation of motion as the rule for the step.",
            "A step that is too long can be stable and still wrong, or unstable and obviously wrong. Those are different failures. An unstable explicit step grows without bound. An implicit step can stay bounded while missing a yield event that sat between the samples.",
        ],
        "technical": "".join([
            p("Newmark's updates over a step dt relate the end values to the start values:"),
            eq("u_1 = u_0 + dt v_0 + dt^2 ((1/2 - beta) a_0 + beta a_1)"),
            eq("v_1 = v_0 + dt ((1 - gamma) a_0 + gamma a_1)"),
            p("The average-acceleration member of the family uses gamma = 1/2 and beta = 1/4. The acceleration is assumed constant at the average of the two ends. For a linear spring the end acceleration is eliminated with the equation of motion, which produces a positive denominator m + c gamma dt + k beta dt^2. The educational code predicts the part that does not depend on a_1, then solves for a_1, then corrects u and v."),
            p("For a linear system, gamma = 1/2 and beta = 1/4 is unconditionally stable: the numerical solution stays bounded for any dt, although accuracy still depends on dt. That sentence is about linear problems. A nonlinear step can fail to converge. Stability of the linearisation is not a certificate that the Newton loop succeeded."),
            p("Undamped central difference is explicit. Its stability limit on this oscillator is dt < 2/omega_n. A step below the limit keeps the free-vibration peak near 0.01 m. A step above the limit grows. Average acceleration at a large step stays bounded and becomes inaccurate. Report which claim you are making."),
        ]),
        "engineering": [
            "Constant force 1000 N, rest initial conditions, no damping. The exact displacement is (F/k) (1 - cos(omega_n t)). At half a period, cos = -1, so u = 0.002 m. Twenty average-acceleration steps over that half period approach 0.002 m. Four steps are visibly worse. Eighty steps are closer. The errors fall for this smooth force. That fall is not a proof about a nonsmooth yield point.",
            "The laboratory draws the numerical curve and the closed form. The readout prints the error. Gamma and beta are fixed at 1/2 and 1/4.",
        ],
        "worked": [
            "omega_n is about 31.623 rad/s, so 2/omega_n is about 0.0632 s. A central-difference step of T_n/40 is below that limit. A step of 1.5 times 2/omega_n is above it and the peak leaves the physical range. Do not average those two runs into one displacement.",
        ],
        "python": [
            "<a href=\"../exercises/newmark.py\">newmark.py</a> prints the exact half-period displacement, the 20-step Newmark result, and the central-difference limit.",
        ],
        "lab_name": "Open the Newmark laboratory",
        "practice": [
            "Evaluate (F/k) (1 - cos(omega T/2)) by hand.",
            "State gamma and beta for average acceleration.",
            "Give the central-difference stability limit in terms of omega_n, and say which problems it covers.",
        ],
        "checks": numeric("What is the exact displacement at half a period under the constant 1000 N force, in metres?", "exact_half_m", "1e-9", "4")
        + choice(
            "Unconditional stability of average acceleration means",
            "linear",
            [
                ("linear", "The classical proof is for linear systems.", "A linear problem stays bounded at any time step. Accuracy, and a nonlinear convergence test, are separate."),
                ("always", "A failed equilibrium iteration is still a failure.", "Every nonlinear analysis converges for any time step."),
                ("explicit", "Central difference is the explicit method with a limit.", "The central-difference step may be arbitrarily large."),
            ],
        ),
        "mistakes": [
            "Quoting linear unconditional stability as a nonlinear convergence proof.",
            "Hiding an unstable explicit run by clipping the plot.",
            "Comparing Newmark and a closed form that used a different force or a different damping.",
        ],
        "research": [
            "The response-history scripts in the research repositories use integrators of this family. A classroom step of a linear oscillator is not those analyses. A failed step there must stay failed.",
        ],
        "summary": [
            "Average acceleration uses gamma = 1/2 and beta = 1/4. On a linear oscillator it is unconditionally stable and still has a time-step error. Central difference needs dt < 2/omega_n. Nonlinear convergence is a further test.",
        ],
        "next": "Lesson 14 lets the spring yield, so the restoring force is no longer k u.",
    },
    {
        "stand": "A yielded spring unloads on a different path from the one it followed while loading. The gap between those paths is dissipated energy. The peak force is limited.",
        "objectives": [
            "Describe a bilinear and an elastic-perfectly plastic hysteresis loop.",
            "Compute a residual displacement after unload to zero force.",
            "Explain why a nonlinear time history is not a sequence of unrelated linear static solves, and refuse a demand the spring cannot carry.",
        ],
        "previous": [
            "Lesson 01 used a linear spring. Course 08 introduced a bilinear uniaxial probe. The model here is that kind of spring, not a NiTi return map and not an OpenSees SelfCentering material.",
        ],
        "intuition": [
            "Bend a paperclip. It springs back only part of the way. The distance it does not recover is the residual deformation. The force you felt on the way out and the force you felt on the way back were not the same at the same displacement. That loop is hysteresis.",
            "If the clip has a maximum force it will transmit, asking it for a larger static force has no equilibrium. Inventing a displacement for that force hides the failure.",
        ],
        "technical": "".join([
            p("An elastic-perfectly plastic spring has stiffness k until the force reaches plus or minus Fy, and then the force stays at that yield value while plastic displacement grows. Unloading follows the elastic slope k. From a peak displacement u_peak beyond yield, the force at the peak is Fy, and the displacement at which the force returns to zero is"),
            eq("u_residual = u_peak - Fy / k"),
            p("For kinematic hardening with ratio alpha, the post-yield slope is alpha k. The force can rise beyond Fy. The classroom hardening ratio 0.02, taken to 0.02 m, reaches 5300 N. That number comes from the return map in the educational code, the same bilinear idea as Course 08. It is not a NiTi model."),
            p("A dynamic step with yielding updates the tangent stiffness, or an equivalent internal force, and then requires equilibrium at the end of the step. If a Newton iteration cannot drive the residual below the tolerance, the step has not converged. Replacing the structure by a fresh linear spring with the original k, unrelated to the plastic strain, throws away the state. A nonlinear history is a path. The state at step n is the initial condition of step n+1."),
        ]),
        "engineering": [
            "Fy = 5000 N and k = 1e6 N/m, so the yield displacement is 0.005 m. From a peak of 0.02 m the residual at zero force is 0.015 m.",
            "A static demand of 8000 N on the elastic-perfectly plastic spring exceeds Fy. The unbalanced force is 3000 N. The educational check returns no displacement. It does not substitute Fy/k or the last trial.",
            "The laboratory draws the loop for an imposed displacement. Imposing the displacement is a constitutive test. It is not the same as a dynamic analysis in which the displacement is unknown.",
        ],
        "worked": [
            "Load from 0 to 0.02 m. The spring yields at 0.005 m and the force stays at 5000 N if alpha = 0. Unload parallel to the original slope: force falls by k times the recovered displacement. Zero force arrives after 0.005 m of recovery, at 0.015 m. A later reload follows that elastic line until the yield surface is reached again.",
        ],
        "python": [
            "<a href=\"../exercises/hysteresis.py\">hysteresis.py</a> prints the residual displacement, the hardened peak force, and the refused 8000 N case with a missing displacement.",
        ],
        "lab_name": "Open the hysteresis laboratory",
        "practice": [
            "Compute the residual from 0.02 m, Fy = 5000 N, and k = 1e6 N/m.",
            "Explain the 3000 N residual and why the displacement cell is empty.",
            "Say what a tangent stiffness is for, and what a failed iteration must not be replaced with.",
        ],
        "checks": numeric("What residual displacement, in metres, remains after unload from 0.02 m to zero force?", "residual_plastic_m", "1e-9", "4")
        + choice(
            "The elastic-perfectly plastic spring is asked to hold 8000 N. What is an honest result?",
            "refuse",
            [
                ("refuse", "No displacement equilibrates a force above Fy.", "Refuse the step. The unbalanced force is 3000 N. Do not invent a displacement."),
                ("yielddisp", "Fy/k is the onset of yield, not an equilibrium under 8000 N.", "Report the yield displacement 0.005 m as if it balanced 8000 N."),
                ("niti", "This spring is not that model.", "Switch silently to the NiTi return map."),
            ],
        ),
        "mistakes": [
            "Closing a hysteresis plot and calling the area a viscous damping ratio of 5 percent.",
            "Resetting the spring to elastic at every time step.",
            "Substituting a displacement when the residual force is still 3000 N.",
        ],
        "research": [
            "Project G studies a one-dimensional NiTi model with its own return map and its own thermodynamic statement. The diagrid fuse is an OpenSees SelfCentering material. Neither one is this bilinear spring. <a href=\"../applications.html\">applications.html</a> keeps them apart.",
        ],
        "summary": [
            "Yield limits the force, unloading is elastic, and the unrecovered displacement is residual. Equilibrium can fail. A nonlinear history carries its plastic state from step to step.",
        ],
        "next": "Lesson 15 builds the linear oscillator in OpenSeesPy and compares it with the educational integrator on the same data.",
    },
    {
        "stand": "OpenSeesPy can represent the classroom oscillator. The comparison is fair only when mass, stiffness, damping, load, time step, and initial conditions match.",
        "objectives": [
            "Build a one-degree model with a node, a restraint, a mass, and a uniaxial elastic material.",
            "Select Newmark average acceleration and a uniform ground excitation when that is the problem.",
            "Compare the solver with the educational integrator and explain a discrepancy instead of hiding it.",
        ],
        "previous": [
            "Course 08 built an OpenSees truss and called eigen with -fullGenLapack because one mode made the default solver refuse. Lesson 13 is the Newmark step you are asking OpenSees to take. This lesson does not repeat the Course 08 element catalogue.",
        ],
        "intuition": [
            "The program does not know that you mean a mass on a spring until the input says so. A truss of length 1 m, area 1 m squared, and modulus equal to k has EA/L = k. A mass at the free node is m. Fixed at the other end, that truss is the scalar spring.",
            "If the import fails, the honest output is that the library is absent. A hand calculation can still stand. It must be labelled as the hand calculation.",
        ],
        "technical": "".join([
            p("The educational script builds a 1D model, two nodes, a fixed support, an elastic uniaxial material of stiffness k, a truss, and a lumped mass. The eigenvalue request is eigen -fullGenLapack with one mode. The square root of the returned eigenvalue is omega. The period is 2 pi / omega."),
            p("The transient check applies a constant force of 1000 N, uses Newmark with gamma = 1/2 and beta = 1/4, and takes 20 steps over half of the analytical period. The exact end displacement is 0.002 m. A nonzero analysis status is a failure. The script raises and does not invent a displacement."),
            p("A uniform excitation pattern, used when the input is a ground acceleration, applies the same acceleration to the supported direction. The mass then supplies the -m a_g term inside the solver. Putting the accelerogram on as a load without the mass factor double-counts or drops the Lesson 05 coefficient."),
        ]),
        "engineering": [
            "The browser laboratory does not run OpenSeesPy. It prints the analytical period and points at python/solvers/opensees_models.py. Run that module's functions where the package imports.",
            "Agreement on this truss verifies the linear oscillator idealisation. It does not verify a fibre section, a contact element, or a recorded ground motion. Damping, if added, must use the same c as the educational damper before the decays are compared.",
        ],
        "worked": [
            "k = 1e6 N/m, m = 1000 kg. The truss period should match 2 pi / sqrt(1000), about 0.1987 s, within a tight relative tolerance. The 20-step constant-force displacement should sit near 0.002 m. If it matches the educational Newmark result and both differ slightly from 0.002 m, the shared error is the time step, not a disagreement between programs.",
        ],
        "python": [
            "<a href=\"../python/solvers/opensees_models.py\">opensees_models.py</a> defines sdof_frequency and sdof_step. <a href=\"../project/run_project.py\">run_project.py</a> calls them when the import succeeds and says so when it does not.",
        ],
        "lab_name": "Open the OpenSeesPy SDOF laboratory",
        "practice": [
            "Write EA/L for the truss and show that it equals k.",
            "State the eigen flag and why one mode needs it.",
            "List the data that must match before you call two displacements a comparison.",
        ],
        "checks": numeric("What exact half-period displacement, in metres, is the OpenSees constant-force check aiming at?", "exact_half_m", "1e-9", "4")
        + choice(
            "OpenSeesPy is not installed. What do you report?",
            "absent",
            [
                ("absent", "Absence is a fact. The analytical 0.002 m can be labelled as analytical.", "The library did not run. No solver displacement is invented."),
                ("copy", "Copying the hand value into the solver column hides the missing run.", "Print 0.002 m in the OpenSees column anyway."),
                ("fail", "A missing import is not a failed equilibrium iteration.", "Report a convergence failure and a residual of zero."),
            ],
        ),
        "mistakes": [
            "Comparing a damped OpenSees run with an undamped closed form.",
            "Using the default eigensolver, watching it refuse one mode, and replacing the frequency by hand.",
            "Calling a truss match a validation of a building model.",
        ],
        "research": [
            "The diagrid and diaphragm repositories import OpenSeesPy for frames that this truss does not represent. Classroom agreement is code verification of a shared idealisation. It is not those studies.",
        ],
        "summary": [
            "A unit-length truss with modulus k and a lumped mass is the classroom oscillator. Newmark and the eigen solver are comparable with the educational code on that idealisation only. A missing library stays missing.",
        ],
        "next": "Lesson 16 adds a second storey and keeps the shear idealisation separate from a frame with joint rotation.",
    },
    {
        "stand": "A two-storey OpenSees model can be the shear building, or it can be a frame with joint rotation. Those are different structures. Only the first is required to match Lesson 09.",
        "objectives": [
            "Build the shear building as two trusses and two lumped masses.",
            "Extract periods and shapes, and compare them with the closed form.",
            "State what a beam-column frame with free joint rotation adds, and refuse to force it onto the shear frequencies.",
        ],
        "previous": [
            "Lessons 08 and 09 are the shear matrices. Lesson 15 is the OpenSees truss pattern. Course 07 is the beam element that appears if you choose a frame instead.",
        ],
        "intuition": [
            "Stack two of the Lesson 15 trusses. The middle node and the top node carry the masses. The base is fixed. Lateral motion of those nodes is the shear building, because a 1D truss has no joint rotation to offer.",
            "A 2D frame has columns that bend and joints that rotate unless you constrain the rotation. Its period is a property of E, I, the heights, and the spans. It will not equal sqrt(k/m) unless you chose the sections so that it does, and even then the kinematics must match.",
        ],
        "technical": "".join([
            p("The shear script uses two truss elements, storey stiffness as EA/L, and masses at the free nodes. It asks for two eigenvalues with -fullGenLapack and sorts the square roots. Those square roots are the check against Lesson 09."),
            p("The frame script is a different function. It uses elasticBeamColumn, a linear geometric transformation, storey height 3 m, span 4 m, and lumped mass in the horizontal direction only. Joint rotation is free. Its periods are reported as frame periods. They are not asserted against the shear formula."),
            p("Modal participation inside OpenSees, if you request it, uses that program's normalisation. Compare a shape only after you account for sign and scale. A roof component of -1.618 and a roof component of +1.618 can be the same mode."),
        ]),
        "engineering": [
            "Match the shear frequencies to about 19.544 and 51.167 rad/s. A relative gap beyond the test tolerance means the mass, the stiffness, the restraints, or the element formula changed.",
            "Do not tune the beam inertia until the frame frequency equals the shear frequency and then call the models the same. Write down which idealisation you solved.",
        ],
        "worked": [
            "Hand stiffness remains [[2k, -k], [-k, k]] with k = 1e6 N/m. The OpenSees truss stack is that matrix. The static forces of Lesson 08 remain the static check if you run a static pattern on the same mesh.",
        ],
        "python": [
            "<a href=\"../exercises/modes.py\">modes.py</a> is the independent shear solution. The OpenSees shear function is shear_frequencies_opensees in <a href=\"../python/solvers/opensees_models.py\">opensees_models.py</a>. frame_period is the other idealisation.",
        ],
        "lab_name": "Open the mode-shape laboratory",
        "practice": [
            "Sketch the truss stack and mark the lumped masses.",
            "Explain why a free joint rotation changes the eigenproblem.",
            "Say how you would compare two mode shapes that point in opposite directions.",
        ],
        "checks": numeric("What is the second shear-building circular frequency, in rad/s?", "omega_2_rad_s", "1e-3", "4")
        + choice(
            "The elasticBeamColumn frame period differs from the shear formula. What should you do?",
            "separate",
            [
                ("separate", "Joint rotation was not in the shear derivation.", "Report it as a different idealisation."),
                ("force", "Forcing the numbers together hides the kinematics.", "Scale E or I until the printed periods match, and treat that as a verification."),
                ("bug", "A different model is not automatically a defect.", "File a solver bug because the numbers differ."),
            ],
        ),
        "mistakes": [
            "Publishing a frame period under the heading of the shear closed form.",
            "Forgetting the rotational restraint and then blaming the mass.",
            "Reading an unnormalised eigenvector component as a displacement in metres.",
        ],
        "research": [
            "Research frames include diaphragms, walls, and geometric nonlinearity. The two-truss stack is the teaching check. It is not a model of those buildings.",
        ],
        "summary": [
            "Two trusses recover the shear modes. A beam-column frame with joint rotation is a different eigenproblem. Compare like with like, and keep the sign of a mode free.",
        ],
        "next": "Lesson 17 runs a ground acceleration through a small model and separates a finished analysis from a credible one.",
    },
    {
        "stand": "A response-history analysis finishes when the integrator completes every step inside the equilibrium tolerance. Credibility is a further argument about the model, the motion, and the checks.",
        "objectives": [
            "Assemble units, scale, gravity if the model needs it, mass, damping, and an integrator.",
            "Extract displacement, acceleration, base shear, and drift, and read the solver status.",
            "Refuse to call one finished run a design-code check or a validated assessment.",
        ],
        "previous": [
            "Lessons 05, 07, 13, and 15. Course 08 ran a teaching pulse and said it was not a record. The same sentence applies, with a spectrum and a shear building now available.",
        ],
        "intuition": [
            "A green exit code means the discrete equations you typed were solved to the tolerance you typed. It does not mean the building was modelled, the motion was the right motion, or a code clause was satisfied.",
            "Drift is a relative displacement divided by a storey height. Without a height you have a displacement. Without a code clause and a limit you have a number, not a pass.",
        ],
        "technical": "".join([
            p("The input is a ground acceleration in the unit the mass and stiffness expect. The relative equation supplies the load. Initial conditions for a linear oscillator at rest are zero displacement and zero velocity. A model with gravity-sensitive geometry or with materials that yield under self-weight needs a static gravity case first. The classroom linear truss does not."),
            p("Time integration uses a stated method, a stated dt, and a stated convergence test. If analyze returns nonzero, stop. Record the step and the residual. Do not fill the history with the last accepted displacement and call the run complete."),
            p("Base shear in the shear building is the force in the lowest spring, k times the first-floor relative displacement when that spring is elastic. Drift needs a height you declare. Acceleration output may be relative or absolute. Name which node and which frame."),
        ]),
        "engineering": [
            "The introductory history in this course uses either the half-sine debug pulse or the synthetic modulated series. They are labelled. Neither one is a code spectrum and neither one is a recorded event.",
            "Time-step sensitivity belongs in the report: repeat a linear run at a shorter step and show the peak you care about. Lesson 13 already showed the constant-force error falling from 4 to 80 steps. A ground-motion run deserves the same habit.",
            "This course does not claim compliance with a seismic design code. No behaviour factor, no importance class, and no code spectrum is evaluated.",
        ],
        "worked": [
            "Constant-force benchmark first: 20 steps, exact target 0.002 m. Then the half-sine, reported as a pulse. Then, if you use the synthetic file, cite the checksum and the unit. A peak displacement from the synthetic file is a teaching output. It is not an interstorey drift of a building until a height and a model of that building exist.",
        ],
        "python": [
            "<a href=\"../project/run_project.py\">run_project.py</a> runs the small checks, prints a refused plastic case without a displacement, and runs OpenSees only when it imports.",
        ],
        "lab_name": "Open the time-step laboratory",
        "practice": [
            "List the five items that must share units before analyze is called.",
            "Define base shear for the elastic shear building.",
            "Write the sentence you will use when the analysis status is nonzero.",
        ],
        "checks": numeric("What is the exact constant-force displacement at half a period, in metres?", "exact_half_m", "1e-9", "4")
        + choice(
            "The transient analysis returns status 0 on the synthetic series. What has been shown?",
            "solved",
            [
                ("solved", "Status 0 is about the discrete equations.", "Those equations were solved to the tolerance. It is not a code check and not a validation."),
                ("code", "No clause was opened.", "The building satisfies the seismic code."),
                ("record", "The series has no event.", "The result is the building's response to the recorded earthquake."),
            ],
        ),
        "mistakes": [
            "Reporting a relative acceleration as absolute, or the reverse.",
            "Dividing a roof displacement by a storey height and calling it an interstorey drift.",
            "Treating one successful synthetic run as a seismic assessment.",
        ],
        "research": [
            "The 605-analysis diaphragm matrix is a suite with convergence filtering. One classroom history does not reproduce it and does not replace it.",
        ],
        "summary": [
            "Finish the numerical problem, then argue separately about the model and the motion. Units, status, and time-step checks are part of the result. A code check is not implied.",
        ],
        "next": "Lesson 18 changes one modelling assumption, the diaphragm, and watches the displacements move.",
    },
    {
        "stand": "A rigid diaphragm forces storeys to share one displacement. A flexible diaphragm lets them differ. The easier constraint is not automatically the adequate model.",
        "objectives": [
            "Write the two-spring diaphragm model and the rigid constraint.",
            "Compute the flexible and rigid displacements and compare them.",
            "Keep this example separate from the 605-analysis diaphragm study.",
        ],
        "previous": [
            "Lesson 08 assembled two springs. Course 07 is the idea of a constraint. Project B is named on the Academy homepage. This lesson uses a two-degree teaching model only.",
        ],
        "intuition": [
            "Two frames stand side by side. A floor slab ties them. If the slab is very stiff in its own plane, the frames sway by the same amount and share the load in proportion to their stiffness. If the slab is flexible, the softer frame moves further and the slab stretches.",
            "Making the slab rigid removes an unknown and makes the solve smaller. Removing an unknown that the building does not actually restrain is a modelling error, even when the solver is happier.",
        ],
        "technical": "".join([
            p("Let frame A have stiffness k_a and frame B have stiffness k_b. The diaphragm is a spring k_d between them. Equal forces F act on each frame. Equilibrium is"),
            eq("(k_a + k_d) u_a - k_d u_b = F"),
            eq("-k_d u_a + (k_b + k_d) u_b = F"),
            p("The rigid idealisation sets u_a = u_b = u and replaces the two equations by one: (k_a + k_b) u = 2F, so u = 2F / (k_a + k_b). The diaphragm force is then a constraint force, not k_d times a stretch, because the stretch was forced to zero."),
            p("With k_a = 1e6 N/m, k_b = 2.5e5 N/m, k_d = 5e4 N/m, and F = 1000 N, the flexible solution is u_a = 0.00112 m and u_b = 0.00352 m. The rigid value is 0.0016 m. Uncoupled, with k_d = 0, the frames would move 0.001 m and 0.004 m. The flexible diaphragm pulls those values toward each other and does not reach the rigid value."),
        ]),
        "engineering": [
            "A continuum shell diaphragm and a rigid-link constraint are different discretisations of this same decision. The two-spring model only shows that the decision moves the displacements: 1.12 mm and 3.52 mm against 1.60 mm.",
            "Load sharing changes with the assumption. In the rigid case the stiffer frame takes more of the total 2000 N. In the flexible case the diaphragm spring transmits k_d (u_b - u_a). Report that force if the slab is what you care about.",
            "This page does not rerun the diaphragm repository and does not claim its wall-frame periods, its ground-motion suite, or its reduced-order errors.",
        ],
        "worked": [
            "Determinant of the flexible matrix: (1.05e6)(3.0e5) - (5e4)^2 = 3.125e11. The Cramer numerators give u_a = 3.5e8 / 3.125e11 = 0.00112 m and u_b = 1.1e9 / 3.125e11 = 0.00352 m. Rigid: 2000 / 1.25e6 = 0.0016 m.",
        ],
        "python": [
            "<a href=\"../exercises/diaphragm.py\">diaphragm.py</a> prints the flexible pair and the rigid value. The OpenSees static twin uses three trusses and must match these numbers when the package imports. A nonzero static status is not replaced.",
        ],
        "lab_name": "Open the diaphragm laboratory",
        "practice": [
            "Recompute u_a and u_b from the determinant.",
            "Recompute the rigid displacement.",
            "Explain a response quantity that changes if you switch idealisation, other than the two displacements themselves.",
        ],
        "checks": numeric("What is the rigid-diaphragm displacement, in metres?", "diaphragm_rigid_m", "1e-9", "4")
        + choice(
            "At k_d = 5e4 N/m, frame B moves 3.52 mm while the rigid model says 1.60 mm. What follows?",
            "assumption",
            [
                ("assumption", "The constraint changed the answer by more than a millimetre.", "The idealisation is part of the result. Easier is not the same as adequate."),
                ("campaign", "The teaching springs are not that matrix.", "This is the 605-analysis diaphragm study."),
                ("either", "The numbers differ, so they are not interchangeable.", "Either number may be reported as the building's drift."),
            ],
        ),
        "mistakes": [
            "Using an earlier algebra error, 1.28 mm and 3.68 mm, after the solve has given 1.12 mm and 3.52 mm.",
            "Increasing k_d and calling the model rigid without writing the constraint.",
            "Claiming the research campaign's conclusions from these two springs.",
        ],
        "research": [
            "Project B compares continuum diaphragms, wall-frame models, and reduced-order ideals under many records. Classroom numbers here are a two-spring equilibrium. <a href=\"../applications.html\">applications.html</a> states the boundary.",
        ],
        "summary": [
            "Flexible displacements are 1.12 mm and 3.52 mm. The rigid displacement is 1.60 mm. The gap is the modelling assumption. A smaller algebraic problem is not automatically a sufficient physical model.",
        ],
        "next": "Lesson 19 asks what one analysis, a suite, and a validation each allow you to say.",
    },
    {
        "stand": "One finished nonlinear run is a single sample of a model. A suite is many motions. A validation needs evidence that is not the same data used to tune the model.",
        "objectives": [
            "Define peak drift, residual drift, interstorey drift, base shear, and a hysteresis loop as reported quantities.",
            "Separate record-to-record variability, model-form uncertainty, and numerical uncertainty.",
            "State what this course has verified and what it has not validated.",
        ],
        "previous": [
            "Lessons 14, 17, and 18. Course 08 separated a residual check from a physical test. The vocabulary here is the seismic one.",
        ],
        "intuition": [
            "Two ground motions with the same peak acceleration can push a yielding oscillator to different residual displacements. The difference is not a bug. It is the motion. A third difference appears if you change the hysteresis rule. A fourth appears if the time step skips the yield.",
            "Averaging one run is not a statistic. A statistic needs a set you can describe, including the runs that failed to converge. Dropping the failures quietly biases the set.",
        ],
        "technical": "".join([
            p("Peak drift is the largest absolute relative displacement in a storey, divided by the storey height you declare. Residual drift is the value left when the motion and the transient have ended, divided by that height. Interstorey drift uses the difference of neighbouring floors, not the roof displacement alone. Base shear is the total horizontal reaction."),
            p("Record-to-record variability is the spread across a stated suite. Model-form uncertainty is the spread across idealisations, such as rigid against flexible diaphragms, or a shear building against a frame. Numerical uncertainty is the change when dt, the solver tolerance, or the damping anchors change. A convergence-conditioned dataset must say which runs were excluded and why."),
            p("Verification asks whether the equations you wrote were solved correctly. The analytical checks in this course are that kind of evidence. Validation asks whether those equations are the right description of a physical structure. This course has no experiment. Agreement between JavaScript and Python on the same formulae is not validation. Agreement between OpenSees and the educational code on the same truss is code verification of that idealisation."),
        ]),
        "engineering": [
            "Do not present the synthetic modulated series as a suite. Do not present the half-sine as a recorded earthquake. Do not present the 0.015 m residual of the imposed bilinear cycle as a measured residual drift.",
            "A statistically defensible investigation states the suite, the model class, the failed runs, and the response measure before looking at the spread. This course stops at the tools those sentences need. It does not perform that investigation.",
        ],
        "worked": [
            "Imposed elastic-perfectly plastic peak 0.02 m, residual displacement 0.015 m. If a storey height of 3 m were declared, the residual drift would be 0.015/3 = 0.005. This course does not make that declaration for the oscillator, because the oscillator has no storey. The arithmetic is only a warning that a displacement is not yet a drift.",
        ],
        "python": [
            "<a href=\"../solutions/hand_checks.py\">hand_checks.py</a> collects the analytical checks in one place. It does not launch a ground-motion suite.",
        ],
        "lab_name": "Open the signal inspector",
        "practice": [
            "Define residual drift and name the height it needs.",
            "Classify the diaphragm gap of Lesson 18 as model-form uncertainty.",
            "Say why the JavaScript and Python snapshots are not a validation.",
        ],
        "checks": numeric("What residual displacement, in metres, does the elastic-perfectly plastic unload leave?", "residual_plastic_m", "1e-9", "4")
        + choice(
            "JavaScript and Python print the same roof displacement for the shear building. This shows",
            "verify",
            [
                ("verify", "Both implemented the same equations.", "The shared equations were solved consistently. It does not validate a building."),
                ("suite", "One static solution is not a suite.", "Record-to-record variability has been estimated."),
                ("experiment", "No specimen was tested.", "The model is experimentally validated."),
            ],
        ),
        "mistakes": [
            "Dropping nonconverged runs and reporting the mean of the rest without saying so.",
            "Calibrating a damper on a motion and then calling that motion an independent validation.",
            "Using one record's peak drift as a design capacity.",
        ],
        "research": [
            "The diaphragm suite and the diagrid search are research projects with their own ground motions and their own limits. This lesson does not enlarge them. Read <a href=\"../applications.html\">applications.html</a> before citing them.",
        ],
        "summary": [
            "Name the response, the suite, the model form, and the numerical test. Verification of a formula is not validation of a structure. One run is not a suite, and a suite that hides its failures is not the suite you think it is.",
        ],
        "next": "Lesson 20 asks you to carry one small nonlinear study from the equation to a defence, without launching a campaign.",
    },
    {
        "stand": "The project is one oscillator, one shear check, one OpenSees comparison when the library exists, and one modelling choice. It is small enough to finish, and it is not a seismic assessment.",
        "objectives": [
            "Document the system, the equation, the data, and the hand checks.",
            "Compare an educational integrator with OpenSees on the same linear problem, and show a time-step check.",
            "Refuse a demand the plastic spring cannot carry, and defend the limits in writing.",
        ],
        "previous": [
            "Lessons 00 to 19. The project reuses their checks. It does not add a multi-record nonlinear campaign.",
        ],
        "intuition": [
            "A short study that you can explain is worth more than a long run you cannot. The reader should be able to repeat the number from the repository without asking you which file was the real one.",
        ],
        "technical": "".join([
            p("Define the oscillator: m = 1000 kg, k = 1e6 N/m, zeta = 0.05 when damping is on, and the sign convention of Lesson 01. Write the free, harmonic, and base-excited equations. Compute omega_n, the resonant amplitude 0.01 m, and the half-period constant-force displacement 0.002 m by hand."),
            p("Build the same oscillator in the educational Newmark function and, if OpenSeesPy imports, in the unit truss. Use the same dt. If the import fails, write that sentence and keep the analytical column. Do not paste the analytical number into a solver column."),
            p("Run the plastic check at 8000 N. The report must show status refused, unbalanced force 3000 N, and no displacement. A second, successful elastic static check can sit beside it. Both are results."),
            p("Use the half-sine pulse only as a debug excitation and the modulated CSV only with its provenance. Do not call either a recorded earthquake. Optionally change k_d in the diaphragm example and show 1.12 mm and 3.52 mm against 1.60 mm. That is the modelling-assumption paragraph."),
        ]),
        "engineering": [
            "Time-step sensitivity: report the constant-force error at 4, 20, and 80 steps. The error should fall. Say that this force is smooth and linear, so the fall does not certify a yielding run.",
            "The written report is short: system, equation, data, hand check, program check, one sensitivity, one assumption, and the limits. The oral defence uses <a href=\"../questions.html\">questions.html</a>.",
            "No design-code clause is in scope. No experimental validation is claimed. No suite is launched by default.",
        ],
        "worked": [
            "A complete numerical spine is: energy at release 50 J, half-period free displacement -0.01 m, resonant amplitude 0.01 m, static floors 2 mm and 3 mm, rigid diaphragm 1.60 mm, flexible 1.12 mm and 3.52 mm, plastic residual 0.015 m, plastic refusal 3000 N with no displacement. Each of those numbers has a test. The report cites the test, not a memory.",
        ],
        "python": [
            "Start with <a href=\"../exercises/RUN.md\">RUN.md</a>. The gathering script is <a href=\"../project/run_project.py\">run_project.py</a>. Notebooks in <a href=\"../notebooks/checks.ipynb\">notebooks/checks.ipynb</a> repeat the hand checks. The Academy page does not run Python.",
        ],
        "lab_name": "Open the time-step laboratory",
        "practice": [
            "Write the report headings in the order the lesson lists them.",
            "Include one refused analysis and one accepted analysis.",
            "Prepare a two-minute defence of the diaphragm assumption and of the synthetic motion.",
        ],
        "checks": numeric("What unbalanced force, in newtons, remains when 8000 N is applied to the elastic-perfectly plastic spring?", "plastic_refusal_n", "1e-6", "1")
        + choice(
            "The project OpenSees run matches the educational period. What may the report claim?",
            "ideal",
            [
                ("ideal", "The shared truss was solved consistently.", "The linear oscillator idealisation agrees. It is not a validated seismic assessment."),
                ("assess", "One oscillator is not an assessment.", "The building is seismically adequate."),
                ("spectrum", "No target spectrum was matched.", "The synthetic file is spectrum-compatible because its peak is 1 m/s^2."),
            ],
        ),
        "mistakes": [
            "Launching dozens of nonlinear records because the project said the word seismic.",
            "Filling a failed plastic step with the yield displacement.",
            "Citing Project B or Project F as if this oscillator were that study.",
        ],
        "research": [
            "The defence should be able to point at the diaphragm study, the diagrid study, the NiTi model, and the shell eigenvalue, and say what this project did not do. That map is <a href=\"../applications.html\">applications.html</a>.",
        ],
        "summary": [
            "One documented oscillator, checked by hand, checked in two implementations where both exist, with a visible failure case and a named modelling limit, is the project. A campaign and a code check are out of scope.",
        ],
        "next": "Use the assessment and the oral bank. Then read the research connections before you cite a repository.",
    },
]

