/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Published map. Planned entries have no href. */

const lesson = (id, file, title) => ({ id, file, title, publication: "available" });

export const COURSES = Object.freeze([
  {
    id: "01",
    folder: "01-engineering-foundations",
    title: "Engineering Mathematics and Computational Foundations",
    short: "Course 01",
    publication: "available",
    recommends: [],
    lessons: [
      lesson("00", "00-entering.html", "Entering computational engineering"),
      lesson("01", "01-quantities.html", "Quantities, units and measurement"),
      lesson("02", "02-coordinates.html", "Coordinates and vectors"),
      lesson("03", "03-components.html", "Vector components and trigonometry"),
      lesson("04", "04-equilibrium.html", "Vector addition and engineering equilibrium"),
      lesson("05", "05-python.html", "Python from absolute zero"),
      lesson("06", "06-first-program.html", "Your first engineering calculation in Python"),
      lesson("07", "07-verification.html", "Verification and engineering judgement"),
      lesson("08", "08-mini-project.html", "Mini project and oral defence"),
    ],
  },
  {
    id: "02",
    folder: "02-python-engineering",
    title: "Python for Engineering and Scientific Computing",
    short: "Course 02",
    publication: "available",
    recommends: ["01"],
    lessons: [
      lesson("00", "00-environment.html", "The engineering computing environment"),
      lesson("01", "01-variables.html", "Variables, types and expressions"),
      lesson("02", "02-decisions.html", "Decisions and repetition"),
      lesson("03", "03-functions.html", "Functions and modular programming"),
      lesson("04", "04-structures.html", "Engineering data structures"),
      lesson("05", "05-errors.html", "Errors, debugging and defensive programming"),
      lesson("06", "06-files.html", "Files, engineering data and reproducibility"),
      lesson("07", "07-numpy.html", "NumPy foundations"),
      lesson("08", "08-matplotlib.html", "Scientific visualisation with Matplotlib"),
      lesson("09", "09-scipy.html", "SciPy and numerical computation"),
      lesson("10", "10-pandas.html", "pandas and engineering datasets"),
      lesson("11", "11-testing.html", "Automated testing and verification"),
      lesson("12", "12-git.html", "Git, research projects and reproducibility"),
      lesson("13", "13-project.html", "Integrated scientific computing project"),
    ],
  },
  {
    id: "03",
    folder: "03-calculus-differential-equations",
    title: "Engineering Mathematics I: Calculus and differential equations",
    short: "Course 03",
    publication: "available",
    recommends: ["01", "02"],
    lessons: [
      lesson("00", "00-modelling.html", "Mathematical modelling and functions"),
      lesson("01", "01-algebra.html", "Algebraic foundations"),
      lesson("02", "02-limits.html", "Limits and continuity"),
      lesson("03", "03-derivatives.html", "Derivatives from first principles"),
      lesson("04", "04-rules.html", "Differentiation rules"),
      lesson("05", "05-applications.html", "Applications of derivatives"),
      lesson("06", "06-integration.html", "Integration from first principles"),
      lesson("07", "07-integral-applications.html", "Engineering applications of integration"),
      lesson("08", "08-harmonic.html", "Trigonometric and exponential functions"),
      lesson("09", "09-multivariable.html", "Multivariable functions"),
      lesson("10", "10-multiple-integrals.html", "Multiple integration"),
      lesson("11", "11-first-order.html", "First-order differential equations"),
      lesson("12", "12-second-order.html", "Second-order differential equations"),
      lesson("13", "13-vibrations.html", "Vibrations and dynamics foundations"),
      lesson("14", "14-numerical.html", "Numerical solutions of differential equations"),
      lesson("15", "15-project.html", "Integrated oscillator project"),
    ],
  },
  {
    id: "04",
    folder: "04-linear-algebra-numerical-methods",
    title: "Linear Algebra and Numerical Methods for Engineers",
    short: "Course 04",
    publication: "available",
    recommends: ["01", "02", "03"],
    lessons: [
      lesson("00", "00-systems.html", "From equations to systems"),
      lesson("01", "01-vectors.html", "Vectors and matrices"),
      lesson("02", "02-operations.html", "Matrix operations"),
      lesson("03", "03-meaning.html", "Linear systems"),
      lesson("04", "04-elimination.html", "Gaussian elimination"),
      lesson("05", "05-factor.html", "Pivoting and LU"),
      lesson("06", "06-rank.html", "Rank and invertibility"),
      lesson("07", "07-conditioning.html", "Conditioning"),
      lesson("08", "08-least-squares.html", "Least squares"),
      lesson("09", "09-decompositions.html", "QR and SVD"),
      lesson("10", "10-eigenvalues.html", "Eigenvalues"),
      lesson("11", "11-modes.html", "Modal analysis"),
      lesson("12", "12-sparse.html", "Sparse assembly"),
      lesson("13", "13-iterative.html", "Iterative solvers"),
      lesson("14", "14-quadrature.html", "Quadrature"),
      lesson("15", "15-project.html", "Stiffness project"),
    ],
  },
  {
    id: "05",
    folder: "05-statics-structural-mechanics",
    title: "Engineering Statics and Structural Mechanics I",
    short: "Course 05",
    publication: "available",
    home: "linked",
    recommends: ["01", "02", "03", "04"],
    lessons: [
      lesson("00", "00-loads.html", "How Structures Carry Loads"),
      lesson("01", "01-supports.html", "Supports and Boundary Conditions"),
      lesson("02", "02-equilibrium.html", "Free-Body Diagrams and Equilibrium"),
      lesson("03", "03-truss.html", "Truss Mechanics"),
      lesson("04", "04-sections.html", "Method of Sections and Zero-Force Members"),
      lesson("05", "05-beams.html", "Beam Equilibrium and Internal Forces"),
      lesson("06", "06-diagrams.html", "Shear Force and Bending Moment Diagrams"),
      lesson("07", "07-axial.html", "Axial Stress and Strain"),
      lesson("08", "08-torsion.html", "Shear Stress and Torsion"),
      lesson("09", "09-bending.html", "Section Properties and Bending Stress"),
      lesson("10", "10-deflection.html", "Beam Deflection and Elastic Curves"),
      lesson("11", "11-energy.html", "Energy Methods and Virtual Work"),
      lesson("12", "12-combined.html", "Combined Stress and Structural Behaviour"),
      lesson("13", "13-frames.html", "Determinate Frames and Structural Stability"),
      lesson("14", "14-computation.html", "Computational Structural Mechanics Foundations"),
      lesson("15", "15-project.html", "Integrated Structural Mechanics Project"),
    ],
  },
  {
    id: "06",
    folder: "06-computational-geometry",
    title: "Computational Geometry and Parametric Modelling for Engineers",
    short: "Course 06",
    publication: "available",
    home: "linked",
    recommends: ["01", "02", "03", "04", "05"],
    lessons: [
      lesson("00", "00-what-is-geometry.html", "What Is Computational Geometry?"),
      lesson("01", "01-coordinates.html", "Coordinates and Reference Frames"),
      lesson("02", "02-transformations.html", "Geometric Transformations"),
      lesson("03", "03-lines-planes.html", "Lines, Planes and Intersections"),
      lesson("04", "04-curves.html", "Parametric Curves"),
      lesson("05", "05-curvature.html", "Tangents, Normals and Curvature"),
      lesson("06", "06-surfaces.html", "Parametric Surfaces"),
      lesson("07", "07-cad.html", "Engineering Geometry and CAD Concepts"),
      lesson("08", "08-parameters.html", "Parametric Modelling and Design Variables"),
      lesson("09", "09-python.html", "Python Computational Geometry"),
      lesson("10", "10-meshes.html", "From Continuous Geometry to Meshes"),
      lesson("11", "11-quality.html", "Mesh Quality and Geometric Reliability"),
      lesson("12", "12-gmsh.html", "Introduction to Gmsh"),
      lesson("13", "13-cad-tools.html", "FreeCAD, Rhino and Grasshopper Workflows"),
      lesson("14", "14-export.html", "Geometry Export, Inspection and Reproducibility"),
      lesson("15", "15-project.html", "Integrated Project: Parametric Shell"),
    ],
  },
  {
    id: "07",
    folder: "07-finite-element-methods",
    title: "Finite Element Methods from First Principles",
    short: "Course 07",
    publication: "available",
    home: "linked",
    recommends: ["01", "02", "03", "04", "05", "06"],
    lessons: [
      lesson("00", "00-what-is-fem.html", "What Is the Finite Element Method?"),
      lesson("01", "01-governing-equations.html", "Governing Equations and Boundary Conditions"),
      lesson("02", "02-weak-form.html", "From Strong Form to Weak Form"),
      lesson("03", "03-shape-functions.html", "Shape Functions and Interpolation"),
      lesson("04", "04-bar-element.html", "Deriving the One-Dimensional Bar Element"),
      lesson("05", "05-assembly.html", "Element Assembly and Global Stiffness"),
      lesson("06", "06-solving.html", "Boundary Conditions and Solving the System"),
      lesson("07", "07-truss.html", "Two-Dimensional Truss Elements"),
      lesson("08", "08-beam-element.html", "Euler-Bernoulli Beam Elements"),
      lesson("09", "09-quadrature.html", "Numerical Integration and Gauss Quadrature"),
      lesson("10", "10-continuum.html", "Two-Dimensional Continuum Mechanics Foundations"),
      lesson("11", "11-cst.html", "Constant Strain Triangle Element"),
      lesson("12", "12-mesh.html", "Mesh Generation and Gmsh Integration"),
      lesson("13", "13-architecture.html", "Finite Element Solver Architecture and Post-Processing"),
      lesson("14", "14-verification.html", "Verification, Validation and Mesh Convergence"),
      lesson("15", "15-limitations.html", "Common FEM Errors and Advanced Limitations"),
      lesson("16", "16-project.html", "Integrated Project: Build and Verify a Finite Element Solver"),
    ],
  },
  {
    id: "08",
    folder: "08-structural-simulation",
    title: "Computational Structural Simulation with CalculiX and OpenSeesPy",
    short: "Course 08",
    publication: "available",
    home: "linked",
    recommends: ["01", "02", "03", "04", "05", "06", "07"],
    lessons: [
      lesson("00", "00-software.html", "From FEM theory to engineering software"),
      lesson("01", "01-workflow.html", "The complete simulation workflow"),
      lesson("02", "02-elements.html", "Element selection and model idealisation"),
      lesson("03", "03-materials.html", "Materials, sections and boundary conditions"),
      lesson("04", "04-calculix.html", "Installing and understanding CalculiX"),
      lesson("05", "05-input.html", "CalculiX input files from first principles"),
      lesson("06", "06-static.html", "Linear static analysis"),
      lesson("07", "07-beam-truss.html", "Beam and truss modelling"),
      lesson("08", "08-continuum-shell.html", "Continuum and shell modelling foundations"),
      lesson("09", "09-buckling.html", "Buckling and eigenvalue analysis"),
      lesson("10", "10-nonlinear.html", "Geometric and material nonlinearity"),
      lesson("11", "11-output.html", "CalculiX output and a result viewer"),
      lesson("12", "12-opensees.html", "The OpenSeesPy modelling framework"),
      lesson("13", "13-systems.html", "Building structural systems"),
      lesson("14", "14-nonlinear-material.html", "Materials and nonlinear structural response"),
      lesson("15", "15-diagnostics.html", "Static analysis and model diagnostics"),
      lesson("16", "16-modal.html", "Eigenvalue and modal analysis"),
      lesson("17", "17-transient.html", "Introductory transient analysis"),
      lesson("18", "18-project.html", "Integrated computational simulation project"),
    ],
  },
  {
    id: "09",
    folder: "09-structural-dynamics",
    title: "Structural Dynamics and Earthquake Engineering",
    short: "Course 09",
    publication: "available",
    home: "linked",
    recommends: ["01", "02", "03", "04", "05", "06", "07", "08"],
    lessons: [
      lesson("00", "00-why.html", "Why structures vibrate"),
      lesson("01", "01-equation.html", "Deriving the equation of motion"),
      lesson("02", "02-undamped.html", "Undamped free vibration"),
      lesson("03", "03-damped.html", "Damped free vibration"),
      lesson("04", "04-resonance.html", "Harmonic forced vibration and resonance"),
      lesson("05", "05-base.html", "Base excitation and earthquake loading"),
      lesson("06", "06-spectra.html", "Response spectra from first principles"),
      lesson("07", "07-records.html", "Ground-motion records and seismic input"),
      lesson("08", "08-mdof.html", "Multi-degree-of-freedom systems"),
      lesson("09", "09-modes.html", "Modal analysis and natural modes"),
      lesson("10", "10-participation.html", "Modal participation and modal superposition"),
      lesson("11", "11-combination.html", "SRSS and CQC modal combination"),
      lesson("12", "12-damping-models.html", "Damping models in structural analysis"),
      lesson("13", "13-newmark.html", "Numerical integration of dynamic equations"),
      lesson("14", "14-hysteresis.html", "Nonlinear dynamic response and hysteresis"),
      lesson("15", "15-opensees-sdof.html", "An SDOF model in OpenSeesPy"),
      lesson("16", "16-opensees-mdof.html", "MDOF frames and modal analysis in OpenSeesPy"),
      lesson("17", "17-history.html", "Ground-motion response-history analysis"),
      lesson("18", "18-diaphragm.html", "Diaphragm behaviour and modelling assumptions"),
      lesson("19", "19-uncertainty.html", "Nonlinear interpretation and research uncertainty"),
      lesson("20", "20-project.html", "Integrated research-style project"),
    ],
  },
]);

export const PATHWAYS = Object.freeze([
  { id: "01", title: "Engineering and mathematical foundations", publication: "available", href: "courses/01-engineering-foundations/index.html" },
  { id: "02", title: "Programming and scientific computing", publication: "available", href: "courses/02-python-engineering/index.html" },
  { id: "03", title: "Computational geometry and parametric design", publication: "partial", href: "courses/06-computational-geometry/index.html", home: "linked" },
  { id: "04", title: "Structural mechanics and numerical methods", publication: "partial", href: "courses/05-statics-structural-mechanics/index.html", home: "linked" },
  { id: "05", title: "Finite element methods", publication: "partial", href: "courses/07-finite-element-methods/index.html", home: "linked" },
  { id: "06", title: "Computational materials", publication: "planned" },
  { id: "07", title: "Seismic engineering", publication: "partial", href: "courses/09-structural-dynamics/index.html", home: "linked" },
  { id: "08", title: "Optimisation and uncertainty", publication: "planned" },
  { id: "09", title: "Sustainable engineering and carbon assessment", publication: "planned" },
  { id: "10", title: "Research software and reproducibility", publication: "planned" },
  { id: "11", title: "Scientific research and publication", publication: "planned" },
  { id: "12", title: "Advanced research specialisations", publication: "planned" },
]);

export const LABS = Object.freeze([
  { courseId: "01", title: "Vector laboratory", href: "courses/01-engineering-foundations/labs/vectors.html", publication: "available" },
  { courseId: "02", title: "Arrays", href: "courses/02-python-engineering/labs/arrays.html", publication: "available" },
  { courseId: "02", title: "Functions", href: "courses/02-python-engineering/labs/functions.html", publication: "available" },
  { courseId: "02", title: "Loops", href: "courses/02-python-engineering/labs/loops.html", publication: "available" },
  { courseId: "02", title: "Matrices", href: "courses/02-python-engineering/labs/matrices.html", publication: "available" },
  { courseId: "02", title: "Plots", href: "courses/02-python-engineering/labs/plots.html", publication: "available" },
  { courseId: "02", title: "Roots", href: "courses/02-python-engineering/labs/roots.html", publication: "available" },
  { courseId: "02", title: "Sweep", href: "courses/02-python-engineering/labs/sweep.html", publication: "available" },
  { courseId: "02", title: "Tolerance", href: "courses/02-python-engineering/labs/tolerance.html", publication: "available" },
  { courseId: "03", title: "Functions", href: "courses/03-calculus-differential-equations/labs/functions.html", publication: "available" },
  { courseId: "03", title: "Tangent", href: "courses/03-calculus-differential-equations/labs/tangent.html", publication: "available" },
  { courseId: "03", title: "Numerical differentiation", href: "courses/03-calculus-differential-equations/labs/numdiff.html", publication: "available" },
  { courseId: "03", title: "Riemann sums", href: "courses/03-calculus-differential-equations/labs/riemann.html", publication: "available" },
  { courseId: "03", title: "Gradient", href: "courses/03-calculus-differential-equations/labs/gradient.html", publication: "available" },
  { courseId: "03", title: "First-order equation", href: "courses/03-calculus-differential-equations/labs/first-order.html", publication: "available" },
  { courseId: "03", title: "Oscillator", href: "courses/03-calculus-differential-equations/labs/oscillator.html", publication: "available" },
  { courseId: "03", title: "Resonance", href: "courses/03-calculus-differential-equations/labs/resonance.html", publication: "available" },
  { courseId: "03", title: "Integrators", href: "courses/03-calculus-differential-equations/labs/integrators.html", publication: "available" },
  { courseId: "03", title: "Time step", href: "courses/03-calculus-differential-equations/labs/timestep.html", publication: "available" },
  { courseId: "04", title: "Assembly", href: "courses/04-linear-algebra-numerical-methods/labs/assembly.html", publication: "available" },
  { courseId: "04", title: "Conditioning", href: "courses/04-linear-algebra-numerical-methods/labs/conditioning.html", publication: "available" },
  { courseId: "04", title: "Eigenvalues", href: "courses/04-linear-algebra-numerical-methods/labs/eigen.html", publication: "available" },
  { courseId: "04", title: "Elimination", href: "courses/04-linear-algebra-numerical-methods/labs/elimination.html", publication: "available" },
  { courseId: "04", title: "Iterative solvers", href: "courses/04-linear-algebra-numerical-methods/labs/iterative.html", publication: "available" },
  { courseId: "04", title: "Least squares", href: "courses/04-linear-algebra-numerical-methods/labs/least-squares.html", publication: "available" },
  { courseId: "04", title: "Modes", href: "courses/04-linear-algebra-numerical-methods/labs/modal.html", publication: "available" },
  { courseId: "04", title: "Multiplication", href: "courses/04-linear-algebra-numerical-methods/labs/multiply.html", publication: "available" },
  { courseId: "04", title: "Pivoting", href: "courses/04-linear-algebra-numerical-methods/labs/pivoting.html", publication: "available" },
  { courseId: "04", title: "QR", href: "courses/04-linear-algebra-numerical-methods/labs/qr.html", publication: "available" },
  { courseId: "04", title: "Quadrature", href: "courses/04-linear-algebra-numerical-methods/labs/quadrature.html", publication: "available" },
  { courseId: "04", title: "SVD", href: "courses/04-linear-algebra-numerical-methods/labs/svd.html", publication: "available" },
  { courseId: "05", title: "Axial bar", href: "courses/05-statics-structural-mechanics/labs/axial.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Bending", href: "courses/05-statics-structural-mechanics/labs/bending.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Deflection", href: "courses/05-statics-structural-mechanics/labs/deflection.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Distributed load", href: "courses/05-statics-structural-mechanics/labs/distributed.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Equilibrium", href: "courses/05-statics-structural-mechanics/labs/equilibrium.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Free-body diagram", href: "courses/05-statics-structural-mechanics/labs/fbd.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Frame", href: "courses/05-statics-structural-mechanics/labs/frame.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Joints", href: "courses/05-statics-structural-mechanics/labs/joints.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Section", href: "courses/05-statics-structural-mechanics/labs/section.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Sections", href: "courses/05-statics-structural-mechanics/labs/sections.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Shear and moment", href: "courses/05-statics-structural-mechanics/labs/shear-moment.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Supports", href: "courses/05-statics-structural-mechanics/labs/supports.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Torsion", href: "courses/05-statics-structural-mechanics/labs/torsion.html", publication: "available", home: "linked" },
  { courseId: "05", title: "Buckling", href: "courses/05-statics-structural-mechanics/labs/buckling.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Coordinates", href: "courses/06-computational-geometry/labs/coordinates.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Transforms", href: "courses/06-computational-geometry/labs/transforms.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Intersection", href: "courses/06-computational-geometry/labs/intersection.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Curves", href: "courses/06-computational-geometry/labs/curves.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Curvature", href: "courses/06-computational-geometry/labs/curvature.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Surfaces", href: "courses/06-computational-geometry/labs/surfaces.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Normals", href: "courses/06-computational-geometry/labs/normals.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Arch", href: "courses/06-computational-geometry/labs/arch.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Topology", href: "courses/06-computational-geometry/labs/topology.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Quality", href: "courses/06-computational-geometry/labs/quality.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Gmsh", href: "courses/06-computational-geometry/labs/gmsh.html", publication: "available", home: "linked" },
  { courseId: "06", title: "Shell", href: "courses/06-computational-geometry/labs/shell.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Continuous and discrete", href: "courses/07-finite-element-methods/labs/discrete.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Shape functions", href: "courses/07-finite-element-methods/labs/shape.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Bar stiffness", href: "courses/07-finite-element-methods/labs/stiffness.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Assembly", href: "courses/07-finite-element-methods/labs/assembly.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Boundary conditions", href: "courses/07-finite-element-methods/labs/boundary.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Truss", href: "courses/07-finite-element-methods/labs/truss.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Beam element", href: "courses/07-finite-element-methods/labs/beam.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Quadrature", href: "courses/07-finite-element-methods/labs/quadrature.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Plane stress", href: "courses/07-finite-element-methods/labs/constitutive.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Constant-strain triangle", href: "courses/07-finite-element-methods/labs/cst.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Mesh", href: "courses/07-finite-element-methods/labs/mesh.html", publication: "available", home: "linked" },
  { courseId: "07", title: "Convergence", href: "courses/07-finite-element-methods/labs/convergence.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Solver workflow", href: "courses/08-structural-simulation/labs/workflow.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Element selection", href: "courses/08-structural-simulation/labs/elements.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Input deck", href: "courses/08-structural-simulation/labs/deck.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Bar and truss", href: "courses/08-structural-simulation/labs/truss.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Beam reactions", href: "courses/08-structural-simulation/labs/beam.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Shell idealisation", href: "courses/08-structural-simulation/labs/shell.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Euler load", href: "courses/08-structural-simulation/labs/buckle.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Newton residual", href: "courses/08-structural-simulation/labs/nonlinear.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Result fields", href: "courses/08-structural-simulation/labs/fields.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Model builder", href: "courses/08-structural-simulation/labs/builder.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Hysteresis", href: "courses/08-structural-simulation/labs/hysteresis.html", publication: "available", home: "linked" },
  { courseId: "08", title: "Modal response", href: "courses/08-structural-simulation/labs/modal.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Free vibration", href: "courses/09-structural-dynamics/labs/free.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Damping ratio", href: "courses/09-structural-dynamics/labs/damping.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Resonance", href: "courses/09-structural-dynamics/labs/resonance.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Base excitation", href: "courses/09-structural-dynamics/labs/base.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Response spectrum", href: "courses/09-structural-dynamics/labs/spectrum.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Ground-motion signal", href: "courses/09-structural-dynamics/labs/signal.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Two degrees of freedom", href: "courses/09-structural-dynamics/labs/twodof.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Mode shapes", href: "courses/09-structural-dynamics/labs/modes.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Modal participation", href: "courses/09-structural-dynamics/labs/participation.html", publication: "available", home: "linked" },
  { courseId: "09", title: "SRSS and CQC", href: "courses/09-structural-dynamics/labs/combination.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Rayleigh damping", href: "courses/09-structural-dynamics/labs/rayleigh.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Newmark step", href: "courses/09-structural-dynamics/labs/newmark.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Hysteresis loop", href: "courses/09-structural-dynamics/labs/hysteresis.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Time-step error", href: "courses/09-structural-dynamics/labs/timestep.html", publication: "available", home: "linked" },
  { courseId: "09", title: "OpenSeesPy oscillator", href: "courses/09-structural-dynamics/labs/opensees.html", publication: "available", home: "linked" },
  { courseId: "09", title: "Diaphragm idealisation", href: "courses/09-structural-dynamics/labs/diaphragm.html", publication: "available", home: "linked" },
]);

export const RESEARCH = Object.freeze([
  { title: "Diaphragm nonlinear seismic verification", publication: "planned" },
  { title: "ShellBench whole-building embodied carbon", publication: "planned" },
  { title: "ShellForm form-finding and shell stability", publication: "planned" },
  { title: "Ribs versus optimised thickness", publication: "planned" },
  { title: "Diagrid seismic optimisation", publication: "planned" },
  { title: "NiTi constitutive modelling", publication: "planned" },
  { title: "Pavement mechanics and carbon assessment", publication: "planned" },
]);

export function courseById(id) {
  return COURSES.find((course) => course.id === id) || null;
}

export function courseFromPath(pathname) {
  const path = String(pathname).replace(/\\/g, "/");
  return COURSES.find((course) => path.includes(`/${course.folder}/`)) || null;
}

export function lessonById(course, id) {
  return course?.lessons.find((item) => item.id === id) || null;
}

export function previousLesson(course, lessonId) {
  const index = course.lessons.findIndex((item) => item.id === lessonId);
  if (index <= 0) return null;
  return course.lessons[index - 1];
}

export function courseHref(course) {
  return `courses/${course.folder}/index.html`;
}

export function lessonHref(course, item) {
  return `courses/${course.folder}/lessons/${item.file}`;
}

export function siteRootFromPath(pathname) {
  const path = String(pathname).replace(/\\/g, "/");
  if (path.includes("/lessons/") || path.includes("/labs/")) return "../../../";
  if (path.includes("/courses/")) return "../../";
  return "";
}

export function listedCourses(linkCourse05) {
  return COURSES.filter((course) => course.publication === "available" && (course.home !== "linked" || linkCourse05));
}

export function listedPathways(linkCourse05) {
  return PATHWAYS.map((item) => {
    if (item.home === "linked" && !linkCourse05) {
      return { id: item.id, title: item.title, publication: "planned" };
    }
    return item;
  });
}

export function listedLabs(linkCourse05) {
  return LABS.filter((item) => item.home !== "linked" || linkCourse05);
}
