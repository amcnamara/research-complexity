"""Exact TV and covering certificates on F_2^4. Standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
from random import Random

G = range(16)
PLANES = tuple((i, j, k, i ^ j ^ k) for i, j, k in combinations(G, 3) if i ^ j ^ k > k)
INC = tuple(tuple(int(i in h) for i in G) for h in PLANES)
CAP = (0, 1, 2, 4, 8, 15)
ONES = (1,)*16


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def maximum(rows, bounds, objective):
    """Exact dictionary pivots for max c.x with Ax <= b, x >= 0.
    Check primal and dual certificates independently of pivot arithmetic.
    """
    m, n = len(bounds), len(objective)
    assert min(bounds) >= 0
    nonbasic = list(range(n))
    basic = list(range(n, n+m))
    # den * x_basic = last column minus the other columns times x_nonbasic.
    a = [[*row, rhs] for row, rhs in zip(rows, bounds, strict=True)]
    a.append([-z for z in objective]+[0])
    den = 1
    while True:
        j = min((k for k in range(n) if a[-1][k] < 0), key=nonbasic.__getitem__, default=None)
        if j is None:
            break
        _, _, i = min((Q(a[h][-1], a[h][j]), basic[h], h)
                      for h in range(m) if a[h][j] > 0)
        pivot = a[i]
        val = pivot[j]
        for h, row in enumerate(a):
            if h == i:
                continue
            mult = row[j]
            if not mult and val == den:
                continue
            new = [val*x - mult*y for x, y in zip(row, pivot, strict=True)]
            assert all(z % den == 0 for z in new)
            a[h] = [z//den for z in new]
            a[h][j] = -mult
        pivot[j], den = den, val
        basic[i], nonbasic[j] = nonbasic[j], basic[i]
    x, y = [0]*n, [0]*m
    for i, var in enumerate(basic):
        if var < n:
            x[var] = a[i][-1]
    for j, var in enumerate(nonbasic):
        if var >= n:
            y[var-n] = a[-1][j]
    assert min(x) >= 0 and min(y) >= 0
    assert all(dot(row, x) <= den*b for row, b in zip(rows, bounds, strict=True))
    assert all(dot(col, y) >= den*c for col, c in zip(zip(*rows, strict=True), objective, strict=True))
    assert dot(x, objective) == a[-1][-1] == dot(y, bounds)
    return x, y, den, a[-1][-1]


def induced(y):
    return [sum(y[h] for h, plane in enumerate(PLANES) if i in plane) for i in G]


def score(w):
    peak = max(sum(w[i] for i in h) for h in PLANES)
    assert peak > 0
    return tuple(Q(4*x, peak) for x in w)


def distance(p):
    # max p.v - |p| c with 0 <= v <= 1 and all plane averages <= c
    rows = [(*r, -4) for r in INC] + [tuple(int(i == j) for i in range(17)) for j in G]
    x, y, den, value = maximum(rows, [0]*len(INC)+[1]*16, [*p, -sum(p)])
    v = x[:16]
    assert max(dot(r, v) for r in INC) == 4*x[16]
    # Complete the dual plane mass to a probability by adding uniform mass.
    weights = y[:len(INC)]
    total = den*sum(p)
    assert 4*sum(weights) <= total
    q16 = [16*b + total-4*sum(weights) for b in induced(weights)]
    assert sum(q16) == 16*total
    assert sum(abs(16*den*a-b) for a, b in zip(p, q16)) == 32*value
    return Q(value, total), q16, 16*den, score(v) if max(v) else None


def cover(u):
    x, y, den, value = maximum(INC, [4]*len(INC), u)
    q = induced(y)
    assert all(a*den <= b for a, b in zip(u, q)) and sum(q) == value
    return x, den, q, value


def indicator(s):
    return tuple(int(i in s) for i in G)


def inputs():
    for k in range(1, 7):
        for s in combinations(CAP, k):
            yield indicator(s)
    yield from INC
    yield ONES
    rng = Random(261226)
    for k in range(64):
        v = tuple(rng.randint(1, 20) if i in CAP else 0 for i in G)
        yield v
        r = tuple(rng.randrange(k % 12+2) for _ in G)
        yield tuple(a + b for a, b in zip(v, r))


def split(w):
    assert min(w) >= 0 and max(dot(w, r) for r in INC) <= 4
    if max(w) <= 2:
        return w
    if max(w) == 4:
        assert sum(w) == 4
        return None
    h = w.index(max(w))
    s = (4-w[h])/2
    v = tuple(Q(2) if i == h else a/s for i, a in enumerate(w))
    assert all(a == (1-s)*4*(i == h) + s*v[i] for i, a in enumerate(w))
    assert max(v) == 2 and max(dot(v, r) for r in INC) <= 4
    return v


def test_profiles():
    stats = Counter()
    witnesses = {score(indicator(CAP)), score(ONES)}
    rng = Random(161516)
    for p in inputs():
        d, q, mul, w = distance(p)
        stats["TV"] += 1
        if w:
            witnesses.add(w)
        if p in INC or p == ONES:
            assert d == 0
        if max(p) == 1 and all(i in CAP or not p[i] for i in G):
            assert d == max(Q(1, 4), 1-Q(sum(p), 4))
        # Demand profiles under the whole law, a nearest law, their midpoint,
        # a partial nonuniform overlap and a law with reversed coordinates.
        a = [mul*x for x in p]
        total = sum(a)
        assert all((x+y) % 2 == 0 for x, y in zip(a, q))
        partial = [rng.randrange(x+1) for x in a]
        for b in (a, q, [(x+y)//2 for x, y in zip(a, q)], partial, a[::-1]):
            u = [min(x, y) for x, y in zip(a, b)]
            x, den, z, value = cover(u)
            if max(x):
                witnesses.add(score(x))
            scale = max(total*den, value)
            # Uniform law is the average over all planes.
            law = [16*r+scale-value for r in z]
            assert sum(law) == 16*scale
            near = Q(sum(abs(16*scale*r-total*y) for r, y in zip(a, law)), 32*scale*total)
            assert d <= near <= 1-Q(den*sum(u), scale) <= 1-Q(sum(u), total)+Q(scale-total*den, total*den)
            if p == indicator(CAP) and u == a:
                assert Q(value, den*total) == Q(4, 3) and d == Q(1, 4)
            stats["cover"] += 1
            stats["excess"] += value > den*total
    print(dict(stats), "scores", len(witnesses))
    return sorted(witnesses)


def balanced(scores):
    stats = Counter()
    tests = set()
    # Extreme optima bypass the nontrivial singleton reduction.
    skew = [score([40*(i == j)+(5*i) % 7+1 for i in G]) for j in G]
    for w in [*scores, *skew]:
        v = split(w)
        if v is not None:
            tests.add(v)
        stats["nontrivial split"] += 2 < max(w) < 4
    assert stats["nontrivial split"] >= 16
    for v in sorted(tests):
        # All quarter extreme points and all pair differences cover all
        # translated tests, by translating the quarter support.
        den = lcm(*(x.denominator for x in v))
        w = [int(x*den) for x in v]
        for d in range(1, 16):
            z = [w[i]+w[i ^ d]-2*den for i in G]
            assert sum(x > 0 for x in z) <= 2
            for a, b, c, e in combinations(G, 4):
                assert z[a]+z[b]+z[c]+z[e] <= 0
                stats["convolution"] += 1
    print("restricted scores", len(tests), dict(stats))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert len(PLANES) == 140
    assert sorted(i ^ j for i, j in combinations(CAP, 2)) == list(range(1, 16))
    assert Counter(len(set(h).intersection(CAP)) for h in PLANES)[3] == 20
    balanced(test_profiles())
