/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/14-research-software-reproducibility/js/repro.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const values = () => snapshot();

export const problems = [
  pair("00",
    numeric("What is one vertical reaction, in N?", "Half of the total load. The two reactions match.", "The classroom reaction.", "A reaction is not a proof that the beam was built.", () => values().reaction_N, 0.1, 1, "N"),
    choice("A script that prints a deflection has established which claim?", "Separate the six claims.", "The script executed.", "The model is physically valid.", "The result is reproducible on every machine.", "ran", [
      opt("ran", "Execution is the first claim only.", "Tests, environment, and validation are later claims."),
      opt("valid", "Validity needs a physical comparison.", "This course has no measurement."),
      opt("every", "Another machine can still differ.", "Name the environment."),
    ])),
  pair("01",
    numeric("What is the classroom uniform load, in N/m?", "It lives in the configuration, not in the formula.", "12000 N/m downward.", "Do not type the load into the model module.", () => values().load_N_per_m, 0.1, 1, "N/m"),
    choice("Where should the number 12000 live?", "One source of the scientific input.", "In the configuration file.", "Inside the deflection function.", "Only in a notebook output.", "config", [
      opt("config", "The model reads the value.", "A second copy will drift."),
      opt("function", "Then a change of case edits the method.", "Keep the method stable."),
      opt("output", "An output is a result, not an input.", "The next run would not see it."),
    ])),
  pair("02",
    numeric("What is the span, in m?", "The classroom span.", "8 m.", "Course 12 uses a different span.", () => values().span_m, 1e-9, 0, "m"),
    choice("Which file is the method, rather than the case?", "Anatomy is a map of responsibility.", "The Python package.", "data/beam.json.", "The manifest clock.", "package", [
      opt("package", "The package holds the equations.", "The JSON holds the case."),
      opt("json", "That file is the case.", "Do not put the formula only there."),
      opt("clock", "The clock is run metadata.", "It is not the method."),
    ])),
  pair("03",
    numeric("What is the classroom seed?", "An integer stored with the case.", "14.", "A seed is not a Git commit.", () => values().seed, 1e-9, 0, "1"),
    choice("A Git commit identifier names which object?", "Do not confuse it with the experiment identifier.", "A commit object.", "The scientific inputs alone.", "The manifest timestamp.", "commit", [
      opt("commit", "The hash covers the commit.", "The inputs have their own hash."),
      opt("inputs", "Those are the configuration hash.", "Keep the two identifiers."),
      opt("time", "The clock is not the revision.", "Two runs can share a commit."),
    ])),
  pair("04",
    numeric("What is the midspan moment, in N m?", "w L^2 / 8.", "96000 N m.", "A clear commit message does not change this number.", () => values().moment_Nm, 0.1, 1, "N m"),
    choice("A useful commit message names which thing?", "The reviewer needs the intent.", "The change and why it was made.", "The word update.", "Every line of the diff, repeated.", "why", [
      opt("why", "The diff already shows the lines.", "The message says what the lines are for."),
      opt("update", "That word fits every commit.", "It does not review."),
      opt("lines", "The diff is the line record.", "The message should not paste it all."),
    ])),
  pair("05",
    numeric("What elastic modulus, in Pa, does the classroom case use?", "Pascals, not a bare 210.", "2.1e11 Pa.", "The number 210 is rejected.", () => values().elastic_modulus_Pa, 1, 0, "Pa"),
    choice("Why is the modulus 210 refused?", "The schema states the unit.", "210 is not a value in pascals inside the allowed gate.", "Because 210 is physically impossible for every material.", "Because the beam is a real structure.", "unit", [
      opt("unit", "The gate expects pascals between 1e9 and 1e12.", "210 fails that gate."),
      opt("impossible", "210 GPa is ordinary steel language.", "The failure is the unit, not the material."),
      opt("real", "The model is not a real structure.", "The refusal is still a unit check."),
    ])),
  pair("06",
    numeric("How many samples does the classroom case draw?", "The count is configuration.", "24.", "The count is not a lockfile.", () => values().sample_count, 1e-9, 0, "1"),
    choice("requirements.txt in this course is which record?", "Read what the file constrains.", "A minimum specification for pytest.", "A lock of every transitive numerical library.", "Proof that results match on every laptop.", "spec", [
      opt("spec", "pytest>=8.3 admits later pytest releases.", "The beam imports none of them."),
      opt("lock", "A lock names the chosen versions.", "This file does not."),
      opt("proof", "An install line is not a numerical proof.", "Record the Python version as well."),
    ])),
  pair("07",
    numeric("What is the second moment, in m^4?", "It is an input.", "0.0002 m^4.", "It is not computed from a rectangle.", () => values().second_moment_m4, 1e-12, 4, "m^4"),
    choice("Dependency drift means which event?", "The code you reviewed is not the code that ran.", "A dependency changed after review.", "The Git commit changed its hash in place.", "The seed was recorded.", "moved", [
      opt("moved", "The environment moved under the source.", "A lock is one defence."),
      opt("hash", "A commit hash does not change in place.", "A new commit is a new object."),
      opt("seed", "Recording a seed is a different habit.", "It does not pin NumPy."),
    ])),
  pair("08",
    numeric("What is the first sampled load, in N/m?", "Seed 14 and the shared generator.", "The snapshot first load.", "A different seed must move this value.", () => values().first_load_N_per_m, 1e-4, 3, "N/m"),
    choice("A recorded seed is sufficient for which claim?", "The generator still has to be named.", "Repeating this generator's draws.", "Repeating every NumPy version's draws.", "Validating the load distribution.", "this", [
      opt("this", "The same generator and seed repeat.", "Another library is another generator."),
      opt("numpy", "This course does not call NumPy.", "Do not assume its streams match."),
      opt("valid", "A seed does not measure a load.", "Twenty-four draws are a classroom sample."),
    ])),
  pair("09",
    numeric("What is the equilibrium residual, in N?", "Both reactions minus the total load.", "0 N.", "A zero residual is not a hash.", () => values().equilibrium_residual_N, 1e-6, 6, "N"),
    choice("A matching SHA-256 proves which statement?", "Stay with the bytes.", "The hashed bytes match, under that function.", "The beam model is correct.", "The load was measured on site.", "bytes", [
      opt("bytes", "The digest identifies the byte string.", "It does not read the equation."),
      opt("model", "Correctness is a verification claim.", "Use an independent value."),
      opt("site", "No measurement is in the file.", "A hash cannot add one."),
    ])),
  pair("10",
    numeric("What is the extreme-fibre stress, in Pa?", "M c / I with c = 0.15 m.", "72e6 Pa.", "A test that only checks for None would accept a wrong stress.", () => values().stress_Pa, 1, 0, "Pa"),
    choice("Which test is a verification test?", "The expected value comes from statics.", "Compare the deflection with 8/525 m.", "Assert that the function returns something.", "Edit the test until the buggy formula passes.", "fraction", [
      opt("fraction", "8/525 is derived outside the model module.", "That is an independent check."),
      opt("none", "A non-empty return can still be wrong.", "That test checks execution."),
      opt("edit", "Changing the oracle to match the bug locks the bug.", "That is not verification."),
    ])),
  pair("11",
    numeric("What is the closed-form midspan deflection, in m, positive downward?", "5 w L^4 / (384 EI) = 8/525.", "The snapshot deflection.", "The integrated value is a different number.", () => values().deflection_m, 1e-9, 6, "m"),
    choice("Why is the integrated deflection not bitwise equal to 8/525?", "The integrator is a second method.", "It is a numerical integral, not the closed form.", "Because equilibrium has failed.", "Because the sign convention stores deflection upward.", "integral", [
      opt("integral", "Eight hundred panels approximate the curve.", "Closeness is the check."),
      opt("equilibrium", "The residual is zero.", "Do not explain the gap that way."),
      opt("up", "Downward is positive in this course.", "The closed form is positive."),
    ])),
  pair("12",
    numeric("What is the integrated midspan deflection, in m?", "Trapezoids of curvature, with v(L) brought back to zero.", "The snapshot integral.", "It must stay within 1e-6 m of 8/525.", () => values().integrated_deflection_m, 1e-9, 6, "m"),
    choice("Doubling the elastic modulus should do what to the deflection?", "The moment does not depend on E.", "Halve it.", "Double it.", "Leave it unchanged.", "half", [
      opt("half", "v is proportional to 1/EI.", "The moment stays."),
      opt("double", "That would be a stiffer beam deflecting more.", "The relation is the wrong way."),
      opt("same", "Only the moment is independent of E.", "The deflection moves."),
    ])),
  pair("13",
    numeric("What is the mean sampled deflection, in m?", "Twenty-four seeded draws.", "The snapshot mean.", "The mean is not the nominal 8/525 m.", () => values().sample_deflection_mean_m, 1e-8, 6, "m"),
    choice("A stored notebook output is dangerous when?", "The file remembers a run.", "The source changed and the output was not recomputed.", "The notebook imports the package.", "The working directory is the course.", "stale", [
      opt("stale", "The reader can trust a picture of an old kernel.", "Recompute, or do not store the claim."),
      opt("import", "Importing the package is the intended split.", "That is not the failure."),
      opt("cwd", "A relative path from the course is the instruction.", "That is not the failure."),
    ])),
  pair("14",
    numeric("What is the section depth, in m?", "The fibre distance is half of this.", "0.3 m.", "A silent failure would still print a stress.", () => values().section_depth_m, 1e-12, 1, "m"),
    choice("An invalid span should be reported how?", "The reader needs the field.", "Status 2 and the field name, with no results file.", "A zero deflection and status 0.", "A traceback that prints the home directory.", "field", [
      opt("field", "ConfigError names span_m.", "The result file is absent."),
      opt("zero", "Zero would look like a successful beam.", "Do not write it."),
      opt("home", "The log format omits path names.", "A home path is private."),
    ])),
  pair("15",
    numeric("What is the classroom load log-sigma?", "It scales the normal draw on the load factor.", "0.05.", "A CI badge does not check this sentence.", () => 0.05, 1e-12, 2, "1"),
    choice("A green GitHub Actions badge proves which claim?", "Read the job, not the colour.", "The named commands exited 0 on that runner.", "The beam is safe.", "Every later commit is correct.", "commands", [
      opt("commands", "The workflow lists the commands.", "Science is in the tests you chose."),
      opt("safe", "Safety is a design claim.", "This course refuses it."),
      opt("later", "A later commit needs its own run.", "The badge is not a forecast."),
    ])),
  pair("16",
    numeric("What is the classroom modulus log-sigma?", "It scales the modulus factor.", "0.03.", "The command line does not hide this input.", () => 0.03, 1e-12, 2, "1"),
    choice("Why does the published command use python -I and run_cli.py?", "Isolated mode hides the package.", "So the entry inserts python/ itself.", "Because -I loads the user site.", "Because pytest cannot see the package.", "insert", [
      opt("insert", "python -I does not put the working directory on the path.", "run_cli.py inserts python/ and then calls the parser."),
      opt("site", "-I ignores the user site.", "That is the point of the flag."),
      opt("pytest", "pytest is a separate command.", "The experiment does not import it."),
    ])),
  pair("17",
    numeric("What sample count belongs in the manifest?", "The same count as the configuration.", "24.", "The clock is not this number.", () => values().sample_count, 1e-9, 0, "1"),
    choice("Which field may differ between two scientifically identical runs?", "Keep the clock out of the result file.", "run.started_utc.", "The experiment identifier.", "The hash of results.json.", "clock", [
      opt("clock", "The timestamp is run metadata.", "Microseconds make two quick runs differ."),
      opt("id", "The identifier hashes the scientific fields.", "The clock is excluded."),
      opt("hash", "results.json has no clock.", "Its hash should match."),
    ])),
  pair("18",
    numeric("What is the nominal deflection, in m?", "The closed form, before the samples.", "8/525 m.", "A container would not change this equation.", () => values().deflection_m, 1e-9, 6, "m"),
    choice("A container guarantees which outcome?", "The image is an environment, not a proof.", "A closer match of the filesystem you put in the image.", "That the equations are correct.", "That data you forgot to copy is still inside.", "filesystem", [
      opt("filesystem", "The image runs what it contains.", "It does not invent missing inputs."),
      opt("equations", "A wrong beam can be perfectly repeatable.", "Validation is still separate."),
      opt("forgot", "Forgotten data stays forgotten.", "Copy the configuration on purpose."),
    ])),
  pair("19",
    numeric("What stress, in Pa, must a preserved result still explain?", "M c / I for the classroom case.", "72e6 Pa.", "A DOI this course does not have would not change the stress.", () => values().stress_Pa, 1, 0, "Pa"),
    choice("What should be archived with the number 8/525 m?", "A stranger needs the route back.", "The configuration, the command, the tests, and the limitations.", "Only the plot.", "A DOI invented for the course.", "bundle", [
      opt("bundle", "The number is a claim about those files.", "The limitation says it is not a measured beam."),
      opt("plot", "A plot hides the inputs.", "Archive the files that made it."),
      opt("doi", "This course has no DOI.", "Do not invent one."),
    ])),
  pair("20",
    numeric("What is the hand-check deflection as a decimal of 8/525, in m?", "Use the closed form.", "The snapshot deflection.", "The capstone does not call this a validated structure.", () => values().deflection_m, 1e-9, 6, "m"),
    choice("Which sentence is the capstone allowed to say?", "Keep the three claims apart.", "The command reproduces the files, and the tests check statics.", "The beam has been validated in the laboratory.", "A passing suite makes the learner a software engineer.", "repro", [
      opt("repro", "Reproducibility and verification are both evidenced.", "Validation is not."),
      opt("lab", "There is no measurement.", "Do not promote the model."),
      opt("engineer", "The course is an introduction.", "It is not a qualification."),
    ])),
];
