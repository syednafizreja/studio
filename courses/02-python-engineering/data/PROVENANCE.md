# Classroom bar table

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The CSV files are data for that text.

`bars.csv` and `materials.csv` were written for Course 02. Every number is a classroom input for the prismatic-bar teaching model in `python/barbench.py`.

They are not measurements. They are not rows from ShellBench, the diaphragm study, the diagrid study, ShellForm, the NiTi work, or the pavement-carbon study. Do not cite them as experimental evidence.

## What each bar is

| Name | Role in the lesson |
| --- | --- |
| T1 | The worked steel tie. 2.4 m, 20 mm by 40 mm, 25 kN, Young's modulus 200 GPa. |
| T2 | An aluminium bar with a different modulus. |
| T3 | A timber bar with a larger section and a smaller modulus. |
| T4 | The same steel section as T1, with a larger force, so a grouping example has more than one steel stress. |
| T5 | A smaller steel bar, so area is not the same for every steel row. |
| T6 | The force cell is empty. Empty means the force was not supplied. It is not zero. |
| T7 | The width is negative. That is not a section. The course rejects the row. It does not take the absolute value. |
| T8 | Young's modulus is empty. Stress can still be calculated from force and area. Elongation cannot. The empty modulus stays empty. |

## Materials

Density and the classroom stress limit are looked up by material name. The limits are 250 MPa for steel, 150 MPa for aluminium, and 10 MPa for timber. They were chosen so the lessons have a clear comparison. They are not clauses from a design code. A design check would name the code, the clause, and the material grade. This table does not.

Densities are classroom values often used for carbon steel, aluminium, and a softwood. They are not measurements of these imaginary bars.

## What a later edit may not do

Filling T6 with the mean of the other forces changes the table. Filling T8 with 200 GPa because other steel rows use 200 GPa changes the table, and T8 is timber. Changing T7 from -20 to 20 hides a bad record. Those edits can be done only as a separate, labelled scenario, with the original file left as it is.
