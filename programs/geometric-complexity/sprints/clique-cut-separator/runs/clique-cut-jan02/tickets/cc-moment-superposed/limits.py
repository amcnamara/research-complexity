"""Finite controls for perturbed constant-size samples and product boxes."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt


def tilted(n, s):
    d = isqrt(s)
    labels = range(1, n+1)
    pairs = list(combinations(labels, 2))
    masks = list(map(frozenset, combinations(labels, s)))
    scale = 4*n**2*d*n**(2*d)
    coeff = [Q(s-2, s), -Q(s-2, s-1), -Q(s-2, s-1), Q(1)]

    def tilt(i, j):
        return Q(sum((i*j)**p for p in range(1, d+1)), scale)

    # Each of the four terms is a uniform probability measure on a stratum.
    w = dict.fromkeys(masks, 0)
    for i, j in pairs:
        strata = [[] for _ in coeff]
        for m in masks:
            strata[2*(i in m)+(j in m)].append(m)
        for part, c in zip(strata, coeff):
            weight = Q(len(part), len(pairs)) + c*tilt(i, j)
            assert weight > 0
            for m in part:
                w[m] += weight/len(part)
    assert all(Q(3, 4) <= f <= Q(5, 4) for f in w.values())
    clear = scale*s*(s-1)
    assert (sum(w.values())*clear).denominator == 1
    for i, j in pairs:
        z = sum(w[m] for m in masks if i in m and j in m)
        assert z == comb(n-2, s-2) + tilt(i, j) and (z*clear).denominator == 1
    h = {i: sum(w[m] for m in masks if i in m) for i in labels}
    for i in labels:
        formula = (n-1)*comb(n-2, s-2)+Q(sum(
            i**p*sum(j**p for j in labels)-i**(2*p) for p in range(1, d+1)), scale)
        assert h[i]*(s-1) == formula and (h[i]*clear).denominator == 1
    assert len(set(h.values())) == n
    return len(masks), len(pairs)


def trades(n, s):
    labels = list(range(n))
    ids = {frozenset(m): i for i, m in enumerate(combinations(labels, s))}
    pivots = {}
    count = 0
    for fixed in combinations(labels, s-2):
        rest = sorted(set(labels)-set(fixed))
        for i, j, u, v in combinations(rest, 4):
            for b, c in ((j, u), (u, j), (v, u)):
                a, d = i, next(iter({i, j, u, v}-{i, b, c}))
                e = fixed[0]
                g = next(x for x in rest if x not in {i, j, u, v})
                cube = {}
                for x, y, z in product(range(2), repeat=3):
                    m = frozenset((*fixed[1:], (a, b)[x], (c, d)[y], (e, g)[z]))
                    cube[m] = (-1)**(x+y+z)
                for l in range(3):
                    for f in combinations(labels, l):
                        assert sum(w for m, w in cube.items() if m.issuperset(f)) == 0
                row = {ids[m]: Q(w) for m, w in cube.items() if e in m}
                assert len(row) == 4
                while row:
                    p = min(row)
                    val = row[p]
                    if p not in pivots:
                        pivots[p] = {k: v0/val for k, v0 in row.items()}
                        break
                    for k, v0 in pivots[p].items():
                        row[k] = row.get(k, 0)-val*v0
                        if not row[k]:
                            del row[k]
                count += 1
    assert len(ids)-len(pivots) == n
    return count, len(pivots)


def boxes(g):
    # Product of indicators of subsets of coordinates, degree at most g-1.
    # Check all such monomials on the binary status cube, with unequal boxes.
    points = list(product((0, 1), repeat=g))
    sizes = [i+1 for i in range(g)]
    q = 2*g+1
    prob = {}
    for bits in points:
        p = Q(1)
        for bit, a in zip(bits, sizes):
            p *= Q(q-a if bit else a, q)
        prob[bits] = p
    assert sum(prob.values()) == 1 and min(prob.values()) == prob[points[0]]
    tests = 0
    for length in range(g):
        for sub in combinations(range(g), length):
            for pattern in product((0, 1), repeat=length):
                hit = [x for x in points if tuple(x[i] for i in sub) == pattern]
                assert sum((-1)**sum(x) for x in hit) == 0
                assert 2*sum(prob[x] for x in hit if not any(x)) <= sum(prob[x] for x in hit)
                tests += 1
    return tests


def budgets():
    s = 10**14
    n, d = 2*s**3-2*(s+2)-1, isqrt(s)
    t, q, e, intervals = 32, 16, 32, 32*d
    assert e+q*intervals*(t-1)+Q(2*t*s*(s-1), n-1) < s
    assert 34*(e+q*(1+Q((t-1)*(s+1), 2)))**2 < n-1


if __name__ == "__main__":
    for n0, s0 in [(8, 3), (9, 4), (12, 5), (14, 9)]:
        print("slice", n0, s0, "masks and pairs", *tilted(n0, s0))
    for n0, s0 in [(7, 3), (8, 4)]:
        print("trade count and rectangle rank", *trades(n0, s0))
    print("binary-box checks", sum(boxes(g) for g in range(2, 8)))
    budgets()
    print("both large-size inequalities strict")
