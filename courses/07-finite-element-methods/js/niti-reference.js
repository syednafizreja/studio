/* Stored reference. Regenerate from academy_materials.brace_truss.run_cyclic. */
export const NITI_REFERENCE = {
  "label": "Stored reference from the linear NiTi truss. This page does not run OpenSees or C++.",
  "units": {
    "force": "N",
    "length": "mm",
    "stress": "MPa",
    "energy": "N*mm"
  },
  "assumptions": [
    "geometrically linear truss",
    "pin joints",
    "one-dimensional isothermal rate-independent NiTi brace",
    "linear-elastic chord and columns",
    "displacement control of the top-right horizontal degree of freedom",
    "no fatigue, temperature, or cyclic degradation"
  ],
  "nodes": {
    "1": [
      0.0,
      0.0
    ],
    "2": [
      4000.0,
      0.0
    ],
    "3": [
      0.0,
      3000.0
    ],
    "4": [
      4000.0,
      3000.0
    ]
  },
  "members": [
    {
      "name": "left",
      "i": 1,
      "j": 3,
      "niti": false
    },
    {
      "name": "right",
      "i": 2,
      "j": 4,
      "niti": false
    },
    {
      "name": "chord",
      "i": 3,
      "j": 4,
      "niti": false
    },
    {
      "name": "brace",
      "i": 1,
      "j": 4,
      "niti": true
    }
  ],
  "steps": [
    {
      "step": 0,
      "roof_mm": 0.0,
      "base_shear_N": 0.0,
      "brace_strain": 0.0,
      "brace_stress_MPa": 0.0,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [],
      "iterations": 0
    },
    {
      "step": 1,
      "roof_mm": 20.0,
      "base_shear_N": 10217.929272770816,
      "brace_strain": 0.0031931028977408796,
      "brace_stress_MPa": 127.72411590963519,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        0.0
      ],
      "iterations": 1
    },
    {
      "step": 2,
      "roof_mm": 40.0,
      "base_shear_N": 20435.858545541632,
      "brace_strain": 0.006386205795481759,
      "brace_stress_MPa": 255.44823181927038,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 3,
      "roof_mm": 60.0,
      "base_shear_N": 30407.207461632308,
      "brace_strain": 0.009579475134963399,
      "brace_stress_MPa": 380.0900932704038,
      "brace_z": 0.0012870467200550345,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000013.9836972384,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 4,
      "roof_mm": 80.0,
      "base_shear_N": 30697.392127251154,
      "brace_strain": 0.012779279260314105,
      "brace_stress_MPa": 383.71740159063944,
      "brace_z": 0.05310573700913531,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 5,
      "roof_mm": 100.0,
      "base_shear_N": 30987.576792870008,
      "brace_strain": 0.015979083385664814,
      "brace_stress_MPa": 387.3447099108751,
      "brace_z": 0.1049244272982156,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 6,
      "roof_mm": 120.0,
      "base_shear_N": 31277.761458488865,
      "brace_strain": 0.01917888751101552,
      "brace_stress_MPa": 390.9720182311108,
      "brace_z": 0.15674311758729587,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        7.275957614183426e-12
      ],
      "iterations": 1
    },
    {
      "step": 7,
      "roof_mm": 100.0,
      "base_shear_N": 21059.83218571804,
      "brace_strain": 0.01598578461327464,
      "brace_stress_MPa": 263.2479023214755,
      "brace_z": 0.15674311758729587,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        0.0
      ],
      "iterations": 1
    },
    {
      "step": 8,
      "roof_mm": 80.0,
      "base_shear_N": 10841.902912947233,
      "brace_strain": 0.012792681715533761,
      "brace_stress_MPa": 135.5237864118404,
      "brace_z": 0.15674311758729587,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 9,
      "roof_mm": 60.0,
      "base_shear_N": 9420.63789455479,
      "brace_strain": 0.009593641069421175,
      "brace_stress_MPa": 117.75797368193487,
      "brace_z": 0.11082819545621339,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.28409645,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 10,
      "roof_mm": 40.0,
      "base_shear_N": 9130.453228935947,
      "brace_strain": 0.0063938369440704685,
      "brace_stress_MPa": 114.13066536169933,
      "brace_z": 0.05900950516713309,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 11,
      "roof_mm": 20.0,
      "base_shear_N": 8840.268563317097,
      "brace_strain": 0.003194032818719761,
      "brace_stress_MPa": 110.50335704146372,
      "brace_z": 0.007190814878052808,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 12,
      "roof_mm": 0.0,
      "base_shear_N": -2.6645352591003757e-15,
      "brace_strain": -8.326672684688673e-22,
      "brace_stress_MPa": -3.3306690738754695e-17,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000011.0373898807,
        9.271842552986225e-13
      ],
      "iterations": 1
    },
    {
      "step": 13,
      "roof_mm": -20.0,
      "base_shear_N": -10217.929272770816,
      "brace_strain": -0.0031931028977408796,
      "brace_stress_MPa": -127.72411590963519,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        0.0
      ],
      "iterations": 1
    },
    {
      "step": 14,
      "roof_mm": -40.0,
      "base_shear_N": -20435.858545541632,
      "brace_strain": -0.006386205795481759,
      "brace_stress_MPa": -255.44823181927038,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 15,
      "roof_mm": -60.0,
      "base_shear_N": -30407.207461632308,
      "brace_strain": -0.009579475134963399,
      "brace_stress_MPa": -380.0900932704038,
      "brace_z": -0.0012870467200550345,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000013.9836972384,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 16,
      "roof_mm": -80.0,
      "base_shear_N": -30697.392127251154,
      "brace_strain": -0.012779279260314105,
      "brace_stress_MPa": -383.71740159063944,
      "brace_z": -0.05310573700913531,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 17,
      "roof_mm": -100.0,
      "base_shear_N": -30987.576792870008,
      "brace_strain": -0.015979083385664814,
      "brace_stress_MPa": -387.3447099108751,
      "brace_z": -0.1049244272982156,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 18,
      "roof_mm": -120.0,
      "base_shear_N": -31277.761458488865,
      "brace_strain": -0.01917888751101552,
      "brace_stress_MPa": -390.9720182311108,
      "brace_z": -0.15674311758729587,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        7.275957614183426e-12
      ],
      "iterations": 1
    },
    {
      "step": 19,
      "roof_mm": -100.0,
      "base_shear_N": -21059.83218571804,
      "brace_strain": -0.01598578461327464,
      "brace_stress_MPa": -263.2479023214755,
      "brace_z": -0.15674311758729587,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        0.0
      ],
      "iterations": 1
    },
    {
      "step": 20,
      "roof_mm": -80.0,
      "base_shear_N": -10841.902912947233,
      "brace_strain": -0.012792681715533761,
      "brace_stress_MPa": -135.5237864118404,
      "brace_z": -0.15674311758729587,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 21,
      "roof_mm": -60.0,
      "base_shear_N": -9420.63789455479,
      "brace_strain": -0.009593641069421175,
      "brace_stress_MPa": -117.75797368193487,
      "brace_z": -0.11082819545621339,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.28409645,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 22,
      "roof_mm": -40.0,
      "base_shear_N": -9130.453228935947,
      "brace_strain": -0.0063938369440704685,
      "brace_stress_MPa": -114.13066536169933,
      "brace_z": -0.05900950516713309,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 23,
      "roof_mm": -20.0,
      "base_shear_N": -8840.268563317097,
      "brace_strain": -0.003194032818719761,
      "brace_stress_MPa": -110.50335704146372,
      "brace_z": -0.007190814878052808,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 24,
      "roof_mm": 0.0,
      "base_shear_N": 2.6645352591003757e-15,
      "brace_strain": 8.326672684688673e-22,
      "brace_stress_MPa": 3.3306690738754695e-17,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000011.0373898807,
        9.271842552986225e-13
      ],
      "iterations": 1
    },
    {
      "step": 25,
      "roof_mm": 20.0,
      "base_shear_N": 10217.929272770816,
      "brace_strain": 0.0031931028977408796,
      "brace_stress_MPa": 127.72411590963519,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        0.0
      ],
      "iterations": 1
    },
    {
      "step": 26,
      "roof_mm": 40.0,
      "base_shear_N": 20435.858545541632,
      "brace_strain": 0.006386205795481759,
      "brace_stress_MPa": 255.44823181927038,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 27,
      "roof_mm": 60.0,
      "base_shear_N": 30407.207461632308,
      "brace_strain": 0.009579475134963399,
      "brace_stress_MPa": 380.0900932704038,
      "brace_z": 0.0012870467200550345,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000013.9836972384,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 28,
      "roof_mm": 80.0,
      "base_shear_N": 30697.392127251154,
      "brace_strain": 0.012779279260314105,
      "brace_stress_MPa": 383.71740159063944,
      "brace_z": 0.05310573700913531,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 29,
      "roof_mm": 100.0,
      "base_shear_N": 30987.576792870008,
      "brace_strain": 0.015979083385664814,
      "brace_stress_MPa": 387.3447099108751,
      "brace_z": 0.1049244272982156,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        3.637978807091713e-12
      ],
      "iterations": 1
    },
    {
      "step": 30,
      "roof_mm": 120.0,
      "base_shear_N": 31277.761458488865,
      "brace_strain": 0.01917888751101552,
      "brace_stress_MPa": 390.9720182311108,
      "brace_z": 0.15674311758729587,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        7.275957614183426e-12
      ],
      "iterations": 1
    },
    {
      "step": 31,
      "roof_mm": 100.0,
      "base_shear_N": 21059.83218571804,
      "brace_strain": 0.01598578461327464,
      "brace_stress_MPa": 263.2479023214755,
      "brace_z": 0.15674311758729587,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        0.0
      ],
      "iterations": 1
    },
    {
      "step": 32,
      "roof_mm": 80.0,
      "base_shear_N": 10841.902912947233,
      "brace_strain": 0.012792681715533761,
      "brace_stress_MPa": 135.5237864118404,
      "brace_z": 0.15674311758729587,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000014.7455456422,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 33,
      "roof_mm": 60.0,
      "base_shear_N": 9420.63789455479,
      "brace_strain": 0.009593641069421175,
      "brace_stress_MPa": 117.75797368193487,
      "brace_z": 0.11082819545621339,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.28409645,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 34,
      "roof_mm": 40.0,
      "base_shear_N": 9130.453228935947,
      "brace_strain": 0.0063938369440704685,
      "brace_stress_MPa": 114.13066536169933,
      "brace_z": 0.05900950516713309,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 35,
      "roof_mm": 20.0,
      "base_shear_N": 8840.268563317097,
      "brace_strain": 0.003194032818719761,
      "brace_stress_MPa": 110.50335704146372,
      "brace_z": 0.007190814878052808,
      "brace_tangent_MPa": 1133.6032388663969,
      "residual_history_N": [
        2000000.0118430788,
        9.094947017729282e-13
      ],
      "iterations": 1
    },
    {
      "step": 36,
      "roof_mm": 0.0,
      "base_shear_N": -2.6645352591003757e-15,
      "brace_strain": -8.326672684688673e-22,
      "brace_stress_MPa": -3.3306690738754695e-17,
      "brace_z": 0.0,
      "brace_tangent_MPa": 40000.0,
      "residual_history_N": [
        2000011.0373898807,
        9.271842552986225e-13
      ],
      "iterations": 1
    }
  ],
  "energy_J": {
    "closed_structural": 3807.1721648755674,
    "closed_brace": 3807.172164875569,
    "closed_elastic": 0.0,
    "peak_structural": 2767.696898586207,
    "peak_brace": 2765.6333004791713,
    "peak_elastic": 2.0635981070362033
  }
};
