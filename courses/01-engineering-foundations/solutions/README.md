# Solution key

Educational text CC BY 4.0, Syed Nafiz Reja Hasib. The programs are MIT.

Open this after your own attempt. The numbers are the ones the programs print. `test/foundations.test.js` checks them against `js/foundations.js`.

## Lesson 06, the 10 kN joint

Cable A rises 30 degrees above the negative horizontal. In this course that is 150 degrees from the positive x-axis, anticlockwise. Cable B rises 45 degrees above the positive horizontal, so it is 45 degrees from +x. Positive y is up. The 10 kN load is the downward force (0, -10) kN.

Horizontal equilibrium, because cos 150 degrees = -cos 30 degrees:

TA cos 30 degrees = TB cos 45 degrees

Vertical equilibrium:

TA sin 30 degrees + TB sin 45 degrees = 10

Solve by substitution, or by the two-by-two determinant in `lesson06_cable_joint.py`. To three decimal places the program gives cable A 7.321 kN and cable B 8.966 kN. Both are tension. The horizontal parts are about 6.340 kN each, in opposite directions. The vertical parts are about 3.660 kN and 6.340 kN, and they add to the 10 kN load.

A residual near zero means these two equations were solved. It does not mean a built joint is safe.

## The degrees bug

`exercises/lesson07_degrees_bug.py` calls `math.cos` on 150 and 45. Those functions expect radians. The repair is `math.radians` before `math.cos` and `math.sin`, in `lesson07_degrees_fixed.py`. A tidy printout is not a check. The check is the hand value from lesson 04, or a residual computed after the conversion.

## Mini project, the 8 kN joint

Cable A rises 40 degrees above the negative horizontal, so theta A is 140 degrees. Cable B rises 60 degrees above the positive horizontal, so theta B is 60 degrees. The load is 8 kN downward.

Assumptions. The joint is a particle. The picture is planar. The cables carry tension only. Cable weight is ignored. The supports do not move. The load is vertical. Nothing in this calculation checks the strength of a cable or a support.

The same determinant as lesson 06, with the new angles and the new load, gives cable A 4.062 kN and cable B 6.223 kN, to three decimal places. The horizontal parts cancel. The vertical parts add to 8 kN. Both signs are tension.

If your program prints a compression, the angle was measured the other way, or a sine and a cosine were swapped. Draw the components on the free-body diagram before you trust the sign.

## Practice

3500 mm is 3.5 m, because 1000 mm = 1 m.

2.5 kN is 2500 N, because 1 kN = 1000 N.

The magnitude of (3, 4, 0) kN is 5 kN, from the Pythagorean relation in three components. The zero z component does not change the size.

10 kN at 30 degrees from +x has Fx = 8.660 kN and Fy = 5.000 kN, to three decimal places.

Two cables at 45 degrees to the horizontal, one each side, holding 5 kN downward, each carry 3.536 kN. The angles from +x are 135 degrees and 45 degrees. The tensions are equal because the picture is symmetric and the load is vertical.
