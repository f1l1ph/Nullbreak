function C = pagemtimes(varargin)
  % Octave shim for MATLAB's pagemtimes: page-wise matrix multiply over the
  % leading two dimensions, broadcasting over all trailing (page) dimensions.
  % Supports pagemtimes(A,B) and pagemtimes(A,opA,B,opB) with opA/opB in
  % {'none','transpose','ctranspose'}.
  if nargin == 2
    A = varargin{1}; opA = 'none'; B = varargin{2}; opB = 'none';
  elseif nargin == 4
    A = varargin{1}; opA = varargin{2}; B = varargin{3}; opB = varargin{4};
  else
    error('pagemtimes shim: expected 2 or 4 arguments, got %d', nargin);
  end
  A = apply_op(A, opA);
  B = apply_op(B, opB);
  sa = size(A); sb = size(B);
  m = sa(1); k = sa(2); n = sb(2);
  if k ~= sb(1)
    error('pagemtimes shim: inner dimensions disagree (%d vs %d)', k, sb(1));
  end
  pd = sa(3:end);              % page dimensions (assumed shared by A and B)
  if isempty(pd); pd = 1; end
  npages = prod(pd);
  A2 = reshape(A, m, k, npages);
  B2 = reshape(B, k, n, npages);
  C2 = zeros(m, n, npages);
  for p = 1:npages
    C2(:, :, p) = A2(:, :, p) * B2(:, :, p);
  end
  C = reshape(C2, [m, n, pd]);
end

function X = apply_op(X, op)
  switch lower(op)
    case 'none'
      % no-op
    case 'transpose'
      X = permute(X, [2, 1, 3:ndims(X)]);
    case 'ctranspose'
      X = conj(permute(X, [2, 1, 3:ndims(X)]));
    otherwise
      error('pagemtimes shim: unknown op "%s"', op);
  end
end
