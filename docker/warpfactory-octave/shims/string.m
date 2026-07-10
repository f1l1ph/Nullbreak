function s = string(x)
  % Octave shim: approximate MATLAB string() as char arrays.
  if ischar(x); s = x; else; s = char(x); end
end
