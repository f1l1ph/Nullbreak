Mesh.MshFileVersion = 2.2;
Point(1) = {0.0, 0, 0.0035, 1.0};
Point(2) = {0.00175, 0, 0.0035, 1.0};
Point(3) = {0.00175, 0, 0.0007000000000000002, 1.0};
Point(4) = {0.0024500000000000004, 0, 0.0007000000000000002, 1.0};
Point(5) = {0.0024500000000000004, 0, 0.0035, 1.0};
Point(6) = {0.0028, 0, 0.0035, 1.0};
Line(1) = {1, 2};
Transfinite Line{1} = 3;
Line(2) = {2, 3};
Transfinite Line{2} = 5;
Line(3) = {3, 4};
Transfinite Line{3} = 2;
Line(4) = {4, 5};
Transfinite Line{4} = 5;
Line(5) = {5, 6};
Transfinite Line{5} = 2;
Extrude {0, 0.0007, 0} { Line{1,2,3,4,5}; Layers{1}; }
