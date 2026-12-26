"""Finite stress tests for reverse.md, using only integers and rational costs."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, prod
from random import Random

from geometry import G, PLANES

TESTS = tuple((z, tuple(x for x in h if x != z), tuple(x for x in G if x not in h))
              for h in PLANES for z in h)
rng = Random(26122026)
stats = Counter()


def central(m):
    return comb(m, m//2)


def scale_squared(r):
    return prod(central(t)**2 for t in r)*max(1, sum(r)-1)


def bounded(x, sq):
    assert x <= 0 or x*x <= sq, (x, sq)


def cells(labels, weights):
    v = [0]*8
    for i, a in zip(labels, weights, strict=True):
        v[i] += a
    return v


def cut_counts():
    for n in range(201):
        for parity in (0, 1):
            x = sum(comb(n, k)*central(k)*central(n-k) for k in range(parity, n+1, 2))
            assert x <= central(n)**2 and (parity or x == central(n)**2)
            stats["counts"] += 1
        if n >= 5:
            for j in range(n+1):
                assert 4*max(1, j-1)*max(1, n-j-1) <= (n-1)**2


def clipped_rows(atoms):
    """Full and clipped cell vectors at all positive breakpoints."""
    buckets = [[] for _ in G]
    for i, x in atoms:
        if x:
            buckets[i].append(x)
    sums = []
    for b in buckets:
        b.sort()
        pref = [0]
        for x in b:
            pref.append(pref[-1]+x)
        sums.append(pref)
    full = [b[-1] for b in sums]
    for t in sorted(set(x for b in buckets for x in b)):
        a = []
        for b, s in zip(buckets, sums):
            k = bisect_right(b, t)
            a.append(s[k]+(len(b)-k)*t)
        yield t, full, a


def cost(atoms, with_quarter=False):
    """Sharp coefficient on this finite input. Each test is affine between caps."""
    m = r = Fraction(0)
    for t, f, a in clipped_rows(atoms):
        total = sum(f)
        ex = max(2*(a[i]+a[j]+a[k])-total-2*f[z] for z, (i, j, k), _ in TESTS)
        r = max(r, Fraction(ex, t))
        stats["product_cap_tests"] += len(TESTS)
        if with_quarter:
            cutoff = min(Fraction(total-sum(f[i] for i in subset), 4-size)
                         for size in range(4) for subset in combinations(G, size))
            m = max(m, (max(a)-cutoff)/t)
    return r, m


def atoms(case):
    if case % 5 == 0:
        return [(i, 1) for i in rng.sample(G, rng.randint(1, 8))]
    if case % 5 == 1:
        h = rng.choice(PLANES)
        return [(i, rng.choice((1, 1, 2, 4))) for i in h for _ in range(2)]
    a = [(rng.randrange(8), rng.randint(1, 9)) for _ in range(rng.randint(1, 16))]
    if case % 2:
        a.append((rng.randrange(8), sum(x for _, x in a)+7))
    return a


def products():
    """Arbitrary atom lists, with no quadratic premise. Check both product cases."""
    for trial in range(250):
        f, g = atoms(trial+2), atoms(trial)
        r1, m1 = cost(f, True)
        r2, m2 = cost(g, True)
        joint = [(i ^ j, x*y) for i, x in f for j, y in g]
        actual, _ = cost(joint)
        sums = [sum(x for i, x in g if i == j) for j in G]
        j = sums.index(max(sums))
        excess = 2*sums[j]-sum(sums)
        if excess <= 0:
            stats["half_balanced"] += 1
            assert actual <= 3*m1*r2
            continue
        rem = g.copy()
        fractions = Fraction(0)
        for idx in sorted(range(len(g)), key=lambda k: -g[k][1]):
            i, x = g[idx]
            if i != j or not excess:
                continue
            d = min(x, excess)
            rem[idx] = (i, x-d)
            fractions += Fraction(d, x)
            stats["partial"] += int(0 < d < x)
            excess -= d
        assert not excess
        assert sum(u != v for u, v in zip(g, rem)) == ceil(fractions)
        r0, _ = cost(rem)
        assert r0 <= 2*m2
        assert actual <= 6*m1*m2 + ceil(fractions)*r1
        stats["dominant"] += 1


def scores(n):
    words = tuple(range(1 << n))
    masks = [1 << i for i in range(n)]
    masks += [x | y for x, y in combinations(masks, 2)]
    for _ in range(3):
        beta = [rng.randint(-2, 2) for _ in masks]
        yield [sum(b*(-1)**((x & v).bit_count()) for b, v in zip(beta, masks))
               for x in words]
    yield [-(x.bit_count()-n//2)**2 for x in words]
    mask = rng.choice(words)
    yield [-((x ^ mask).bit_count()-n//2)**2 for x in words]


def systems(r):
    n = sum(r)
    blocks = tuple(((1 << r[i])-1) << sum(r[:i]) for i in range(3))
    labels = tuple(sum((((x & b).bit_count() & 1) << i) for i, b in enumerate(blocks))
                   for x in range(1 << n))
    for q in scores(n):
        lo, hi = min(q), max(q)
        yield blocks, labels, [1 << (x-lo) for x in q]
        yield blocks, labels, [int(x == hi) for x in q]


def split_pairs(r, b, lab, f, cap):
    """Compute full and clipped products directly, ordered by the flip mask."""
    words = range(len(f))
    raw, clip = [[0]*8 for _ in G], [[0]*8 for _ in G]
    for mask in words:
        v = lab[mask]
        sizes = [(mask & block).bit_count() for block in b]
        scale = scale_squared(sizes)*scale_squared([i-j for i, j in zip(r, sizes)])
        w = [f[x]*f[x ^ mask] for x in words]
        # All 2 by 2 minors involving a positive pivot vanish across this cut.
        p = max(words, key=w.__getitem__)
        for x in words:
            assert w[p]*w[x] == w[p ^ ((x ^ p) & mask)]*w[x ^ ((x ^ p) & mask)]
        c = cells(lab, w)
        a = cells(lab, [min(y, cap**2) for y in w])
        stats["masks"] += 1
        stats["zero_masks"] += int(w[p] == 0)
        for i in G:
            raw[v][i] += c[i]
            clip[v][i] += a[i]
            assert c[i] == c[i ^ v] and a[i] == a[i ^ v]
        if not v:
            for z, (i, j, k), _ in TESTS:
                bounded(2*(a[i]+a[j]+a[k])-sum(c)-2*c[z], 18**2*cap**4*scale)
                stats["equal_mask_tests"] += 1
        else:
            for i in G:
                rest = sum(c)-c[i]-c[i ^ v]
                assert rest % 2 == 0
                bounded(a[i]-rest//2, 4*cap**4*scale)
                stats["unequal_mask_tests"] += 1
    return raw, clip


def compare(r, lab, f, cap, pairs):
    raw, clip = pairs
    F = cells(lab, f)
    A = cells(lab, [min(x, cap) for x in f])
    sq = scale_squared(r)*cap**2
    for v, i in product(G, repeat=2):
        assert raw[v][i] == F[i]*F[i ^ v]
        assert clip[v][i] >= A[i]*A[i ^ v]
    for z, triple, outside in TESTS:
        full = sum(F[i] for i in triple)
        a = sum(A[i] for i in triple)
        b, c, d = full-a, F[z], sum(F[i] for i in outside)
        signed = 2*a-sum(F)-2*c
        assert signed == a-b-3*c-d
        bounded(signed, 16*sq)
        for i in triple:
            bounded(A[i]-c-d, sq)
        Y = a*a-sum(F[i]**2-A[i]**2 for i in triple)-3*c*c-d*d-2*c*full
        diag = 2*sum(A[i]**2 for i in triple)-sum(u*u for u in F)-2*c*c
        mixed = 0
        for i, j in combinations(triple, 2):
            v = i ^ j
            assert (z ^ v) in triple
            reps = [k for k in outside if k < (k ^ v)]
            assert len(reps) == 2
            sub = F[z]*F[z ^ v]+sum(F[k]*F[k ^ v] for k in reps)
            assert sub == (sum(raw[v])-raw[v][i]-raw[v][j])//2
            term = A[i]*A[j]-sub
            if sum(r) >= 5:
                assert term <= sq
            mixed += term
        assert Y == diag+2*mixed
        if signed > 0 and signed*signed >= sq:
            assert Y >= signed*signed
            stats["square_branch"] += 1
        if sum(r) >= 5:
            assert diag <= 9*sq and Y <= 15*sq
        stats["expansions"] += 1


def main():
    products()
    cut_counts()
    for r in [(0, 0, 0), (1, 0, 0), (1, 1, 1), (1, 1, 2), (1, 2, 2),
              (0, 2, 4), (2, 2, 2), (2, 3, 2), (4, 2, 2), (3, 3, 3)]:
        for b, lab, f in systems(r):
            stats["scores"] += 1
            vals = sorted(set(x for x in f if x))
            caps = {1, vals[len(vals)//2], max(vals)}
            for t in sorted(caps):
                pairs = split_pairs(r, b, lab, f, t)
                compare(r, lab, f, t, pairs)
    assert all(stats[k] > 0 for k in ("zero_masks", "dominant", "partial", "half_balanced",
                                      "square_branch", "unequal_mask_tests"))
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
