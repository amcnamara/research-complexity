"""Finite examples for selection.md. All weights are unnormalized integers."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb


def edges(law):
    y = Counter()
    for a, w in law.items():
        for e in combinations(sorted(a), 2):
            y[e] += w
    return y


def degrees(y):
    h = Counter()
    for (i, j), w in y.items():
        h[i] += w
        h[j] += w
    return h


def loss_numerator(y, r, s):
    h = degrees(y)
    return (2*sum(y.values()) - r*sum(h[i] for i in s)
            + r*(r-1)*sum(y[i, j] for i, j in combinations(sorted(s), 2)))


def orbit_column(cells, counts):
    """Integer column of the full fixed-count orbit."""
    k = sum(map(len, cells))
    sizes = [len(c) for c in cells]
    assert len(set().union(*cells)) == k
    for u, v in combinations(range(k), 2):
        val = 1
        for c, n, b in zip(cells, sizes, counts):
            a = int(u in c) + int(v in c)
            val *= comb(n-a, b-a) if b >= a else 0
        yield (u, v), val


def small_orbits():
    k, r = 9, 3
    cells = [set(range(3)), {3, 4}, {5}, {6, 7, 8}]
    blocks = defaultdict(Counter)
    for a in combinations(range(k), r):
        blocks[tuple(len(set(a) & c) for c in cells)][a] += 1
    for b, law in blocks.items():
        assert Counter(dict(orbit_column(cells, b))) == edges(law)
    return len(blocks)


def stability(m, groups, copies):
    r = 2*copies*groups*m
    q = groups*m
    p = list(range(r, 2*r-2))
    anchors = list(range(2*r-2, 2*r-2+copies))
    extra = list(range(2*r-2+copies, 2*r-2+2*copies))
    blocks = [set(range(2*copies*i, 2*copies*(i+m), 2*copies))
              for i in range(0, q, m)]
    main = {tuple(sorted(a.union(p[:r-m]))) for a in blocks}
    masks = Counter({a: 1 for a in main})
    w = 10*groups*(m+copies+1)**2
    for i in range(q):
        for j in range(copies):
            for h in range(copies, 2*copies):
                pair = [2*copies*i+j, 2*copies*i+h]
                masks[tuple(pair+p)] += w
                for a in anchors:
                    for omit in p[:2]:
                        masks[tuple(pair+[a]+[u for u in p if u != omit])] += w
    for a in anchors:
        for u in extra:
            masks[tuple([a, u]+p)] += w
    y = edges(masks)
    high = degrees(y)
    # Check a strict threshold separating the common padding.
    lo = min(high[i] for i in p)
    cell = {i for i in range(3*r) if high[i] >= lo}
    assert cell == set(p)
    found = set()
    for i in range(3*r):
        odd = [v for v in range(3*r) if v != i and y[tuple(sorted((i, v)))] % 2]
        if len(odd) == r-1:
            found.add(tuple(sorted([i]+odd)))
    assert main <= found
    for a in masks:
        assert len(set(a)) == r
        assert tuple(sorted(a)) in found or len(set(a) ^ cell) <= 4
    return len(masks)


def four_cycle(r):
    # A small exhaustive replay. The asymptotic bound in the note uses r >= 7.
    k = 3*r
    s, t = set(range(r)), set(range(r, 2*r))
    special = {0, 1, r, r+1}
    raw = Counter({a: 256 for a in combinations(range(k), r)
                   if len(set(a) & s) in (1, 2)})
    base = edges(raw)
    assert max(degrees(base)[i] for i in s) < min(
        degrees(base)[i] for i in range(k) if i not in s)
    law = raw.copy()
    for i, j, w in [(0, 0, 1), (1, 0, -1), (0, 1, -1), (1, 1, 1)]:
        a = tuple(sorted((t-{r, r+1}) | {0 if i else r, 1 if j else r+1}))
        law[a] += w
    plus = edges(law)
    minus = Counter({e: 2*base[e]-plus[e] for e in base})
    assert all(v >= 0 for v in law.values())
    assert min(minus.values()) > 0
    assert degrees(base) == degrees(plus) == degrees(minus)
    assert [loss_numerator(y, r, s) for y in (minus, base, plus)] == [
        -r*(r-1), 0, r*(r-1)]
    cells = [{a} for a in sorted(special)] + [s-special, set(range(k))-s-special]
    for target, masks in [(base, raw), (plus, law)]:
        by_count = Counter()
        for mask, w in masks.items():
            by_count[tuple(len(set(mask) & c) for c in cells)] += w
        from fractions import Fraction
        from math import prod
        out = Counter()
        for counts, w in by_count.items():
            size = prod(comb(len(c), j) for c, j in zip(cells, counts))
            for e, n in orbit_column(cells, counts):
                out[e] += Fraction(w*n, size)
        assert out == target
    return len(law)


def contraction():
    checks = 0
    for m in range(1, 61):
        for j in range(m+1):
            g = (j-1)*(j-2)//2
            assert (m-j)*g + 3*comb(j, 3) == m*g
            assert j*g == 3*comb(j, 3)
            checks += 1
    return checks


if __name__ == "__main__":
    print("Orbit columns", small_orbits())
    print("Visible main and auxiliary masks", stability(4, 2, 3))
    print("Unit perturbation masks", four_cycle(5))
    print("Contraction checks", contraction())
