"""Exhaustive full-cube comparisons for (1)--(8). No external packages."""
from functools import cache
from itertools import product
from math import comb


@cache
def monotone(n):
    if n == 0:
        return ((False,), (True,))
    return tuple(l + r for l, r in product(monotone(n - 1), repeat=2)
                 if all(not a or b for a, b in zip(l, r)))


def bits(x):
    while x:
        i = x & -x
        yield i
        x ^= i


def inside(x, y):
    return x & ~y == 0


def terms(g):
    return tuple(x for x, on in enumerate(g)
                 if on and all(not g[x ^ i] for i in bits(x)))


def dual(g):
    return tuple(not b for b in reversed(g))


def height(g, h):
    # Longest single-coordinate chain in g & ~h.
    rank = [0] * len(g)
    for y, on in enumerate(g):
        if on and not h[y]:
            rank[y] = 1 + max((rank[y ^ i] for i in bits(y)), default=0)
    return max(rank)


def test(n):
    fs = monotone(n)
    allbits = (1 << n) - 1
    words = tuple(range(allbits + 1))
    sums = [sum(comb(n, i) for i in range(j + 1)) for j in range(n + 2)]
    assert len(fs) == (2, 3, 6, 20, 168)[n]
    boundary = {h: terms(h) for h in fs}
    costs = {}
    good = {}
    certs = pairs = 0

    for g in fs:
        # Enumerate subfamilies of actual minimal ones for the optimum.
        def covers(vs, above):
            return all(any(inside(v, y) for v in vs) for y in above)

        deepest = [max(((x ^ y).bit_count() for x in words if g[x] and inside(x, y)),
                       default=-1) for y in words]
        target = [tuple(y for y in words if deepest[y] >= q) for q in range(n + 2)]
        subsets = [tuple(v for j, v in enumerate(boundary[g]) if code >> j & 1)
                   for code in range(1 << len(boundary[g]))]
        c = [min(len(vs) for vs in subsets if covers(vs, t)) for t in target]
        assert c[0] == len(boundary[g]) and c[-1] == 0
        costs[g] = min(c[q] + sums[q] for q in range(n + 2))

        good[g] = []
        for h in fs:
            p, q = height(h, g), height(g, h)
            pairs += 1
            joint = terms(tuple(a and b for a, b in zip(g, h)))
            expanded = tuple(v for v in words if g[v] and any(
                inside(u, v) and (u ^ v).bit_count() <= p for u in boundary[h]))
            assert set(joint) <= set(expanded)
            assert covers(joint, target[q])
            assert c[q] <= len(joint) <= len(expanded) <= len(boundary[h]) * sums[p]
            # Every antichain of high words gives an increasing h below g.
            if all(not on or g[i] for i, on in enumerate(h)):
                for budget, t in enumerate(target):
                    ok = covers(boundary[h], t)
                    assert ok == (q <= budget)
                    if ok:
                        good[g].append((budget, boundary[h]))
                        certs += 1

    strict = 0
    for g in fs:
        p = min((1 + min(len(boundary[h]), len(boundary[dual(h)]))) *
                sums[max(height(g, h), height(h, g))] for h in fs)
        r = min(costs[g], costs[dual(g)])
        assert r <= p and 4 * p <= (r + 1)**2
        strict += int(r < p)

    assert strict == 0  # first strict example is majority on five inputs
    triples = checked = no_masks = too_short = 0
    if n <= 3:
        for g, a, b in product(fs, repeat=3):
            if any(ai and not bi for ai, bi in zip(a, b)):
                continue
            f = tuple(a[x] if g[x] else b[x] for x in words)
            if f not in fs:
                continue
            triples += 1

            @cache
            def down(j, used, x):
                if not j or not b[x]:
                    return b[x]
                off = sum(i for i in bits(allbits ^ used)
                          if not down(j - 1, used | i, x & ~i))
                return not g[off]

            for q, vs in good[g]:
                for x in words:
                    root = a[x] or down(q, 0, x)
                    mask = all(a[x | v] for v in vs)
                    assert (root and mask) == f[x]
                    checked += 1
                    no_masks += int(root != f[x])
                    if q:
                        bad = (a[x] or down(q - 1, 0, x)) and mask
                        too_short += int(bad != f[x])
            down.cache_clear()
    print(n, len(fs), pairs, certs, strict, triples, checked, no_masks, too_short)
    if n == 3:
        assert triples == 2288 and no_masks and too_short


def first_strict():
    from itertools import combinations
    fs = monotone(5)
    g = tuple(x.bit_count() >= 3 for x in range(32))
    assert g == dual(g)
    p = min((1 + min(len(terms(h)), len(terms(dual(h))))) *
            sum(comb(5, i) for i in range(1 + max(height(g, h), height(h, g))))
            for h in fs)
    one = [y for y in range(32) if y.bit_count() >= 4]
    c = next(j for j in range(11) if any(
        all(any(inside(x, y) for x in vs) for y in one)
        for vs in combinations(terms(g), j)))
    r = min(1 + len(terms(g)), 6 + c)  # larger radii cost at least 16
    assert (p, r) == (11, 9)
    print("five-input majority", len(fs), "representatives, P", p, "R", r)


if __name__ == "__main__":
    print("n guards ordered-guard-pairs covers R<P triples evaluations no-masks short")
    for n in range(5):
        test(n)
    first_strict()
