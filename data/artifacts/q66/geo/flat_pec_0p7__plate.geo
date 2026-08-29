Mesh.MshFileVersion = 2.2;
Point(1) = {0, 0, 0.0, 1.0};
Point(2) = {0.0028, 0, 0.0, 1.0};
Line(1)  = {1, 2};
Transfinite Line{1} = 9;
Extrude {0, 0.0007, 0} { Line{1}; Layers{2}; }
