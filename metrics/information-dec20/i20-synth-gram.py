"""Exact frame counts and independent floating-point checks of the Gaussian formula."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import numpy as np


def frame_counts():
    v = []
    for weight in (1, 2, 4):
        for support in combinations(range(4), weight):
            for rest in product((-1, 1), repeat=weight-1):
                row = [0]*4
                for j, s in zip(support, (1,) + rest):
                    row[j] = s
                v.append(tuple(row))
    assert len(set(v)) == 24
    adj = [{j for j, w in enumerate(v) if i != j and sum(a*b for a, b in zip(u, w))}
           for i, u in enumerate(v)]
    totals = Counter()

    def visit(clique, extensions):
        if not extensions:
            totals[len(clique)] += 1
        for i in extensions:
            if not clique or i > clique[-1]:
                visit(clique + [i], extensions & adj[i])

    visit([], set(range(24)))
    assert totals == {5: 96, 3: 32}
    c = F(401, 100)
    base = sum(count*(c*size/24)**18 for size, count in totals.items())
    assert base < F(378, 100) < c
    print("maximal cliques", dict(totals), "18-clique base < 3.78")


def gaussian():
    # A path of three pairs with no interactions between the endpoints.
    b = np.array([[1., .6, 0.], [0., .8, 1.]])
    g = b.T @ b
    c = 2.
    cov = np.eye(2) + c*b @ b.T
    prec = np.linalg.inv(cov)
    ld = np.linalg.slogdet(cov)[1]
    words = np.array(list(product((-1, 1), repeat=6)))
    x, y = words[:, ::2], words[:, 1::2]
    rng = np.random.default_rng(20261220)
    points = rng.multivariate_normal([0., 0.], cov, 32768)
    for j in [.29, -.29]:
        unary = np.sum(.17*x - .11*y, axis=1)
        target = np.exp(unary + j*(x*y).sum(axis=1))
        target /= target.sum()
        s = np.sqrt(abs(j))*(x + np.sign(j)*y)
        mu = s @ b.T
        log_ratios = (ld + ((points @ prec)*points).sum(axis=1)
                      - (points**2).sum(axis=1)[None, :]
                      - (mu**2).sum(axis=1)[:, None])/2 + mu @ points.T
        assert log_ratios.max() <= (ld + 12*abs(j)/c)/2 + 1e-10
        # Compute each allowed visible score directly, omitting the forbidden pair terms.
        allowed = (unary - .6*s[:, 0]*s[:, 1] - .8*s[:, 1]*s[:, 2])[:, None]
        allowed = allowed + mu @ points[:50].T
        posterior = np.log(target)[:, None] + log_ratios[:, :50]
        assert np.max(np.ptp(allowed - posterior, axis=0)) < 1e-11
        raw = target * np.exp(log_ratios).mean(axis=1)
        ratio = (raw/raw.sum())/target
        assert np.max(abs(ratio-1)) < .04
        print("J", j, "64 words and 50 fields, max relative error",
              round(np.max(abs(ratio-1)), 5), "effective dimension",
              round(np.trace(g @ np.linalg.inv(g+np.eye(3))), 5))
    assert 1 <= np.trace(g @ np.linalg.inv(g+np.eye(3)))


if __name__ == "__main__":
    frame_counts()
    gaussian()
