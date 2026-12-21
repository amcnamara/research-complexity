"""Exact checks of distances, successive strip widths and centers with holes."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from random import Random


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def det(a):
    value = 1
    for j, row in enumerate(a):
        value *= row[j]
        assert row[j] > 0
        for later in a[j+1:]:
            ratio = Q(later[j], row[j])
            for i in range(j, len(row)):
                later[i] -= ratio*row[i]
    return value


def pivots(n, seed):
    rng = Random(seed)
    x = list(product([-1, 1], repeat=n))
    phi = [tuple(prod(t) for t in combinations(w, 3)) for w in x]
    d = comb(n, 3)
    residuals = phi.copy()
    chosen = []
    volume = 1
    hd = [[sum(a != b for a, b in zip(v, w)) for w in x] for v in x]
    for r in range(d, 0, -1):
        y = [dot(v, v) for v in residuals]
        assert sum(y) == r*len(x)
        high = [i for i, s in enumerate(y) if 2*s >= r]
        assert len(high)*2*d >= r*len(x)
        low = [j for j, s in enumerate(y) if 4*s < r]
        for i in high:
            for j in low:
                assert 300*hd[i][j]*d >= r*n
        candidates = [i for i, s in enumerate(y) if 4*s >= r]
        i = rng.choice(candidates)
        chosen.append(phi[i])
        v = residuals[i]
        volume *= y[i]
        for j, w in enumerate(residuals):
            a = Q(dot(w, v), y[i])
            residuals[j] = tuple(b-a*c for b, c in zip(w, v))
    assert volume == det([[dot(v, w) for v in chosen] for w in chosen])
    return d


def ratios():
    count = holes = 0
    for a, b, c in product(range(17), repeat=3):
        if a+b+c > 16:
            continue
        q = [a, b, c, 16-a-b-c]
        for p in ([1, 1, 2, 12], [4, 4, 4, 4], [2, 8, 3, 3], [1, 5, 9, 1]):
            tv = sum(max(0, u-v) for u, v in zip(q, p))
            bad = sum(u for u, v in zip(q, p) if 2*u < v or 2*v < u)
            assert bad <= 3*tv
            if tv <= 2:
                count += 1
                holes += int(0 in q)
    return count, holes


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    print("projection ranks", sum(pivots(n, i) for n in (4, 5, 6) for i in range(4)))
    print("close centers and close centers with holes", *ratios())
