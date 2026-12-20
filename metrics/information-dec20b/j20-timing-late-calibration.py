"""Exact phase, support, margin and adaptive-history controls. Standard library."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(s, a):
    return s*a[0], s*a[1]


def phase(n):
    return [(1, 0), (0, 1), (-1, 0), (0, -1)][n % 4]


def modulation(k, weight, r):
    """10^k times clean modulation. Keep the first r coefficients to remove."""
    coeff = [(1, 0)] + [(0, 0)]*(r-1)
    for j in range(k):
        s = -1 if j < weight else 1
        for h in reversed(range(r)):
            c = mul(coeff[h], (9, 3*s))
            if h:
                c = add(c, mul(coeff[h-1], (1, -3*s)))
            coeff[h] = c
    return (10**k - sum(x for x, y in coeff), -sum(y for x, y in coeff))


def support(k, r):
    """Direct bit noise, demodulation then signed summation over each mask."""
    m = 1 << k
    v = [mul(phase(x.bit_count()), modulation(k, x.bit_count(), r)) for x in range(m)]
    for j in range(k):
        v = [add(scale(3, v[x]), v[x ^ (1 << j)]) for x in range(m)]
    u = [mul(phase(-x.bit_count()), v[x]) for x in range(m)]
    for j in range(k):
        d = 1 << j
        u = [add(u[x ^ d], scale(-1, u[x])) if x & d else add(u[x], u[x ^ d])
             for x in range(m)]
    assert any(a != (0, 0) for a in u)
    assert all(not (x or y) for j, (x, y) in enumerate(u) if j.bit_count() < r)
    # Every mask of degree exactly r has only one possible high subset.
    # Noise on a high factor gives -i/5; the low constant term is 3/4.
    a = scale(m * 40**k // (5**r * 4**(k-r)) * 3**(k-r), phase(-r))
    assert all(c == a for j, c in enumerate(u) if j.bit_count() == r)
    return m


def rotation(n):
    """Gaussian integer in direction i exp(-i pi n/4). Normalize by sqrt of norm."""
    return mul(phase(1-n//2), (1, -1) if n % 2 else (1, 0))


def large(k):
    """Check rotated margin and exact centering on both parities of n."""
    r = k//200
    den = 10**k
    vals = [modulation(k, w, r) for w in range(k+1)]
    raw_fail = 0
    for extra in range(3):
        n = k + extra
        rot = rotation(n)
        norm = rot[0]**2+rot[1]**2
        gap = total = unrotated = 0
        for w, v in enumerate(vals):
            assert 64*((v[0]-den)**2+v[1]**2) <= den**2
            for b in range(extra+1):
                h = mul(rot, phase(w+b))
                z = mul(h, v)[0]
                assert z == -mul(mul(rot, phase(n-w-b)), vals[k-w])[0]
                assert (3*z)**2 < norm*(4*den)**2
                count = comb(k, w)*comb(extra, b)
                gap += 3*z*h[0]*count
                total += z*count
                unrotated += mul(phase(w+b), v)[0]*count
        assert total == 0
        raw_fail += int(unrotated != 0)
        value = F(gap, 4*den*2**n*norm)
        assert value >= F(9, 32)
    assert raw_fail > 0
    return raw_fail


def tv(p, q):
    return sum(abs(p.get(x, 0) - q.get(x, 0)) for x in p.keys() | q.keys())/2


def histories():
    """One bit and free total on fresh words. Keep layout fixed across three shots."""
    n, k, r = 6, 3, 1
    N = 1 << n
    null = [F(1, N)]*N
    sites = list(combinations(range(n), k))
    cells = {}
    for a in range(n):
        for j in (0, 1):
            cells[a, j] = [(y.bit_count(), ((y >> a) & 1) ^
                              (j & (y >> ((a+1) % n)) & (y >> ((a+3) % n))))
                             for y in range(N)]

    def record(p, f):
        ans = defaultdict(F)
        for o, v in zip(cells[f], p):
            ans[o] += v
        return dict(ans)

    ref = {f: record(null, f) for f in cells}
    leaves = changes = 0
    for marked in sites:
        mask = sum(1 << j for j in marked)
        # Small-instance stress test with safe amplitude 1/4.
        d = [F(mul(mul(rotation(n), phase(x.bit_count())),
                   modulation(k, (x & mask).bit_count(), r))[0],
               4*N*10**k) for x in range(N)]
        for j in marked:
            d = [(3*d[x]+d[x ^ (1 << j)])/4 for x in range(N)]
        assert sum(d) == 0 and all(abs(t) < null[0] for t in d)
        rows = {s: {f: record([u+s*v for u, v in zip(null, d)], f)
                    for f in cells} for s in (-1, 1)}
        assert all(rows[1][f][o]+rows[-1][f][o] == 2*ref[f][o]
                   for f in cells for o in ref[f])
        for seed in range(3):
            paths = {s: {(): F(1)} for s in (-1, 0, 1)}
            cost = F(0)
            for depth in range(3):
                nxt = {s: {} for s in paths}
                for h, q in paths[0].items():
                    a = (seed + sum(t+2*b for t, b in h)) % n
                    f = a, (seed+depth+sum(b for t, b in h)) % 2
                    cost += q*tv(rows[1][f], ref[f])
                    for o, v in ref[f].items():
                        nxt[0][h+(o,)] = q*v
                        for s in (-1, 1):
                            nxt[s][h+(o,)] = paths[s][h]*rows[s][f][o]
                paths = nxt
                assert all(sum(p.values()) == 1 for p in paths.values())
                assert max(tv(paths[s], paths[0]) for s in (-1, 1)) <= cost
                assert tv(paths[1], paths[-1]) <= 2*cost
            leaves += len(paths[0])
            changes += any(paths[1][h]+paths[-1][h] != 2*v for h, v in paths[0].items())
    assert changes == 3*len(sites)
    return leaves, changes


if __name__ == "__main__":
    assert (F(19, 20)+F(1, 96))*F(51, 50) < F(49, 50)
    assert F(51, 50)**200 >= 32 and F(49, 50)**200 < F(1, 8)
    print("Walsh masks", sum(support(k, r) for k in range(1, 10) for r in range(1, k+1)))
    ks = (200, 399, 400, 600)
    print("large marked weights", sum(k+1 for k in ks),
          "uncentered without rotation", sum(large(k) for k in ks), "of", 3*len(ks))
    print("reference leaves and non-null repeated mixtures", histories())
