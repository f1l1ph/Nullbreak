function yy = smooth(y, span)
  % Octave shim for MATLAB's smooth(y[,span]) moving-average smoother
  % (Curve Fitting Toolbox), faithful to the documented semantics:
  %   - default span = 5
  %   - span < 1 means a fraction of the number of points
  %   - span is floored to an integer; even spans are reduced by 1
  %   - endpoints use shrinking symmetric windows:
  %       yy(1) = y(1), yy(2) = mean(y(1:3)), yy(k) = mean over
  %       min(span, 2k-1, 2(N-k)+1) centred points
  %   - the result is always a COLUMN vector (callers transpose as needed)
  % Vectorized via cumsum (O(N)) — Warp Factory calls this on 1e5-sample
  % radial profiles ten times per metric build, so a per-point loop is too
  % slow in interpreted Octave.
  if nargin < 2
    span = 5;
  end
  y = y(:);
  n = numel(y);
  if span < 1
    span = round(span * n);
  end
  span = floor(span);
  if mod(span, 2) == 0
    span = span - 1;
  end
  span = max(1, min(span, 2*floor((n-1)/2) + 1));
  if span == 1 || n < 3
    yy = y;
    return
  end

  h = (span - 1) / 2;                 % half-window
  cs = cumsum([0; y]);
  yy = zeros(n, 1);
  % interior: full centred window
  idx = (1+h):(n-h);
  yy(idx) = (cs(idx + h + 1) - cs(idx - h)) / span;
  % edges: shrinking symmetric windows (window 2k-1 at distance k from end)
  for k = 1:h
    yy(k)       = (cs(2*k) - cs(1)) / (2*k - 1);          % mean(y(1:2k-1))
    yy(n+1-k)   = (cs(n+1) - cs(n+1 - (2*k-1))) / (2*k - 1);
  end
end
