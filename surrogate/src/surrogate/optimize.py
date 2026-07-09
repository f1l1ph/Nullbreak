"""CMA-ES / BayesOpt search loop against the surrogate."""

import cma


def search_loop(surrogate_predict_fn, input_dim: int, max_iters: int = 1000):
    """CMA-ES optimization against the surrogate model.

    Args:
        surrogate_predict_fn: callable(x) → predicted energy density
        input_dim: dimensionality of geometry parameter vector
        max_iters: maximum optimization iterations

    Returns:
        Best candidate found.
    """
    x0 = [0.0] * input_dim
    sigma0 = 0.5

    es = cma.CMAEvolutionStrategy(x0, sigma0)

    while not es.stop():
        candidates = es.ask()
        predictions = [surrogate_predict_fn(c) for c in candidates]
        es.tell(candidates, predictions)

    best = es.result.xbest
    return best
