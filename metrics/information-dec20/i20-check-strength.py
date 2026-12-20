"""Independent signed-score, reveal and uneven-vertex checks."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log, prod
import numpy as np


def signs():
    edges = [(i, j) for i, j in combinations(range(6), 2) if i//2 != j//2]
    cube = np.array(list(product((-1, 1), repeat=6)), dtype=np.int64)
    monomials = np.stack([cube[:, i]*cube[:, j] for i, j in edges])
    signatures = np.array(list(product((-1, 1), repeat=len(edges))), dtype=np.int64)
    # All integer arrays below fit int64 (absolute score at most 1200).
    for magnitudes in ([1]*12, [100, 0, 1, 0, 13, 7, 2, 3, 0, 99, 1, 0]):
        coeffs = signatures * magnitudes
        scores = coeffs @ monomials
        s2 = sum(x*x for x in magnitudes)
        assert np.all(scores.sum(axis=1) == 0)
        assert np.all((scores**2).sum(axis=1) == len(cube)*s2)
        A = np.zeros((len(signatures), 6, 6), dtype=np.int64)
        for k, (i, j) in enumerate(edges):
            A[:, i, j] = A[:, j, i] = coeffs[:, k]
        third = np.trace(A @ A @ A, axis1=1, axis2=2)
        assert np.all((scores**3).sum(axis=1) == len(cube)*third)
        assert np.all(third**2 <= 8*s2**3)
        best = scores.max(axis=1)
        assert np.all(best > 0) and np.all(100*best**2 >= 9*s2)
        # Means and offsets measured in eighths. Unbounded fields use Python ints.
        fields = [(-1)**j * 2**(300+j) for j in range(6)]
        mu = [-2, 5, 1, -4, 6, -3]
        for row, opt, chosen in zip(coeffs.tolist(), best.tolist(), scores.argmax(axis=1)):
            v = cube[chosen].tolist()

            def scaled_score(sign):
                w = [x+sign*y for x, y in zip(mu, v)]
                return (8*sum(h*x for h, x in zip(fields, w))
                        + sum(a*w[i]*w[j] for a, (i, j) in zip(row, edges)))

            assert scaled_score(1)+scaled_score(-1)-2*scaled_score(0) == 2*opt
        print(len(signatures), "scores, minimum squared max / variance", F(int(best.min())**2, s2))


def reveals():
    # The next address reveals the first value. Forgetting it loses log(4) nats.
    p = (F(1, 2), F(1, 4), F(1, 8), F(1, 8))
    law = {}
    for w in product(range(4), repeat=5):
        b = w[0]
        if w[1+b] == b:
            law[w] = F(1, 4)*prod(p[w[i]] for i in range(1, 5) if i != 1+b)
    assert sum(law.values()) == 1

    def entropy(masses):
        return -sum(float(x)*log(x) for x in masses if x)

    def marginal(i):
        return [sum(r for w, r in law.items() if w[i] == j) for j in range(4)]

    tc = sum(entropy(marginal(i)) for i in range(5))-entropy(law.values())
    dp = sum(float(r)*log(r/prod(p[x] for x in w)) for w, r in law.items())
    first = sum(.25*log(.25/x) for x in p)
    second = sum(.25*log(1/x) for x in p)
    u0 = sum(entropy(marginal(i))-.75*entropy(p) for i in range(1, 5))
    assert abs(tc-u0) < 1e-12 and abs(dp-first-second) < 1e-12
    assert abs(second-first-log(4)) < 1e-12
    print("adaptive TC, Dp, pooled undercharge", tc, dp, second-first)


def thinning():
    # A saturated star and unequal small edges.
    n = 8
    v = [[F(0) if i == j else F(1) if min(i, j) == 0 else F(1, (i+j)**2)
          for j in range(n)] for i in range(n)]
    t = [1/(1+sum(row)) for row in v]
    total = F(0)
    for mask in product((0, 1), repeat=n):
        mass = prod(x/2 if yes else 1-x/2 for x, yes in zip(t, mask))
        selected = [i for i, yes in enumerate(mask) if yes]
        keep = [i for i in selected if sum(v[i][j] for j in selected) < 1]
        assert all(v[i][j] < 1 for i, j in combinations(keep, 2))
        total += mass * len(keep)
    assert total >= sum(t)/4
    print("mean survivors / W", float(total/sum(t)))


if __name__ == "__main__":
    signs()
    reveals()
    thinning()
