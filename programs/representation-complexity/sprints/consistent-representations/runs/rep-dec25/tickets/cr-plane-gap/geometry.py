"""Exact dual directions for TV distance from the hull of the affine planes."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd

G = tuple(range(8))
PLANES = tuple(tuple(i for i in G if (i & j).bit_count() % 2 == s)
               for j in G[1:] for s in (0, 1))


def solve(rows):
    """Return integer numerators and a positive denominator, or no unique solution."""
    m = len(rows)
    for a in range(m):
        k = next((i for i in range(a, m) if rows[i][a]), None)
        if k is None:
            return
        rows[a], rows[k] = rows[k], rows[a]
        r = rows[a]
        for j in range(a + 1, m):
            u = rows[j]
            if u[a]:
                rows[j] = [r[a] * x - u[a] * y for x, y in zip(u, r)]
    v = [0] * m
    den = 1
    for j in reversed(range(m)):
        u = rows[j]
        s = den * u[-1] - sum(x*y for x, y in zip(u[:-1], v))
        t = u[j]
        if t < 0:
            s, t = -s, -t
        v = [x*t for x in v]
        v[j] = s
        den *= t
        g = gcd(den, *v)
        v, den = [x//g for x in v], den//g
    return v, den


def vertices():
    """Exact tight plane bases on every support, including the empty support."""
    seen = set()
    bases = 0
    for k in range(8):
        for idx in combinations(G, k):
            rows = [[int(i in h) for i in idx] + [4] for h in PLANES]
            # Two complementary planes can be tight only for the all-ones vertex.
            for dirs in combinations(range(7), k):
                for signs in product((0, 1), repeat=k):
                    bases += 1
                    sol = solve([rows[2*i+s] for i, s in zip(dirs, signs)])
                    if sol is None:
                        continue
                    vals, den = sol
                    if any(t <= 0 for t in vals):
                        continue
                    w = [0]*8
                    for i, t in zip(idx, vals):
                        w[i] = t
                    if all(sum(w[i] for i in h) <= 4*den for h in PLANES):
                        seen.add(tuple(Fraction(t, den) for t in w))
    full = [list(map(int, (i in h for i in G))) + [4] for h in PLANES]
    assert solve(full[0:1]+full[1::2]) == ([1]*8, 1)
    seen.add((1,)*8)
    return seen, bases


def classified():
    """Construct the vertex list in distance.md directly from the incidences."""
    vs = {(0,)*8, (1,)*8}
    for j in G:
        vs.add(tuple(4*int(i == j) for i in G))
        vs.add(tuple(int(i != j) for i in G))
    for s in combinations(G, 4):
        if s in PLANES:
            continue
        vs.add(tuple(Fraction(4, 3) if i in s else 0 for i in G))
        separators = [h for h in PLANES if len(set(s).intersection(h)) == 1]
        assert len(separators) == 4
        assert all(sum(i in h for h in separators) == (1 if i in s else 3) for i in G)
    for h in PLANES:
        for j in h:
            vs.add(tuple(2*int(i == j)+int(i not in h) for i in G))
            vs.add(tuple(0 if i == j else Fraction(4 if i in h else 2, 3) for i in G))
    return vs


def witness():
    p = tuple(Fraction(i, 10) for i in (0, 2, 2, 2, 1, 1, 1, 1))
    assert sum(p) == 1 and max(p) <= Fraction(1, 4)
    assert all(2*p[j] <= sum(p[i] for i in h) for h in PLANES for j in h)
    first = (0, 1, 2, 3)
    coefficients = {h: Fraction(1, 5) if h == first else Fraction(2, 15)
                    for h in PLANES if h == first or (0 not in h and h != G[4:])}
    assert sum(coefficients.values()) == 1
    q = tuple(sum(a/4 for h, a in coefficients.items() if i in h) for i in G)
    score = (0, 2, 2, 2, 1, 1, 1, 1)
    dual = (sum(u*v for u, v in zip(p, score))
            - max(Fraction(sum(score[i] for i in h), 4) for h in PLANES))/2
    assert dual == sum(abs(u-v) for u, v in zip(p, q))/2 == Fraction(1, 20)
    # A matching pair list before expansion into count tuples.
    labels = (1, 1, 2, 2, 3, 3, 4, 5, 6, 7)
    assert all(i != j for i, j in zip(labels, labels[5:]))
    assert all(Fraction(labels.count(i), 10) == p[i] for i in G)
    for last, supp in ((5, (0, 7)), (7, (0,))):
        assert tuple(i for i in G if all((i & j).bit_count() % 2 == 0
                                         for j in (6, 3, last))) == supp
    return dual


def placements():
    """All 280 ways to put the same eight masses on the cube."""
    counts = Counter()
    for z in G:
        for high in combinations([x for x in G if x != z], 3):
            p = tuple(Fraction(0 if i == z else 2 if i in high else 1, 10) for i in G)
            assert all(2*p[j] <= sum(p[i] for i in h) for h in PLANES for j in h)
            assert sum(abs(t-Fraction(1, 8)) for t in p)/2 == Fraction(9, 40)
            excess = max(sum(p[i] for i in h)/2 - p[j] - Fraction(1, 4)
                         for h in PLANES for j in h)
            if (high[0] ^ high[1] ^ high[2]) == z:
                assert excess == Fraction(1, 20)
                counts["linear"] += 1
            else:
                assert excess == 0
                # Send each standard basis vector to the corresponding high cell minus z.
                image = [z ^ (z ^ high[0] if i & 1 else 0)
                           ^ (z ^ high[1] if i & 2 else 0)
                           ^ (z ^ high[2] if i & 4 else 0) for i in G]
                assert sorted(image) == list(G)
                q = [Fraction() for _ in G]
                for row, weight in ((3, 1), (5, 1), (6, 1), (7, 2)):
                    plane = sorted(image[i] for i in G if (i & row).bit_count() % 2)
                    assert tuple(plane) in PLANES
                    for j in plane:
                        q[j] += Fraction(weight, 20)
                assert tuple(q) == p
                counts["square_root"] += 1
    assert counts == {"linear": 56, "square_root": 224}
    return dict(counts)


if __name__ == "__main__":
    vs, n = vertices()
    pred = classified()
    assert vs == pred, (vs - pred, pred - vs)
    print("bases without complementary rows", n)
    print("vertices", len(vs), "by support", sorted(Counter(
        sum(i > 0 for i in v) for v in vs).items()))
    print("witness TV", witness(), "and both controls verified")
    print("placements", placements())
