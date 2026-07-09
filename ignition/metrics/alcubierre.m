%% Alcubierre metric (1994)
% Warp bubble geometry
% ds^2 = -(v^2 f^2 - 1) dt^2 + 2 v f dx dt + dx^2 + dy^2 + dz^2
%
% Parameters:
%   R  = bubble radius
%   D  = wall thickness
%   v  = bubble velocity (subluminal: |v| < 1 in natural units)
%   k  = shape function exponent

function f = shape_function(r, R, D, k)
    f = tanh(k * (r - R) / D)^k;
end

% TODO: implement full Warp Factory integration
% This is a placeholder metric definition for the ignition module.
