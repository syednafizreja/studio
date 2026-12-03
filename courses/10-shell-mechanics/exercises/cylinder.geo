// Optional cylinder patch for Gmsh. Units are metres. Not executed by the tests.
lc = 0.5;
Point(1) = {0, 0, 4, lc};
Point(2) = {4, 0, 4, lc};
Line(1) = {1, 2};
Extrude {0, 2, 0} { Line{1}; }
Physical Surface("patch", 1) = {1};
