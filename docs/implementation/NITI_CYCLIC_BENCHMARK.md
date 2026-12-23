# Cyclic structural benchmark

The roof protocol is 0, +120 mm, 0, -120 mm, 0, +120 mm, 0, with six equal stations on each leg. The history has 37 accepted stations, including the start.

The amplitude is large enough to pass the forward threshold and to reverse. On the classroom parameters the peak absolute brace strain is 0.01917888751101552 and the peak absolute signed fraction is 0.15674311758729587. Both the forward tangent 1133.6032388663969 MPa and the reverse tangent appear in the accepted history.

At the first +120 mm station:

- base shear 31277.761458488865 N
- brace strain 0.01917888751101552
- brace stress 390.9720182311108 MPa
- signed fraction 0.15674311758729587
- brace force 39097.20182311108 N

The base shear is the horizontal force applied to node 4. The brace force is the axial force in the diagonal. They are different quantities.

Assumptions: pin joints, linear geometry, elastic columns and chord, one-dimensional isothermal rate-independent brace, displacement control. The model does not include geometric nonlinearity, temperature, rate, fatigue, or degradation.

A second geometry uses a 5000 mm by 3000 mm bay and a brace area of 150 mm squared, with a 100 mm roof amplitude. It is a different length and a different area, not a second material law.

The same two models were run in the OpenSees Tcl interpreter built from v3.8.0 with `NiTiSuperelastic` registered. The interpreter banner was `Version 3.8.0 64-Bit (6e55293513192aa05c7e1205e66a5a1a1ed088c4)`. On the classroom protocol the worst absolute differences against the Python reference were roof 2.273737e-13 mm, base shear 4.888643e-07 N, brace stress 1.477929e-12 MPa, brace strain 4.510281e-17, signed fraction 6.938894e-16, tangent 0 MPa, and brace force 1.491571e-10 N. The wider bay also passed the same comparison. This is solver agreement on a teaching model. It is not an experimental validation.
