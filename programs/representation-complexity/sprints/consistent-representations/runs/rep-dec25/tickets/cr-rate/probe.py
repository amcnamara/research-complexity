"""Optional numerical adverse tests. No result depends on the optimizer."""
from itertools import product

import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.special import logsumexp, softmax, entr

from single import S, certificate, target
from history import TRIPLES


def to_float(boxes):
    return np.asarray([(x.a+x.b)/(2*S) for x in boxes])


w, _ = certificate()
V = np.tile(to_float(w), 2)-np.log(2)
visible = np.array([(t, *(t*j for j in y)) for t in (1, -1) for y in TRIPLES])


def score(q):
    return (entr(q).sum() + q.ravel() @ V)/np.log(2)


def auxiliary():
    # The first visible spin of block two governs all four signs of block one.
    field = visible @ (np.log(2)*np.array([1, 2, 1, 2])/2)
    logits = np.outer(field, visible[:, 0])
    q = softmax(logits)
    p1, p2 = q.sum(1), q.sum(0)
    np.testing.assert_allclose(p1, np.tile(to_float(target), 2)/2)
    np.testing.assert_allclose(p2, np.ones(16)/16)
    tc = (entr(p1).sum()+entr(p2).sum()-entr(q).sum())/np.log(2)
    total = score(p1)+score(p2)-tc
    print("Auxiliary, bits: first score, second score, dependence, total")
    print(score(p1), score(p2), tc, total)
    assert score(p1) > .0309 and tc > .5345 and total < 0


def test(n, scales, seed):
    states = np.asarray(list(product(range(16), repeat=n)))
    signs = visible[states].reshape(len(states), 4*n)
    i, j = np.triu_indices(4*n, 1)
    features = np.c_[signs, signs[:, i]*signs[:, j]].astype(float)
    price = V[states].sum(1)

    def objective(theta):
        logits = features @ theta
        q = softmax(logits)
        residual = price-logits
        return (-q @ residual-logsumexp(logits),
                -(q*(residual-q @ residual)) @ features)

    rng = np.random.default_rng(seed)
    # Verify the gradient in a nonsymmetric direction before searching.
    x = np.linspace(-.13, .21, features.shape[1])
    v = np.sin(np.arange(len(x)))
    num = (objective(x+1e-6*v)[0]-objective(x-1e-6*v)[0])/2e-6
    np.testing.assert_allclose(num, objective(x)[1] @ v, atol=1e-7)
    fits = [minimize(objective, scale*rng.normal(size=len(x)), jac=True,
                     method="BFGS", tol=1e-7) for scale in scales]
    best = min(fits, key=lambda result: result.fun)
    print(n, "blocks,", len(x), "parameters,", len(fits), "starts,",
          sum(f.success for f in fits), "report success.")
    print("Best score (nats)", -best.fun, "gradient sup", abs(best.jac).max())
    if -best.fun > 1e-8:
        print("Recheck candidate parameters with intervals:", best.x.tolist())


if __name__ == "__main__":
    print("NumPy", np.__version__, "SciPy", scipy.__version__)
    auxiliary()
    test(2, [.15]*35+[.4]*70+[1.]*20, 1)
    test(3, [.15]*6+[.4]*6+[1.]*3, 2)
