"""Exact sign-response checks and small numerical entropy controls for i20-mix-scopes."""
from fractions import Fraction
from itertools import product
import numpy as np

rng = np.random.default_rng(887)


from functools import cache

@cache
def signs(n):
    return (2*((np.arange(1 << n)[:, None] >> np.arange(n)) & 1)-1).astype(np.int8)


def planes(q):
    # One representative of each line through zero over a prime field.
    points = np.array([v for v in product(range(q), repeat=3)
                       if next((t for t in v if t), 0) == 1])
    inc = ((points @ points.T) % q == 0).astype(int)
    assert np.all(inc @ inc.T == q*np.eye(len(points)) + 1)
    polar = inc.copy()
    np.fill_diagonal(polar, 0)
    zero = np.zeros_like(inc)
    return np.block([[zero, inc], [inc.T, zero]]), polar


def responses(G, m, magnitude, adverse):
    # Only the three pair features are used when m=3.
    n = len(G)*m
    K = np.zeros((n, n), dtype=int)
    for i, j in zip(*np.nonzero(np.triu(G, 1))):
        block = rng.integers(1, 6, (m, m)) * magnitude
        block *= -1 if adverse else rng.choice([-1, 1], (m, m))
        K[i*m:i*m+m, j*m:j*m+m] = block
    K += K.T
    assert int((G@G).max(where=G.astype(bool), initial=0)) <= 1
    nb = [set(map(int, np.flatnonzero(row))) for row in K]
    data = []
    mixed = Fraction()
    for a, row in enumerate(K):
        ids = sorted(nb[a])
        z = signs(len(ids))
        field = z @ row[ids]
        mixed += Fraction(int(abs(field).sum()), len(z))
        data.append((ids, z, np.sign(field).astype(np.int8)))
    cache = {}

    def conditional(i, common):
        key = (i, common)
        if key not in cache:
            ids, z, f = data[i]
            cols = [ids.index(c) for c in common]
            code = ((z[:, cols]+1)//2) @ (1 << np.arange(len(cols)))
            sums = np.zeros(1 << len(cols), dtype=int)
            np.add.at(sums, code, f)
            cache[key] = [Fraction(int(x)*len(sums), len(f)) for x in sums]
        return cache[key]

    pure = Fraction()
    for a, b in zip(*np.nonzero(np.triu(K, 1))):
        common = tuple(sorted(nb[a] & nb[b]))
        assert len(common) <= m
        if not common:
            continue
        x, y = conditional(a, common), conditional(b, common)
        pure += 2*int(K[a, b])*sum(u*v for u, v in zip(x, y))/len(x)
    # Compare with row norm bounds using integer square roots rounded down.
    from math import isqrt
    floor = sum(isqrt(sum(int(x)**2 for x in row)) for row in K)
    assert pure >= -m * (floor+n)
    lam = Fraction(1, 2*(m+1))
    assert 2*lam*mixed + lam**2*pure >= lam * (floor+n) / 2
    return pure


def entropy_trials():
    x = signs(3)
    chi = np.column_stack([x, x*x[:, [1, 2, 0]]])
    parity = x.prod(axis=1)
    p = np.array([5, 15, 3, 7, 11, 19, 12, 28]) / 100
    slope = -parity @ np.log(p)
    assert abs(slope) > .05
    delta = np.copysign(1.e-4, slope)
    alpha = 1.e-7
    changes = signs(6)
    for _ in range(40):
        law = p + rng.uniform(-1.e-5, 1.e-5, 8)
        law /= law.sum()
        trials = law + delta*parity + alpha*(changes @ chi.T)/8
        assert np.all(trials > 0) and np.allclose(trials.sum(axis=1), 1.)
        assert np.max(abs((trials-law) @ chi - alpha*changes)) < 1.e-14
        assert np.max((trials*np.log(trials)).sum(axis=1)) < law @ np.log(law)
    print("entropy and exact feature shifts:", 40*len(changes))


if __name__ == "__main__":
    entropy_trials()
    for q, m in [(2, 6), (3, 3), (5, 3)]:
        for G in planes(q):
            for adverse in (False, True):
                loss = responses(G, m, 10**10, adverse)
                if not (G@G*G).any():
                    assert loss == 0
                elif adverse:
                    assert loss < 0
                print("blocks, features, pure sign:", len(G), m, int(loss > 0)-int(loss < 0))
