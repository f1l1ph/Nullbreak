Mesh.MshFileVersion = 2.2;
Point(1) = {0.0, 0, 0.0, 1.0};
Point(2) = {0.00035, 0, 0.0, 1.0};
Point(3) = {0.00035, 0, 0.0014, 1.0};
Point(4) = {0.0010499999999999997, 0, 0.0014, 1.0};
Point(5) = {0.0010499999999999997, 0, 0.0, 1.0};
Point(6) = {0.0028, 0, 0.0, 1.0};
Line(1) = {1, 2};
Transfinite Line{1} = 2;
Line(2) = {2, 3};
Transfinite Line{2} = 5;
Line(3) = {3, 4};
Transfinite Line{3} = 3;
Line(4) = {4, 5};
Transfinite Line{4} = 5;
Line(5) = {5, 6};
Transfinite Line{5} = 6;
Extrude {0, 0.0007, 0} { Line{1,2,3,4,5}; Layers{2}; }
