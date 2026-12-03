/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/09-structural-dynamics/js/dynamics.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const values = () => snapshot();

export const problems = [
  pair("00",
    numeric("What is the mechanical energy at release, in joules?", "One half k u squared.", "50 J.", "The damper has not yet acted.", () => values().energy_start_j, 1e-6, 2, "J"),
    choice("A load changes so slowly that acceleration is negligible. Which balance remains?", "Drop the inertia.", "The spring matches the force.", "The mass still sets a period.", "Statics.", "static", [
      opt("static", "k u = F.", "Acceleration was neglected."),
      opt("inertia", "m u_ddot = F.", "That keeps the term you dropped."),
      opt("record", "The base-excitation equation.", "No ground motion was defined."),
    ])),
  pair("01",
    numeric("What is the static displacement under 1000 N, in metres?", "F/k.", "0.001 m.", "This is the static benchmark.", () => values().static_m, 1e-9, 4, "m"),
    choice("Positive u and positive F share a direction. The spring force on the mass is written +k u. What is wrong?", "The spring must restore.", "The sign.", "The unit of k.", "The mass.", "sign", [
      opt("sign", "The restoring force has the wrong sign.", "It must pull toward the origin."),
      opt("unit", "The unit of k is wrong, and the sign is fine.", "The unit can still be newtons per metre."),
      opt("mass", "Enter the weight instead of the mass.", "Mass does not repair the spring sign."),
    ])),
  pair("02",
    numeric("What is the undamped displacement at half a period, in metres?", "The cosine is -1.", "-0.01 m.", "The quarter period is the zero crossing.", () => values().free_half_m, 1e-9, 4, "m"),
    choice("Which quantity is in radians per second?", "Circular frequency.", "omega_n.", "f_n.", "T_n.", "omega", [
      opt("omega", "omega_n = sqrt(k/m).", "Radians per second."),
      opt("hertz", "f_n = 1/T_n.", "That is cycles per second."),
      opt("period", "T_n.", "A period is a time."),
    ])),
  pair("03",
    numeric("What is the underdamped displacement at the first half-cycle, in metres?", "The decaying cosine at omega_d t = pi.", "About -0.008545 m.", "zeta is 0.05.", () => values().free_damped_half_cycle_m, 1e-6, 6, "m"),
    choice("zeta = 1.4. Which regime is that?", "Compare with 1.", "Overdamped.", "Underdamped.", "Resonance.", "over", [
      opt("over", "Overdamped.", "The free motion does not oscillate."),
      opt("under", "Underdamped, with a reduced frequency.", "That needs zeta below 1."),
      opt("resonance", "At resonance.", "Resonance is a forced-vibration statement."),
    ])),
  pair("04",
    numeric("What is the steady resonant amplitude at zeta = 0.05, in metres?", "(F0/k) / (2 zeta).", "0.01 m.", "The static displacement is 0.001 m.", () => values().resonance_amp_m, 1e-8, 4, "m"),
    choice("At frequency ratio 1 and zeta 0.05, what is the steady phase lag behind a cosine force?", "The stiffness and inertia terms cancel.", "pi/2.", "0.", "pi for every ratio.", "halfpi", [
      opt("halfpi", "pi/2 radians.", "Displacement then peaks when the force is zero."),
      opt("zero", "0.", "Zero lag is the static end of the curve."),
      opt("pi", "pi radians for every ratio.", "pi is the high-frequency lag, not every ratio."),
    ])),
  pair("05",
    numeric("For harmonic base acceleration of amplitude 1 m/s^2 at omega_n and zeta 0.05, what is the pseudo-acceleration?", "A / (2 zeta).", "10 m/s^2.", "The true absolute peak is slightly different.", () => values().harmonic_base_psa_m_per_s2, 1e-6, 4, "m/s^2"),
    choice("The right-hand side -m times ground acceleration is which object?", "It comes from absolute acceleration.", "An inertial loading.", "The weight.", "The damper.", "inertial", [
      opt("inertial", "An inertial loading in the relative equation.", "Newton was written on the absolute acceleration."),
      opt("static", "An ordinary static force equal to the weight.", "Weight is not ground acceleration."),
      opt("damper", "The damping force.", "The damper is the c u_dot term."),
    ])),
  pair("06",
    numeric("At the classroom period on the synthetic motion, what is the pseudo-acceleration, in m/s^2?", "omega squared times Sd.", "The spectrum ordinate.", "It is not defined as the absolute peak.", () => values().spectrum_psa_m_per_s2, 1e-4, 4, "m/s^2"),
    choice("Pseudo-acceleration is defined as which quantity?", "Rescale the spectral displacement.", "omega_n squared times Sd.", "The peak absolute acceleration.", "The peak ground acceleration.", "omega2", [
      opt("omega2", "omega_n squared times Sd.", "That is the definition."),
      opt("peak", "The peak absolute acceleration, by definition.", "That peak is a different output."),
      opt("pga", "The peak of the ground acceleration.", "Peak ground acceleration is a property of the record."),
    ])),
  pair("07",
    numeric("What is the target peak of the synthetic series, in m/s^2?", "The file is scaled after the mean is removed.", "1.", "It is not a recorded event.", () => values().pga_m_per_s2, 1e-9, 2, "m/s^2"),
    choice("The modulated CSV peaks at 1 m/s^2. What may you claim?", "Read the provenance.", "The peak was set. It is not a record.", "It matches a design spectrum.", "It is a named earthquake.", "peak", [
      opt("peak", "The peak absolute sample is 1 m/s^2. The series is not a record and not spectrum-compatible.", "Only that peak was set."),
      opt("code", "The motion matches a design spectrum.", "No code spectrum was computed."),
      opt("event", "It is the recording of a named earthquake.", "The provenance says the event is none."),
    ])),
  pair("08",
    numeric("What is the static roof displacement under two 1000 N forces, in metres?", "Solve the two equilibrium equations.", "0.003 m.", "The lower floor is 0.002 m.", () => values().roof_static_m, 1e-9, 4, "m"),
    choice("Why does K have minus k off the diagonal?", "The upper spring sees a difference.", "Relative displacement.", "The masses are coupled.", "It is a sign error.", "relative", [
      opt("relative", "The storey spring sees a relative displacement.", "The force depends on u2 - u1."),
      opt("mass", "The masses are coupled by inertia.", "Mass is diagonal in this idealisation."),
      opt("signbug", "It is a sign error that should be removed.", "The minus sign is required by equilibrium."),
    ])),
  pair("09",
    numeric("What is the first circular frequency of the two-storey shear building, in rad/s?", "(K - omega squared M) phi = 0.", "About 19.54 rad/s.", "The sign of the shape is arbitrary.", () => values().omega_1_rad_s, 1e-4, 4, "rad/s"),
    choice("For two different modes, phi transpose M phi should be", "Orthogonality.", "Zero, apart from roundoff.", "The total mass, always.", "Exactly 1 before normalisation.", "zero", [
      opt("zero", "Zero, apart from roundoff.", "Distinct modes of symmetric K and M are mass-orthogonal."),
      opt("mass", "The total mass, always.", "That product is for one mode and the influence vector."),
      opt("one", "Exactly 1, before any normalisation.", "One is a choice of normalisation."),
    ])),
  pair("10",
    numeric("What is the sum of the two effective modal masses, in kilograms?", "A complete basis accounts for the driven mass.", "2000 kg.", "Truncation would miss part of the sum.", () => values().effective_sum_kg, 1e-6, 2, "kg"),
    choice("Mode 1 alone, for the equal static forces, gives a roof that is", "Look at the gap.", "Slightly different from 0.003 m.", "Exactly 0.003 m.", "About half.", "close", [
      opt("close", "Slightly different from 0.003 m. Both modes recover 0.003 m.", "The gap is about 0.065 mm, and mode 1 is slightly high."),
      opt("exact", "Exactly 0.003 m, so the second mode is zero.", "The second mode is small here, not absent."),
      opt("half", "About half of 0.003 m.", "The first mode carries most of this particular load."),
    ])),
  pair("11",
    numeric("What is the SRSS of modal peaks 0.012 m and 0.004 m, in metres?", "Square, add, and take the square root.", "About 0.012649 m.", "The absolute sum is larger.", () => values().srss_m, 1e-6, 5, "m"),
    choice("CQC is the appropriate extra care when", "Correlation grows as frequencies approach.", "Modes are close.", "A nonlinear history is being added.", "The analysis was static.", "close", [
      opt("close", "Modes are closely spaced and their peaks may occur together.", "Rho approaches 1 as the frequency ratio approaches 1."),
      opt("nonlinear", "You need to combine storey drifts from one nonlinear time history.", "Those histories are already simultaneous."),
      opt("static", "The analysis was linear static.", "Statics keeps signs and equilibrium."),
    ])),
  pair("12",
    numeric("What damping ratio does Rayleigh damping return at the first anchor?", "The anchors were set to 0.05.", "0.05.", "The geometric mean is lower.", () => values().rayleigh_zeta_1, 1e-6, 3, ""),
    choice("A 5 percent Rayleigh input, anchored at two elastic frequencies, proves that", "Only the anchors are guaranteed.", "Those two frequencies.", "Every yielded mode.", "The hysteresis.", "anchors", [
      opt("anchors", "Those two elastic frequencies sit at 5 percent. Other frequencies and a yielded stiffness are a further question.", "The curve between the anchors dips."),
      opt("all", "Every mode, elastic or yielded, is at 5 percent.", "Yield changes the stiffness the damper may be using."),
      opt("energy", "The hysteretic energy equals 5 percent of critical viscous damping.", "Viscous Rayleigh energy is not the hysteretic loop."),
    ])),
  pair("13",
    numeric("What is the exact displacement at half a period under the constant 1000 N force, in metres?", "(F/k) (1 - cos(omega T/2)).", "0.002 m.", "Newmark approaches this value as the step is refined.", () => values().exact_half_m, 1e-9, 4, "m"),
    choice("Unconditional stability of average acceleration means", "The classical proof is linear.", "A linear problem stays bounded.", "Every nonlinear analysis converges.", "Central difference has no limit.", "linear", [
      opt("linear", "A linear problem stays bounded at any time step. Accuracy, and a nonlinear convergence test, are separate.", "Gamma is 1/2 and beta is 1/4."),
      opt("always", "Every nonlinear analysis converges for any time step.", "A failed equilibrium iteration is still a failure."),
      opt("explicit", "The central-difference step may be arbitrarily large.", "Central difference needs dt below 2/omega_n."),
    ])),
  pair("14",
    numeric("What residual displacement, in metres, remains after unload from 0.02 m to zero force?", "Peak minus Fy/k.", "0.015 m.", "The yield displacement is 0.005 m.", () => values().residual_plastic_m, 1e-9, 4, "m"),
    choice("The elastic-perfectly plastic spring is asked to hold 8000 N. What is honest?", "No equilibrium exists above yield.", "Refuse the step.", "Report the yield displacement.", "Switch to NiTi.", "refuse", [
      opt("refuse", "Refuse the step. The unbalanced force is 3000 N. Do not invent a displacement.", "Fy is 5000 N."),
      opt("yielddisp", "Report 0.005 m as if it balanced 8000 N.", "That displacement is only the onset of yield."),
      opt("niti", "Switch silently to the NiTi return map.", "This spring is not that model."),
    ])),
  pair("15",
    numeric("What exact half-period displacement, in metres, is the constant-force OpenSees check aiming at?", "The same closed form as the educational integrator.", "0.002 m.", "A missing library does not create this number inside the solver column.", () => values().exact_half_m, 1e-9, 4, "m"),
    choice("OpenSeesPy is not installed. What do you report?", "Absence is a fact.", "The library did not run.", "Print the hand value in the solver column.", "Call it a zero residual.", "absent", [
      opt("absent", "The library did not run. No solver displacement is invented.", "The analytical 0.002 m can be labelled as analytical."),
      opt("copy", "Print 0.002 m in the OpenSees column anyway.", "That hides the missing run."),
      opt("fail", "Report a convergence failure and a residual of zero.", "A missing import is not a failed equilibrium iteration."),
    ])),
  pair("16",
    numeric("What is the second shear-building circular frequency, in rad/s?", "The larger root of the quadratic.", "About 51.17 rad/s.", "A frame with joint rotation is a different model.", () => values().omega_2_rad_s, 1e-3, 4, "rad/s"),
    choice("The beam-column frame period differs from the shear formula. What should you do?", "The kinematics differ.", "Report a different idealisation.", "Tune the section until they match.", "File a solver bug.", "separate", [
      opt("separate", "Report it as a different idealisation.", "Joint rotation was not in the shear derivation."),
      opt("force", "Scale E or I until the periods match, and treat that as verification.", "Forcing the numbers together hides the kinematics."),
      opt("bug", "File a solver bug because the numbers differ.", "A different model is not automatically a defect."),
    ])),
  pair("17",
    numeric("What is the exact constant-force displacement at half a period, in metres?", "The benchmark before any ground motion.", "0.002 m.", "Status 0 is not a code check.", () => values().exact_half_m, 1e-9, 4, "m"),
    choice("The transient analysis returns status 0 on the synthetic series. What has been shown?", "Status is about the discrete equations.", "They were solved. It is not a validation.", "The code is satisfied.", "A recorded earthquake was used.", "solved", [
      opt("solved", "Those equations were solved to the tolerance. It is not a code check and not a validation.", "The series has no event."),
      opt("code", "The building satisfies the seismic code.", "No clause was opened."),
      opt("record", "The result is the response to a recorded earthquake.", "The file is synthetic."),
    ])),
  pair("18",
    numeric("What is the rigid-diaphragm displacement, in metres?", "2F / (k_a + k_b).", "0.0016 m.", "The flexible values are 0.00112 m and 0.00352 m.", () => values().diaphragm_rigid_m, 1e-9, 4, "m"),
    choice("At k_d = 5e4 N/m, frame B moves 3.52 mm and the rigid model says 1.60 mm. What follows?", "The constraint changed the answer.", "The idealisation is part of the result.", "This is the 605-analysis study.", "Either number is the drift.", "assumption", [
      opt("assumption", "The idealisation is part of the result. Easier is not the same as adequate.", "The two springs are not the research matrix."),
      opt("campaign", "This is the 605-analysis diaphragm study.", "That campaign is not these two springs."),
      opt("either", "Either number may be reported as the building's drift.", "The numbers differ, so they are not interchangeable."),
    ])),
  pair("19",
    numeric("What residual displacement, in metres, does the elastic-perfectly plastic unload leave?", "The imposed cycle, not a measured building.", "0.015 m.", "A displacement is not a drift until a height is declared.", () => values().residual_plastic_m, 1e-9, 4, "m"),
    choice("JavaScript and Python print the same shear-building roof displacement. This shows", "Both solved the same equations.", "Code verification of that model.", "A suite statistic.", "An experiment.", "verify", [
      opt("verify", "The shared equations were solved consistently. It does not validate a building.", "No specimen was tested."),
      opt("suite", "Record-to-record variability has been estimated.", "One static solution is not a suite."),
      opt("experiment", "The model is experimentally validated.", "Agreement of two implementations is not an experiment."),
    ])),
  pair("20",
    numeric("What unbalanced force, in newtons, remains when 8000 N is applied to the elastic-perfectly plastic spring?", "Demand minus yield.", "3000 N.", "The displacement is not invented.", () => values().plastic_refusal_n, 1e-6, 1, "N"),
    choice("The project OpenSees run matches the educational period. What may the report claim?", "The shared truss agreed.", "The linear idealisation agrees.", "The building is seismically adequate.", "The synthetic file is spectrum-compatible.", "ideal", [
      opt("ideal", "The linear oscillator idealisation agrees. It is not a validated seismic assessment.", "One oscillator is not an assessment."),
      opt("assess", "The building is seismically adequate.", "No building and no code clause were analysed."),
      opt("spectrum", "The synthetic file is spectrum-compatible because its peak is 1 m/s^2.", "A peak scale is not a spectrum match."),
    ])),
];
