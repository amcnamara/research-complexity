"""Finite tests for the facet, the nested threshold count and the tied table.
No search for lifts. Only deterministic small examples and inequalities.
"""
from itertools import combinations, permutations, product
from math import comb
from hidden_cuts import rank, sub


def masks(m, k):
    return [sum(1 << i for i in t) for t in combinations(range(m), k)]


def slack(a, s):
    t = (a & s).bit_count()
    return (t-1)*(t-2)//2


def features(x):
    return tuple(x) + tuple(a*b for a, b in combinations(x, 2))


def bits(s, m):
    return tuple((s >> i) & 1 for i in range(m))


def facet():
    m = 4
    payload = [features(bits(s, m)) for s in range(2**m)]
    selectors = [(0, 0), (1, 0), (0, 1)]
    data = [(s, 0, 0) for s in range(2**m)] + [(0, 1, 0), (0, 0, 1), (0, 1, 1)]
    atoms = [(s, h, u, y) for s, h, u in data for y in selectors]
    words = [(1,) + features(payload[s] + (h, u) + y) for s, h, u, y in atoms]
    d = rank(words)
    faces = set()
    for labels in product(masks(m, 3), repeat=2):
        costs = [h*u + sum(y[j]*(slack(labels[j], s)-h-u) for j in range(2))
                 for s, h, u, y in atoms]
        ix = tuple(i for i, v in enumerate(costs) if not v)
        assert min(costs) == 0 and rank([words[i] for i in ix]) == d-1
        assert costs[0] == 0 and costs[1] == 1
        faces.add(ix)
    assert len(faces) == 16
    return len(atoms), d, len(faces)


def product_counts():
    # Mu has one-bit probability 1/3. Check every pair of events for m=3.
    m = 3
    sets = list(range(2**m))
    events = [tuple(x for x in sets if y >> x & 1) for y in range(2**len(sets))]
    masses = [sum(2**(m-x.bit_count()) for x in U) for U in events]
    count = 0
    for U, a in zip(events, masses, strict=True):
        for V, b in zip(events, masses, strict=True):
            pairs = sum(not (x & y) for x in U for y in V)
            assert pairs**7 * 3**m <= (a*b)**4
            if all((x & y).bit_count() != 1 for x in U for y in V):
                assert pairs <= 2**m
                assert pairs**8 * 3**m <= 2**m*(a*b)**4
            count += 1
    return count


def nested():
    # All column orders at m=3. Longest legal prefix for every row.
    # For each order, first-differing-bit rectangles partition the cover.
    m = 3
    n = 2**m
    total = too_many = 0
    for perm in permutations(range(n)):
        t = [next((j for j, y in enumerate(perm) if (x & y).bit_count() == 1), n)
             for x in range(n)]
        mass = 0
        for x in range(n):
            mass += sum(not (x & y) for y in perm[:t[x]])
            for j in range(n):
                hits = sum((j >> s) & 1 == 0 and (t[x] >> s) == (j >> s) + 1
                           for s in range(m+1))
                assert hits == (j < t[x])
        assert mass**8 <= (m+1)**8 * (2*3**7)**m
        too_many += mass > 2**m
        total += 1
    assert too_many
    return total, too_many


def cube():
    # Check products and paths on the small constant-weight masks.
    m, k = 6, 3
    A = masks(m, k)
    S = range(1, 2**m)
    aa = {a: features(bits(a, m)) for a in A}
    vv = {s: tuple(-x for x in bits(s, m)) + features(bits(s, m))[m:] for s in S}
    count = edges = 0
    changes = set()
    for s in S:
        ties = [a for a in A if (a & s).bit_count() == 1]
        if not ties:
            continue
        reach = {ties[0]}
        for _ in range(k):
            old = list(reach)
            for a in old:
                reach.update(b for b in ties if (a^b).bit_count() == 2)
        assert reach == set(ties)
        for a, b in combinations(ties, 2):
            if (a^b).bit_count() == 2:
                edges += 1
                changes.add(tuple((u-v)*t for u, v, t in zip(aa[a], aa[b], vv[s], strict=True)))
        for a, b in product(A, ties):
            vv_s = vv[s]
            val = sum(x*(1-y)*(1+t)+(1-x)*y*(1-t)
                      for x, y, t in zip(aa[a], aa[b], vv_s, strict=True))
            assert val == slack(a, s)+sum(abs(x-y) for x, y in zip(aa[a], aa[b], strict=True))
            count += 1
    return count, edges, rank(changes)


def interpolation():
    # Fixed mixed rows in a plane. Exact projected residuals, changing scales.
    x, y = (1, 2, 0, -2), (0, 1, 1, 1)
    def proj(v):
        return tuple(v[0]*a + v[2]*b for a, b in zip(x, y, strict=True))
    def zero(v):
        return sub(v, proj(v))
    cases = 0
    for p, q in product(range(-3, 4), repeat=2):
        for err in product(range(-1, 2), repeat=4):
            v = tuple(p*a+q*b+e for a, b, e in zip(x, y, err, strict=True))
            assert zero(v) == zero(err)
            assert max(map(abs, zero(v))) <= 4
            cases += 1
    return cases


if __name__ == '__main__':
    print('atoms, homogenized rank, facets', facet())
    print('product comparisons', product_counts())
    print('orders, orders beating a single rectangle', nested())
    print('tied cells, swaps, example rank', cube())
    print('interpolation cases', interpolation())
