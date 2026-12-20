"""Exact checks with causal binary kernels and an independently chosen pilot."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def dot(weights, values):
    return sum(p * x for p, x in zip(weights, values, strict=True))


def kernel(hist, bit):
    # alpha = 1/2. Ratios at most 3/2 even for the complement.
    i = (len(hist) + sum((j+1)*a for j, a in enumerate(hist))) % 3
    p = [F(4+(j+i) % 3, 10) for j in range(3)]
    return p if bit == 1 else [1-a for a in p]


def causal(n, b):
    kappa = b
    ts = [F(j, 4) for j in range(5)]
    grid = list(product((-1, 1), repeat=n))
    out = list(product((0, 1), repeat=n))
    channels = [[kernel(w[:i], a) for i, a in enumerate(w)] for w in out]
    transition = []
    for s in grid:
        row = []
        for path in channels:
            factors = [dot([b, b, 1-2*b], q) + v*b*(q[0]-q[1])/kappa
                       for v, q in zip(s, path)]
            assert all(0 <= x <= 1 for x in factors)
            row.append(prod(factors))
        assert sum(row) == 1
        transition.append(row)
    joint = []
    signals = []
    for t in ts:
        p = [b*(1+t), b*(1-t), 1-2*b]
        direct = [prod(dot(p, q) for q in path) for path in channels]
        signs = [prod((1+v*kappa*t)/2 for v in s) for s in grid]
        assert direct == [dot(signs, col) for col in zip(*transition)]
        assert sum(direct) == sum(signs) == 1
        joint.append(direct)
        signals.append(signs)
    # Signed fourth difference matches moments through degree three.
    diff = [F((-1)**j*comb(4, j), 8) for j in range(5)]
    moments = [dot(diff, [t**j for t in ts]) for j in range(n+1)]
    assert moments[:4] == [0]*4
    signed = [dot(diff, col) for col in zip(*signals)]
    actual = [dot(diff, col) for col in zip(*joint)]
    assert sum(map(abs, actual)) <= sum(map(abs, signed))
    norm = 2**n * sum(v*v for v in signed)
    assert norm == sum(comb(n, j)*kappa**(2*j)*m**2 for j, m in enumerate(moments))
    assert (norm == 0) == (n <= 3)
    return len(out)*len(ts)


def query():
    count = 0
    for p in product((F(0), F(1, 3), F(2, 3), F(1)), repeat=3):
        if sum(p) != 1:
            continue
        for c in product(range(-2, 3), repeat=3):
            d = 16  # 4D/alpha, D = 2
            mu = dot(p, c)
            rows = [(1+F(v, d))/2 for v in c]
            for a in (rows, [1-x for x in rows]):
                assert 2*max(a) <= 3*min(a)
            y = dot(p, rows)
            assert d*y-d*(1-y) == mu
            assert y*(d-mu)**2+(1-y)*(-d-mu)**2 == d*d-mu*mu
            count += 1
    return count


if __name__ == "__main__":
    print("adaptive transcripts", sum(causal(n, b) for n in (3, 4, 5)
                                       for b in (F(1, 20), F(1, 6), F(1, 2))))
    print("scalar queries", query())
