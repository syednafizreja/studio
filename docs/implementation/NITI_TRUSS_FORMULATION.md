# Nonlinear truss formulation

The reference structure is a pin-jointed braced truss. It is not a moment-resisting frame.

Nodes, in millimetres: 1 at (0, 0), 2 at (4000, 0), 3 at (0, 3000), 4 at (4000, 3000). Both base nodes are fixed in both directions. The top-right horizontal displacement is imposed. The free degrees of freedom are node 3 horizontal, node 3 vertical, and node 4 vertical.

Members:

- left column, nodes 1 to 3, elastic, E = 200000 MPa, area 2000 mm squared
- right column, nodes 2 to 4, elastic, same properties
- top chord, nodes 3 to 4, elastic, same properties
- diagonal brace, nodes 1 to 4, NiTi, area 100 mm squared

Units are newtons, millimetres, and megapascals. Strain is dimensionless.

For a member with original direction cosines nx and ny and original length L,

```
B = [-nx, -ny, nx, ny]
strain = B · u_e / L
f_int = A * stress * B
K_e = (A * tangent / L) * B^T B
```

The diagonal has nx = 0.8, ny = 0.6, and L = 5000 mm. The direction cosines are not updated. This is material nonlinearity with linear geometry.

The brace stress and tangent come from `niti_update`, starting from the committed signed martensite fraction. The elastic bars use stress = E * strain and tangent = E.

The elastic free block at the unloaded start has determinant 1781617777777778. The structure is not a mechanism.

OpenSees v3.8.0 `Truss::computeCurrentStrain` uses the same original direction cosines and the original length. The stock truss element is the matching kinematic model. `corotTruss` is not used.
