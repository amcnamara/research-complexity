"""Independent rational checks of conditional block comparison (i20-check)."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

T = range(8)
PAIRS = list(product(T, repeat=2))


def normalized(weights):
    total = sum(weights.values())
    return {x: F(w, total) for x, w in weights.items()}


def odds(row):
    return prod(p ** ((-1) ** i.bit_count()) for i, p in row.items())


def max_rectangle(table):
    # For each two row labels, the largest ratio between column ratios.
    largest = F(1)
    for i, j in combinations(T, 2):
        ratios = [table[i, k] / table[j, k] for k in T]
        largest = max(largest, max(ratios) / min(ratios))
    return largest


def reference(table, a, b):
    u = normalized({i: table[i, b] for i in T})
    v = normalized({j: table[a, j] for j in T})
    return {(i, j): u[i] * v[j] for i, j in PAIRS}


def sharpness():
    n = 1000
    h = [F(n if i == 2 else 1) for i in T]
    weights = {(i, j): h[i] * h[j] * F(2) ** ((i == j == 1) - (i == j == 2))
               for i, j in PAIRS}
    p = normalized(weights)
    for i in T:  # symmetric in the two triples
        row = normalized({j: p[i, j] for j in T})
        assert min(row.values()) >= F(1, 4 * (n + 7))
        assert odds(row) <= F(2, n)
    u = reference(p, 0, 0)
    m = max_rectangle(p)
    ratios = {x: p[x] / u[x] for x in PAIRS}
    assert m == 2 and max(ratios.values()) / min(ratios.values()) == m**2
    assert ratios[1, 1] == 2 / (1 + F(2 - n*n, 2 * (n + 7)**2))
    assert F(39, 10) < ratios[1, 1] < 4
    print("single factor fails, max normalized ratio", ratios[1, 1])


def dense(t):
    # Lambda = log 2 and J = 3 log t. The signed t exponent may be negative.
    def weight(x):
        fields = [(-1)**i for i in x]
        return (F(2)**sum((-1)**i.bit_count() for i in x)
                * t**sum(a*b for a, b in combinations(fields, 2)))
    p = normalized({x: weight(x) for x in product(T, repeat=3)})
    m = max(t, 1/t)
    for k in range(3):
        for a, b in PAIRS:
            row = normalized({i: p[(a, b)[:k] + (i,) + (a, b)[k:]] for i in T})
            assert odds(row) == 256
            assert min(row.values()) >= 1 / (32 * m**6)
        for z in T:
            section = {(a, b): p[(a, b)[:k] + (z,) + (a, b)[k:]] for a, b in PAIRS}
            assert max_rectangle(section) == m**4
    # All baselines and exteriors for the last coordinate. Compare the
    # maximum and minimum ratios to test all pairs of words at once.
    for z in T:
        row = normalized({x: p[x + (z,)] for x in PAIRS})
        for a, b in PAIRS:
            u = reference(row, a, b)
            ratios = [row[x] / u[x] for x in PAIRS]
            assert max(ratios) <= min(ratios) * m**8
            assert min(ratios) <= 1 <= max(ratios)
    return p


def sections(p, t):
    # Two unary pins exclude z=6,7 jointly. Only z=0,1 have two survivors.
    # The equality interaction is a visible pair factor.
    def proposal(j, x, y, z):
        pin = not (z & (4 >> j))
        bias = 1000 if z % 2 == j else 1
        match = 9 if (x ^ z) % 2 == j else 1
        return int(pin) * bias * match
    components = [normalized({x: proposal(j, *x) for x in p}) for j in range(2)]
    prior = [F(1, 2), F(1, 2)]
    q = {x: sum(w * c[x] for w, c in zip(prior, components)) for x in p}
    event = set()
    missing, mismatch = [], []
    for z in T:
        fiber = {x for x in p if x[2] == z}
        ext = sum(q[x] for x in fiber)
        joint = [w * sum(c[x] for x in fiber) for w, c in zip(prior, components)]
        assert sum(joint) == ext
        if not ext:
            missing.append(z)
            event.update(fiber)
            continue
        keep = {x for x in fiber if (x[0] ^ z) % 2 == 0}
        event.update(keep)
        post = [j / ext for j in joint]
        hits = [F(9, 10), F(1, 10)]
        for j in range(2):
            assert prior[j] * sum(components[j][x] for x in keep) == joint[j] * hits[j]
        true_hit = sum(q[x] for x in keep) / ext
        assert true_hit == sum(a * b for a, b in zip(post, hits)) <= max(hits)
        if all(post):
            assert abs(true_hit - sum(a*b for a, b in zip(prior, hits))) > F(39, 100)
            mismatch.append(z)
        u = reference({x: p[x + (z,)] for x in PAIRS}, 0, 0)
        cap = sum(u[x[:2]] for x in fiber - keep)
        assert cap < F(51, 100)
        assert sum(p[x] for x in fiber - keep) <= t**8 * cap * sum(p[x] for x in fiber)
    assert missing == [6, 7] and mismatch == [0, 1]
    assert sum(p[x] for x in p.keys() - event) <= t**8 * F(51, 100) < 1
    assert sum(q[x] for x in event) <= F(9, 10)
    print("zero proposal exteriors", missing, "wrong prior averaging", mismatch)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions on")
    sharpness()
    eps = F(1, 10**14)
    t = 1 + eps
    # s=1/64, d=1. log 128 < 5, log t <= eps.
    assert t**6 < 2
    kappa_floor = F(1, 4096**2 * 32 * 25)
    assert 2*12*eps <= kappa_floor * 3*2/16
    sections(dense(t), t)
    dense(F(1, 2))
    print("dense laws=2, conditional rows=384, rectangles by section=48, baselines=1024")
