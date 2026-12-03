# Educational shell project

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

This is the file a student finishes with. It is a geometry package for a later structural course. It is not that analysis, and it is not a ShellForm model.

## Order of work

1. Start from the equation in lesson 06 and lesson 15.

   y = 1.2 (1 - (x/4)^2) (1 - (z/3)^2) metres, with y upward.

2. Read `parameters.json`. Those values are the design record: rise, half-spans, and the two division pairs.

3. From the course directory, run:

   ```bash
   python project/shell_study.py
   ```

   The script writes `geometry_report.json`, `shell-coarse.msh`, and `shell-fine.msh` beside itself.

4. Inspect the report. Crown height 1.2 m. Bezier centre (0, 4.8, 0) m, which is 4h and not the crown. Coarse mesh: 20 nodes, 24 triangles, smallest plan Jacobian 4 m^2, smallest angle 41.42 degrees, largest edge aspect ratio 1.511. Fine mesh: 63 nodes, 96 triangles, smallest plan Jacobian 1 m^2, smallest angle 39.76 degrees, largest aspect ratio 1.563. Chord gaps 0.075 m and 0.01875 m. The finer mesh is closer to the curve and its worst triangle is not better.

5. Open `shell-coarse.msh`. Confirm MeshFormat 4.1, physical name `shell`, 20 nodes, and element type 2. Tags in the file start at 1.

6. If Gmsh is installed, mesh the same surface from the nine control points:

   ```bash
   python exercises/gmsh_shell.py --write
   ```

   The check is the height error against the equation, below 1e-8 m in the course test. The node count is whatever that Gmsh build produces. Do not copy it into the report as a locked number. `gmsh-shell.msh` stays on your machine.

7. Say what the package does not contain: no material, no thickness, no load, no support, and no stiffness. A physical group is a label.

Defend the choices orally using `../oral.html`. A browser mark is not that defence.
