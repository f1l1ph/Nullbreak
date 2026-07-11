% test_shims.m — explicit unit tests for the WF Octave compatibility shims.
% Run: octave --no-gui test_shims.m   (inside nullbreak/octave-warpfactory)
% Exits nonzero on any failure; prints PASS lines otherwise. These shims were
% previously validated only implicitly (through the full WF pipeline anchors);
% an upstream PR needs direct, minimal evidence per function.
addpath('/opt/warpfactory-octave-shims');
failures = 0;

function ok = approx(a, b, tol)
  ok = all(abs(a(:) - b(:)) <= tol);
end

% --- string(): char passthrough + numeric conversion
assert(strcmp(string('abc'), 'abc')); disp('PASS string(char)');
assert(strcmp(string(42), char(42)));  disp('PASS string(numeric->char)');

% --- gpuArray()/gather()/isgpuarray(): identity semantics, never-GPU
x = magic(4);
assert(isequal(gpuArray(x), x)); disp('PASS gpuArray identity');
assert(isequal(gather(x), x));   disp('PASS gather identity');
assert(~isgpuarray(x));          disp('PASS isgpuarray false');

% --- pagemtimes(): page-wise matmul incl. transpose op, vs explicit loops
A = reshape(1:24, 2, 3, 4); B = reshape(24:-1:1, 3, 2, 4);
C = pagemtimes(A, B);
for p = 1:4
  assert(approx(C(:,:,p), A(:,:,p)*B(:,:,p), 1e-12));
end
disp('PASS pagemtimes plain');
Ct = pagemtimes(A, 'transpose', A, 'none');   % per page: A.'(3x2) * A(2x3) = 3x3
for p = 1:4
  assert(approx(Ct(:,:,p), A(:,:,p).'*A(:,:,p), 1e-12));
end
disp('PASS pagemtimes transpose');

% --- smooth(): MATLAB semantics — column return, default span 5, shrinking
% ends, even span reduced, fractional span, linear-ramp invariance
r = smooth((1:7)');
assert(iscolumn(r) && approx(r, (1:7)', 1e-12)); disp('PASS smooth ramp/default');
r2 = smooth([1 2 6 2 1], 3);            % row input -> column output
assert(iscolumn(r2) && approx(r2, [1;3;10/3;3;1], 1e-12)); disp('PASS smooth span3+ends');
assert(approx(smooth((1:9)', 6), smooth((1:9)', 5), 1e-12)); disp('PASS smooth even->odd');
y = rand(100,1);
assert(approx(smooth(y, 0.05), smooth(y, 5), 1e-12)); disp('PASS smooth fractional span');

disp('ALL SHIM TESTS PASS');
