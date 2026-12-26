"""Exact binary-character construction, successive cuts and two rational LPs."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

G = tuple(range(8))
SIGNS = tuple(product((-1, 1), repeat=7))
ONES = (F(1),)*8


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def character(a, i):
    return 1 - 2*((a & i).bit_count() % 2)


planes = [tuple(i for i in G if character(a, i) == side)
          for a in G[1:] for side in (-1, 1)]
rows = [tuple(int(i in h) for i in G) for h in planes]
corners = [tuple(sum(s[a-1]*character(a, i) for a in G[1:]) for i in G)
           for s in SIGNS]


def intersect(vertices, i):
    """Take the cut w[i] >= 0, using edge incidence in the current polytope."""
    pts = sorted(vertices)
    assert all(sum(w) >= 0 and min(w[:i], default=0) >= 0 for w in pts)
    axes = [tuple(int(x == j) for x in G) for j in range(i)]
    eqs = [(ONES, 0)] + [(r, 4) for r in rows] + [(r, 0) for r in axes]
    incidence = [0]*len(eqs)
    tight = []
    for j, w in enumerate(pts):
        active = []
        for u, (row, b) in enumerate(eqs):
            val = dot(w, row)
            if 1 <= u <= 14:
                assert val <= b
            if val == b:
                active.append(u)
                incidence[u] |= 1 << j
        tight.append(active)
    keep = {w for w in pts if w[i] >= 0}
    for j, v in enumerate(pts):
        if v[i] <= 0:
            continue
        for k, u in enumerate(pts):
            if u[i] >= 0:
                continue
            face = (1 << len(pts)) - 1
            for eq in tight[j]:
                if (incidence[eq] >> k) & 1:
                    face &= incidence[eq]
            if face.bit_count() == 2:
                # The common face has exactly these two vertices.
                w = tuple((v[i]*u[t] - u[i]*v[t])/(v[i]-u[i]) for t in G)
                assert w[i] == 0
                keep.add(w)
    return keep


def reconstruct():
    # A pyramid over the sign cube in the seven character coordinates.
    v = {tuple(map(F, w)) for w in corners} | {ONES}
    assert len(v) == 129
    sizes = [len(v)]
    for i in G:
        v = intersect(v, i)
        sizes.append(len(v))
    types = Counter()
    for w in v:
        assert min(w) >= 0 and max(dot(w, r) for r in rows) <= 4
        if max(w) <= 1:
            types["dominated"] += 1
        elif max(w) == 4:
            assert sum(w) == 4
            types["point"] += 1
        elif max(w) == 2:
            z = w.index(2)
            assert any(z in h and all(w[i] == 2*(i == z) + int(i not in h)
                                     for i in G) for h in planes)
            types["one hit"] += 1
        elif sum(w) == F(16, 3):
            supp = tuple(i for i in G if w[i])
            assert len(supp) == 4 and supp not in planes
            assert all(w[i] == F(4, 3) for i in supp)
            sep = [h for h in planes if len(set(supp).intersection(h)) == 1]
            assert all(sum(i in h for h in sep) == (1 if i in supp else 3) for i in G)
            types["simplex"] += 1
        else:
            z = w.index(0)
            assert any(z in h and all(3*w[i] == (0 if i == z else 4 if i in h else 2)
                                     for i in G) for h in planes)
            types["three hits"] += 1
    assert types == {"dominated": 10, "point": 8, "one hit": 56,
                     "simplex": 56, "three hits": 56}
    print("vertex counts", sizes, dict(types))
    return v


def maximize(a, b, c):
    """Bland simplex for max c.x, Ax <= b, x >= 0, b >= 0.

    Return both certificates and check feasibility and equality directly.
    """
    m, n = len(b), len(c)
    assert min(b) >= 0
    basic = list(range(n, n+m))
    t = [list(map(F, [*row, *(int(j == i) for j in range(m)), b[i]]))
         for i, row in enumerate(a)]
    t.append([-F(v) for v in c] + [F(0)]*(m+1))
    while True:
        j = next((k for k in range(n+m) if t[-1][k] < 0), None)
        if j is None:
            break
        _, _, i = min((r[-1]/r[j], basic[i], i) for i, r in enumerate(t[:-1]) if r[j] > 0)
        t[i] = [v/t[i][j] for v in t[i]]
        basic[i] = j
        for k, row in enumerate(t):
            if k != i and row[j]:
                t[k] = [v-row[j]*u for v, u in zip(row, t[i], strict=True)]
    x = [F() for _ in c]
    for i, j in enumerate(basic):
        if j < n:
            x[j] = t[i][-1]
    y = t[-1][n:n+m]
    assert min(x) >= 0 and min(y) >= 0
    assert all(dot(row, x) <= v for row, v in zip(a, b, strict=True))
    assert all(dot(col, y) >= v for col, v in zip(zip(*a, strict=True), c, strict=True))
    assert dot(c, x) == t[-1][-1] == dot(b, y)
    return x, y, t[-1][-1]


def mix(weights):
    return tuple(sum(w for h, w in zip(planes, weights, strict=True) if i in h)/4 for i in G)


def tv(p, q):
    assert sum(p) == sum(q) == 1
    return sum(abs(a-b) for a, b in zip(p, q, strict=True))/2


def distance(p):
    # First 14 variables are plane probabilities. Last eight are overlaps.
    identity = [tuple(int(i == j) for j in G) for i in G]
    a = [[1]*14 + [0]*8]
    a += [[0]*14 + list(e) for e in identity]
    a += [[-int(i in h) for h in planes] + [4*x for x in identity[i]] for i in G]
    x, y, overlap = maximize(a, [1, *p, *([0]*8)], [0]*14 + [1]*8)
    weights = x[:14]
    weights[0] += 1 - sum(weights)
    q = mix(weights)
    test = [max(F(), 1-z) for z in y[1:9]]
    assert max(test) <= 1
    assert tv(p, q) == 1-overlap == dot(p, test) - max(dot(test, row) for row in rows)/4
    return 1-overlap, q


def domination(u, vertices):
    # Price the least total mass of plane laws dominating a subprobability.
    _, y, price = maximize(rows, [4]*14, u)
    assert price == max(dot(v, u) for v in vertices)
    cover = mix([4*a for a in y])
    assert sum(cover) == price and all(cover[i] >= u[i] for i in G)
    return price, cover


def cases():
    yield (12, 11, 10, 4, 9, 3, 2, 1)
    yield (0, 2, 2, 2, 1, 1, 1, 1)
    yield (1,)*8
    yield (1, 1, 1, 0, 1, 0, 0, 0)
    yield from rows
    for i in G:
        yield tuple(int(i == j) for j in G)
    rng = Random(2809)
    for k in range(80):
        yield tuple(rng.randrange(int(i == k % 8), 2+k%12) for i in G)


def compare(vertices):
    counts = Counter()
    for a in cases():
        p = tuple(F(x, sum(a)) for x in a)
        d, q = distance(p)
        worst = max([F()] + [(dot(p, row)-1)/(max(row)-min(row)) for row in corners])
        assert worst <= d
        counts["distance certificates"] += 1
        counts["individual signs strictly weaker"] += int(worst < d)
        if a == (12, 11, 10, 4, 9, 3, 2, 1):
            assert worst == F(3, 104) and d == F(3, 52)
            simplex = (0, 1, 2, 4)
            witness = [F() for _ in planes]
            for i, k in zip(simplex, (7, 11, 15, 19), strict=True):
                h = tuple(sorted([j for j in simplex if j != i] + [i ^ 7]))
                witness[planes.index(h)] = F(k, 52)
            assert tv(p, mix(witness)) == d
        for r in (q, p, tuple((a+b)/2 for a, b in zip(p, q, strict=True)), reversed(p)):
            u = tuple(min(x, y) for x, y in zip(p, r, strict=True))
            price, cover = domination(u, vertices)
            scale = max(F(1), price)
            approx = tuple((x+(scale-price)/8)/scale for x in cover)
            assert sum(abs(dot(approx, [character(j, i) for i in G])) for j in G[1:]) <= 1
            assert d <= tv(p, approx) <= 1-sum(u)/scale <= 1-sum(u)+(scale-1)
            counts["domination certificates"] += 1
    print(dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    compare(reconstruct())
