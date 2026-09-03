#!/usr/bin/env python3
"""S1-B VDB payload/closed-form debug dump (runs AFTER S1-A frees the container).

Dumps every quantity feeding the S1 payload + bsec computations for the
SCALED_PARAMS config, so the payload_cells=0 / bsec_l2 failure can be
localized (comov vs quiet vs shift extraction vs metric block).
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

import ignition.driver as drv  # noqa: E402
from ignition.metrics.families import FAMILIES  # noqa: E402

SCALED_PARAMS = {"R_v": 9.0, "sig_v": 1.0, "amp_v": 3.0,
                 "Rp_frac": 0.30, "sigp_v": 0.85}
VDB = FAMILIES["vdb_pocket"]

EXTRA = r"""
% ---------------- S1-B debug block (extra_out) ----------------
fprintf('==== DEBUG ====\n');
fprintf('t00: min=%.6e max=%.6e nans=%d infs=%d\n', ...
    min(T00(:)), max(T00(:)), sum(isnan(T00(:))), sum(isinf(T00(:))));
fprintf('detg: min=%.6e max=%.6e leq0=%d\n', min(detg(:)), max(detg(:)), sum(detg(:)<=0));
fprintf('g01: min=%.6e max=%.6e n_leq_m95v=%d\n', min(g01(:)), max(g01(:)), sum(g01(:) <= -0.95*v));
fprintf('bux: min=%.6e max=%.6e n_leq_m95v=%d\n', min(bux(:)), max(bux(:)), sum(bux(:) <= -0.95*v));
fprintf('buy: min=%.6e max=%.6e  buz: min=%.6e max=%.6e\n', min(buy(:)), max(buy(:)), min(buz(:)), max(buz(:)));
fprintf('comov=%d quiet=%d pay=%d\n', sum(comov(:)), sum(quiet(:)), sum(pay(:)));
fprintf('sqg: min=%.6e max=%.6e\n', min(sqg(:)), max(sqg(:)));
fprintf('neck_cells=%d wall_cells=%d\n', out.neck_cells, out.wall_cells);
% B / f / T00 along the +x axis (through pocket centre), 10 samples:
fprintf('axis: r(m) B f T00\n');
for ii=1:10
    i3 = round((Ns+1)/2); j3 = round((Ns+1)/2);
    k3 = 1 + round((ii-1)*(Ns-1)/9);
    x = k3*gs - wc(4); y = (j3*gs - wc(3)); z = (i3*gs - wc(2));
    rr = sqrt(x^2+y^2+z^2);
    fs_ = shapeFunction_Alcubierre(rr, R_v, sig_v);
    BB = 1 + amp_v*0.5*(1 - tanh(sigp_v*(rr - Rp_frac*R_v)));
    fprintf('  %.3f %.4f %.4f %.4e\n', rr, BB, fs_, T00(i3,j3,k3));
end
out.debug_done = 1;
"""


def main() -> int:
    params = {"Ns": 33, "gridScale": 30.0 / 32, "v": 0.1, **SCALED_PARAMS}
    res = drv.evaluate_custom_metric_s1(
        "vdb_pocket", VDB.code, params, timeout=1800, extra_out=EXTRA)
    print(json.dumps(res, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
