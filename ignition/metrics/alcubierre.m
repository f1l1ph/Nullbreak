%% Alcubierre metric (1994) -- pointer to the Warp Factory source of truth
%
% NULLBREAK does NOT re-implement the Alcubierre metric here. The verified
% constructor lives in Warp Factory and is what the R3 test + ignition/driver.py
% actually call inside the nullbreak/octave-warpfactory image:
%
%   /opt/warp-factory/Metrics/Alcubierre/metricGet_Alcubierre.m
%
% Signature (confirmed empirically):
%   metric = metricGet_Alcubierre(gridSize, worldCenter, v, R, sigma, gridScale)
%     gridSize/worldCenter : 1x4 [t,x,y,z]
%     v                    : speed in units of c (shift beta^x = -v f)
%     R                    : bubble radius
%     sigma                : wall thickness parameter
%     gridScale            : 1x4 grid step (default [1,1,1,1])
%
% Shape function (WF, Alcubierre 1994):
%   f(r) = (tanh(sigma*(R+r)) + tanh(sigma*(R-r))) / (2*tanh(R*sigma))
%
% Metric (geometrized c=1 form built by threePlusOneBuilder):
%   ds^2 = -(1 - v^2 f^2) dt^2 - 2 v f dx dt + dx^2 + dy^2 + dz^2
%
% Physics: requires NEGATIVE energy density localized in the bubble wall
% (r ~ R). Eulerian energy density has the closed form (SI):
%   rho = c^4/(8 pi G) * [ -(v^2 (y^2+z^2)/(4 r^2)) (f'(r))^2 ]  <= 0
% verified against WF's T^{00} to ~1.3% in ignition/tests/test_r3_warp_factory.py.
%
% Always run with tryGPU = 0 in this container (no GPU; GPU paths are shimmed).
