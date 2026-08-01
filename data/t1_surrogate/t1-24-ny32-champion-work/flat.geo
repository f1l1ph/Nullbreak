Mesh.MshFileVersion = 2.2;
lam=0.05; Ny=64; Ly=0.1; Nx=3; Lx=0.1;
pi=3.14159265358979;
For j In {0:Ny}
  y=j*Ly/Ny;
  Point(1+j)={0, y, (0.0)*Sin(2*pi*y/lam), 1.0};
EndFor
For j In {0:Ny-1}
  Line(1+j)={1+j,2+j};
EndFor
Extrude {Lx,0,0}{ Line{1:Ny}; Layers{Nx}; }
