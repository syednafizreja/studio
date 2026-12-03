/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/11-computational-materials/js/materials.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const values = () => snapshot();

export const problems = [
  pair("00",
    numeric("What is the bar stress for 10 kN on 200 mm^2, in MPa?", "Divide by the area in square metres, then convert.", "50 MPa.", "Stress is not the force.", () => values().bar_stress_MPa, 1e-6, 4, "MPa"),
    choice("A frame equilibrium equation is which object?", "The material law supplies the stress.", "A structural model.", "A constitutive model.", "A yield surface.", "structural", [
      opt("structural", "Equilibrium is structural.", "The material law is the stress update."),
      opt("constitutive", "The constitutive model returns stress.", "The joints still have to balance."),
      opt("yield", "Yield is a material constraint.", "It is not the joint equation."),
    ])),
  pair("01",
    numeric("What is the major principal for 80, 20, and 30 MPa?", "Mean plus the Mohr radius.", "About 92.426 MPa.", "Shear moves the radius.", () => values().principal_major_MPa, 1e-6, 4, "MPa"),
    choice("Which quantity is sigma_xy?", "Face and direction.", "Shear on a face.", "A force.", "A strain.", "shear", [
      opt("shear", "It is traction along the face.", "The unit is stress."),
      opt("force", "A force has no area in it.", "Divide first."),
      opt("strain", "Strain is dimensionless here.", "Stress carries MPa."),
    ])),
  pair("02",
    numeric("What is the axial strain at 50 MPa if E is 200000 MPa?", "sigma / E.", "0.00025.", "Engineering strain uses the original length.", () => values().bar_strain, 1e-9, 6, "1"),
    choice("Engineering shear gamma_xy equals what?", "The tensor shear is half the angle change.", "2 eps_xy.", "eps_xy.", "The volumetric strain.", "twice", [
      opt("twice", "gamma is the angle change.", "The matrix must match that choice."),
      opt("same", "That drops the factor two.", "Check the Voigt column."),
      opt("volume", "Volume is the trace.", "Shear is the off-diagonal term."),
    ])),
  pair("03",
    numeric("What is G for E = 200000 MPa and nu = 0.3, in MPa?", "E / (2 (1 + nu)).", "76923.08 MPa.", "G is not E / 2.", () => values().shear_modulus_MPa, 1e-4, 4, "MPa"),
    choice("Plane strain sets which component to zero?", "A long restrained body.", "eps_z.", "sigma_z.", "tau_xy.", "strain", [
      opt("strain", "The out-of-plane strain is restrained.", "A stress then appears."),
      opt("stress", "That is plane stress.", "The sheet is free through the thickness."),
      opt("shear", "Shear is not the plane-strain constraint.", "Name the normal component."),
    ])),
  pair("04",
    numeric("What is the elastic energy density at 50 MPa, in MJ/m^3?", "Half sigma times strain.", "0.00625.", "The triangle returns on unload.", () => values().elastic_energy_MJ_per_m3, 1e-8, 6, "MJ/m^3"),
    choice("The triangle under a linear elastic line is which energy?", "Unloading follows the same line.", "Stored energy.", "Dissipated energy.", "Heat measured in a calorimeter.", "stored", [
      opt("stored", "The loop area is zero.", "Dissipation needs a gap between paths."),
      opt("dissipated", "Nothing was lost on unload.", "Do not rename the triangle."),
      opt("heat", "No heat was measured.", "This is a calculation."),
    ])),
  pair("05",
    numeric("What is psi at the forward state, in MJ/m^3?", "Elastic part plus transformation part.", "About 4.480.", "Temperature is not a state.", () => values().free_energy_MJ_per_m3, 1e-6, 4, "MJ/m^3"),
    choice("The isothermal check drops which claim?", "No temperature argument is integrated.", "A temperature law.", "The stress derivative.", "The internal variable.", "temperature", [
      opt("temperature", "Thresholds are fixed numbers.", "The shape-memory effect needs heat."),
      opt("stress", "Stress is still d psi / d eps at fixed z.", "That derivative stays."),
      opt("state", "z remains.", "Only the thermal terms are omitted."),
    ])),
  pair("06",
    numeric("What is the returned plastic stress at strain 0.002, in MPa?", "Correct the trial.", "About 257.143 MPa.", "H is 10000 MPa in this example.", () => values().plastic_stress_MPa, 1e-6, 4, "MPa"),
    choice("The coded hardening is which kind?", "The yield radius grows.", "Isotropic.", "Kinematic.", "Steel02.", "isotropic", [
      opt("isotropic", "alpha grows the limit.", "No backstress is stored."),
      opt("kinematic", "That would move the centre.", "It is not implemented."),
      opt("steel", "Steel02 is a different law.", "Do not rename this update."),
    ])),
  pair("07",
    numeric("What is the plastic strain at total strain 0.002?", "The corrector accumulates it.", "About 0.000714.", "The current strain is not the state.", () => values().plastic_strain_internal, 1e-9, 6, "1"),
    choice("Two paths share a strain and not a stress. What is missing?", "Memory of the path.", "The internal variable.", "Young's modulus.", "The area.", "state", [
      opt("state", "The update needs the old state.", "Strain is only the new input."),
      opt("modulus", "E can be the same.", "The history still differs."),
      opt("area", "Area converts force.", "It does not store yielding."),
    ])),
  pair("08",
    numeric("What is z after a pull to strain 0.02 from z = 0?", "Partial forward transformation.", "About 0.170.", "The trial is corrected.", () => values().forward_z, 1e-8, 4, "1"),
    choice("The scalar solve to 500 MPa is which Newton?", "The unknown is strain.", "A material residual.", "A joint residual.", "A mesh convergence test.", "material", [
      opt("material", "Stress is driven to a target.", "No joint is assembled."),
      opt("joint", "That residual is nodal equilibrium.", "This solve has one unknown."),
      opt("mesh", "No element size is changed.", "The residual is stress."),
    ])),
  pair("09",
    numeric("What is the forward algorithmic tangent, in MPa?", "E H_f / (E eps_L + H_f).", "1133.603 MPa.", "It is not E on that branch.", () => values().forward_tangent_MPa, 1e-6, 4, "MPa"),
    choice("A single small finite-difference error proves what?", "The stencil has a step and a state.", "Only that comparison.", "The alloy.", "Every future strain.", "local", [
      opt("local", "Report the step and the states.", "The corner is a different case."),
      opt("alloy", "No coupon was tested.", "An error is not a material."),
      opt("all", "Another step can cross a kink.", "Repeat the check."),
    ])),
  pair("10",
    numeric("What is the one-step dissipation from 0 to 0.02, in MJ/m^3?", "Trapezoid minus free-energy change.", "About -0.561.", "Keep the negative value.", () => values().increment_dissipation_MJ_per_m3, 1e-6, 4, "MJ/m^3"),
    choice("Loop area equals dissipation when what returns?", "Subtract the stored change.", "The free energy.", "The temperature.", "The mesh size.", "energy", [
      opt("energy", "Net work minus storage is dissipation.", "The plot shows the work."),
      opt("temperature", "Temperature is not integrated.", "Do not add it."),
      opt("mesh", "The loop is a material path.", "Mesh size is structural."),
    ])),
  pair("11",
    numeric("What is the initial SelfCentering gap, in MPa?", "beta times 380.", "270 MPa.", "The reverse corner is 110 MPa.", () => values().flag_gap_MPa, 1e-6, 4, "MPa"),
    choice("Which phenomenon needs a temperature change?", "The coded model is isothermal.", "The shape-memory effect.", "Superelastic unloading.", "Hooke's law.", "memory", [
      opt("memory", "Residual martensite is cleared by heat.", "This code has no temperature."),
      opt("super", "Unloading can reverse z at fixed thresholds.", "That is the mechanical loop."),
      opt("hooke", "Hooke has no transformation.", "Temperature is not required for the line."),
    ])),
  pair("12",
    numeric("What is the return-map stress at strain 0.02, in MPa?", "Partial forward branch.", "About 391.903 MPa.", "z is about 0.170.", () => values().forward_stress_MPa, 1e-6, 4, "MPa"),
    choice("What is absent from niti_update?", "Read the arguments.", "Temperature.", "The strain.", "The fraction z.", "temperature", [
      opt("temperature", "The thresholds are constants.", "Do not invent a thermal law."),
      opt("strain", "Strain is the input.", "It is not optional."),
      opt("fraction", "z is the internal variable.", "The update returns it."),
    ])),
  pair("13",
    numeric("What is the stress at strain 0.08 from z = 0, in MPa?", "Saturation returns tangent E.", "800 MPa.", "z reaches 1.", () => values().saturated_stress_MPa, 1e-6, 4, "MPa"),
    choice("The fine-path dissipation check is which claim?", "One NumPy protocol and a gate.", "A numerical check.", "A thermodynamic theorem.", "A coupon test.", "check", [
      opt("check", "The gate is -1e-9 on that path.", "Other paths are not included."),
      opt("theorem", "The inequality is wider than one array.", "Do not promote the printout."),
      opt("coupon", "No specimen was tested.", "The sine is generated."),
    ])),
  pair("14",
    numeric("How many iterations does the scalar solve to 500 MPa take?", "Stop at residual 1e-12.", "4.", "The unknown is strain.", () => values().newton_iterations, 0, 0, "1"),
    choice("An illegal z is handled how?", "The interval is closed at 1.", "The update raises.", "The update clamps silently.", "The update ignores it.", "raise", [
      opt("raise", "z outside [-1, 1] is an error.", "A silent clamp hides a bad restart."),
      opt("clamp", "That would change the state without a signal.", "The teaching code refuses."),
      opt("ignore", "The next stress would be meaningless.", "Reject the call."),
    ])),
  pair("15",
    numeric("What is the stored research noise fraction?", "Synthetic, seed 42.", "0.03.", "It is not a lab book.", () => values().noise_fraction, 1e-9, 2, "1"),
    choice("The teaching CSV is which dataset?", "Seed 11, amplitude 2 MPa.", "Generated.", "A private coupon.", "A design-code test.", "generated", [
      opt("generated", "The observed column adds noise to the model.", "Say so in the report."),
      opt("coupon", "No employer file is in the course.", "Do not relabel it."),
      opt("code", "A code check is a different activity.", "This file is a teaching table."),
    ])),
  pair("16",
    numeric("What is the largest stored relative recovery error, in percent?", "eps_L is the widest.", "About 7.282 percent.", "The gate is 8 percent on the point.", () => values().max_error_pct, 1e-6, 4, "%"),
    choice("The research fit minimised which model?", "Observations came from the exact map.", "A smooth approximation.", "The OpenSees fuse.", "The exact return map.", "smooth", [
      opt("smooth", "smooth_stress_history was fitted.", "The exact map made the data."),
      opt("fuse", "SelfCentering was not the objective.", "Keep the pathways apart."),
      opt("exact", "The exact map was not the fitted function.", "Read the script."),
    ])),
  pair("17",
    numeric("How many true parameters lie outside the stored intervals?", "Count the transcription.", "3.", "Twenty members are not coverage.", () => values().ci_misses_true, 0, 0, "1"),
    choice("A close curve guarantees what about the separate parameters?", "Several pairs can share a curve.", "Not unique identification.", "Calibrated confidence.", "Experimental validation.", "not", [
      opt("not", "A silent parameter can still look fitted.", "Check the sensitivity."),
      opt("calibrated", "The percentiles were not a coverage study.", "Read the misses."),
      opt("validated", "The data were synthetic.", "Validation needs measurements."),
    ])),
  pair("18",
    numeric("What is SelfCentering beta for 380 and 110 MPa?", "(380 - 110) / 380.", "About 0.7105.", "The gap is 270 MPa.", () => values().flag_beta, 1e-9, 4, "1"),
    choice("Below bearing, equal stresses mean what?", "k2 and beta were copied.", "Not a shared code path.", "The frame calls niti_update.", "sigma_As was passed to OpenSees.", "separate", [
      opt("separate", "The builder does not import the return map.", "Agreement can still be roundoff."),
      opt("calls", "No such call is in the builder.", "Metadata is not integration."),
      opt("passed", "sigma_As is not a flag argument.", "Only the copied pair is."),
    ])),
  pair("19",
    numeric("What is the elastic spring force at 0.02 m, in N?", "Stress times 100 mm^2.", "80000 N.", "The length is 1 m.", () => values().elastic_force_N, 1e-6, 4, "N"),
    choice("The three spring forces reproduce which study?", "One area and one displacement.", "Neither study.", "The diagrid campaign.", "A shell buckling test.", "neither", [
      opt("neither", "The comparison is a teaching spring.", "Do not quote it as roof drift."),
      opt("diagrid", "No ground motion was applied.", "The campaign stays in its repository."),
      opt("shell", "No shell element is in the spring.", "Course 10 owns that check."),
    ])),
  pair("20",
    numeric("What is the superelastic displacement at 500 MPa, in metres?", "Saturated closed form 0.0725.", "0.0725 m.", "The label is educational.", () => values().static_superelastic_m, 1e-8, 4, "m"),
    choice("Which label does the evidence support?", "No coupon was compared.", "Educational model.", "Validated material law.", "Q1-ready alloy.", "educational", [
      opt("educational", "The checks are numerical.", "A validated law needs measurements."),
      opt("validated", "The data were generated by the model.", "Do not promote the label."),
      opt("q1", "One teaching example is not a journal claim.", "List the missing comparisons."),
    ])),
];
