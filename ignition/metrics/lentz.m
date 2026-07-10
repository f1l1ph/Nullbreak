%% Lentz soliton metric (2021) -- pointer to the Warp Factory source of truth
%
% NULLBREAK does NOT re-implement the Lentz metric here. The verified
% constructor lives in Warp Factory and is what the R3 test + ignition/driver.py
% actually call inside the nullbreak/octave-warpfactory image:
%
%   /opt/warp-factory/Metrics/Lentz/metricGet_Lentz.m
%
% Signature (confirmed empirically):
%   metric = metricGet_Lentz(gridSize, worldCenter, v, scale, gridScale)
%     scale : soliton template size in metres (default max(gridSize(2:4))/7)
%
% The shift vector is a PIECEWISE-CONSTANT template (getWarpFactorByRegion):
% (beta^x, beta^y) take discrete values (0, +/-0.5, +/-1, -2, ...) over polygonal
% regions in the (x,y) plane. Because the template is discontinuous, its
% finite-difference derivatives spike at the region boundaries and the
% energy-condition violation magnitude does NOT converge with grid resolution
% (it grows) -- only its presence is robust.
%
% CONTESTED PHYSICS (firewall F3/F4): Lentz (2021, CQG) claimed a positive-
% energy soliton. Helmerich et al. 2024 (arXiv:2404.03095, the Warp Factory
% paper) re-solved the full stress-energy numerically and found energy-condition
% violations. R3 REPRODUCES the Warp Factory result: NEC and WEC are violated
% (strongly negative) with genuine negative energy density present. We do NOT
% present the positive-energy claim as settled.
%
% Always run with tryGPU = 0 in this container (no GPU; GPU paths are shimmed).
