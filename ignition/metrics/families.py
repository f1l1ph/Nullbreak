"""Parameterized warp-metric families for the T2 search (Phase 3).

Each :class:`MetricFamily` bundles a name, a bounded parameter space for
CMA-ES, a reference grid, and an Octave snippet that constructs a Warp
Factory-compatible ``metric`` struct. The snippet runs inside the driver's
custom template (:data:`ignition.driver._CUSTOM_TEMPLATE`), which provides
``Ns, gs, v, gridSize, wc, gsc`` plus one Octave variable per family parameter,
and expects ``metric`` in scope afterwards.

Families are registered in :data:`FAMILIES`; physics definitions live at the
bottom of this module. Each family documents its regression anchor — the
parameter point where it must reproduce a stock Warp Factory metric — which the
tests verify against the real container.
"""

from dataclasses import dataclass, field

from ignition.driver import evaluate_custom_metric

# Shared reference grid for all Phase-3 families: the S3 common-grid box, so
# search results and S3 comparisons live on the same footing. v is FIXED
# (subluminal transport spec; the optimizer must not win by not warping).
DEFAULT_REFERENCE = {"Ns": 25, "domain": 30.0, "v": 0.1}


@dataclass(frozen=True)
class MetricFamily:
    """A parameterized metric family evaluable by Warp Factory."""

    name: str
    bounds: dict          # ordered {param: (lo, hi)}
    code: str             # Octave snippet; leaves `metric` in scope
    doc: str              # one-paragraph physics description
    anchor: str = ""      # regression anchor (documented, tested)
    reference: dict = field(default_factory=lambda: dict(DEFAULT_REFERENCE))

    @property
    def param_names(self) -> tuple:
        return tuple(self.bounds)

    def to_physical(self, x) -> dict:
        """Map normalized coords x in [0,1]^n to physical parameters."""
        if len(x) != len(self.param_names):
            raise ValueError(
                f"{self.name}: expected {len(self.param_names)} coords, got {len(x)}"
            )
        out = {}
        for xi, name in zip(x, self.param_names):
            lo, hi = self.bounds[name]
            out[name] = lo + float(xi) * (hi - lo)
        return out

    def validate(self, params: dict) -> None:
        missing = [p for p in self.param_names if p not in params]
        if missing:
            raise ValueError(f"{self.name}: missing params {missing}")


def evaluate_family(family: MetricFamily, params: dict,
                    evaluate_custom=evaluate_custom_metric) -> dict:
    """Evaluate one family member; params = grid keys + physical parameters."""
    family.validate(params)
    return evaluate_custom(family.name, family.code, params)


FAMILIES: dict = {}


def register(family: MetricFamily) -> MetricFamily:
    if family.name in FAMILIES:
        raise ValueError(f"duplicate family name: {family.name}")
    FAMILIES[family.name] = family
    return family
