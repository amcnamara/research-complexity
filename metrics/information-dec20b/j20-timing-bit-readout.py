"""Exact finite checks of the slice covariance proof. No external packages."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import comb, prod


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def block():
    # Direct channel evaluation with denominator 320 * 9^2 * 3^2.
    clean = {0: 62, 60: 125, 51: 8, 15: 125}
    laws = []
    for b in (0, 1):
        p = [0] * 64
        for x, mass in clean.items():
            x ^= 63 * b
            assert x.bit_count() % 4 == 2*b
            for e in range(16):
                p[x ^ e] += mass * prod(row[(e >> j) & 1] for j, row in
                                         enumerate([(5,4),(5,4),(2,1),(2,1)]))
        hist = [sum(p[y] for y in range(64) if y.bit_count() == k) for k in range(7)]
        assert hist == [8200, 29120, 50200, 58240, 50200, 29120, 8200]
        laws.append(p)
    return [u-v for u, v in zip(*laws)], hist


def intersection_data():
    # Ordered marked pairs by the two weights and their intersection.
    diff, hist = block()
    a = defaultdict(int)
    for y, u in enumerate(diff):
        for z, v in enumerate(diff):
            a[y.bit_count(), z.bit_count(), (y & z).bit_count()] += u*v
    return {key:v for key,v in a.items() if v}, dict(enumerate(hist))


def convolution(a, b):
    out = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            k = tuple(v+w for v, w in zip(i, j)) if isinstance(i, tuple) else i+j
            out[k] += x*y
    return {k: v for k, v in out.items() if v}


def row(n, r, m, a, hist):
    # Given total t, A[l] is signed pair mass at intersection l, including
    # the square of the XOR normalization and the two background draws.
    N = n-6*r
    h = N//2
    t = h+m
    bg = comb(N, h)
    den = hist[m]**2 * 4**(r-1) * bg
    counts = defaultdict(int)
    for l in range(m+1):
        coeff = a.get((m,m,l), 0)
        for z in range(h+1):
            counts[l+z] += coeff * comb(h,z) * choose(N-h,h-z)
    size = comb(n,t)
    assert sum(counts.values()) == 0
    action = {}
    for l, coeff in counts.items():
        valency = choose(t,l)*choose(n-t,t-l)
        if coeff:
            action[l] = F(coeff, den*valency)
    return t, action, size*F(counts[t],den)


def eigen(n, t, j, action):
    # Evaluate the action on product of j disjoint differences at a word
    # containing the first member of every pair. The product there is 1.
    return sum(a * sum((-1)**(j-i) * comb(j,i) * choose(t-j,l-i)
                       * choose(n-t-j,t-j-l+i) for i in range(j+1))
               for l, a in action.items())


def spectra():
    pair, hist = intersection_data()
    a, h = {(0,0,0):1}, {0:1}
    spectra_count = levels = positive = 0
    for r in range(1,5):
        a, h = convolution(a,pair), convolution(h,hist)
        assert sum(h.values()) == 233280**r
        for n in (20*r, 20*r+1, 42*r+3):
            B = comb(n,r)
            for m in h:
                t, action, trace = row(n,r,m,a,h)
                assert 0 <= trace <= 2*64**r
                total = 0
                for j in range(min(t,n-t)+1):
                    value = eigen(n,t,j,action)
                    mult = comb(n,j) - choose(n,j-1)
                    assert value >= 0 and (not value or r <= j <= 6*r)
                    if r <= j <= 6*r:
                        assert 2*mult >= B
                    total += value*mult
                    assert value*B <= 4*64**r
                    levels += 1
                    positive += bool(value)
                assert total == trace
                spectra_count += 1
    assert positive
    return spectra_count, levels, positive


def brute():
    # Tiny n=8 stress case for the identities (outside n >= 20r).
    # Three non-parity tables, including a sparse event and a selector
    # that changes with t. Compare every permutation to the pair formula.
    n = 8
    diff, _ = block()
    a, h = intersection_data()
    bits = [[int((13*x + (x ^ (x//4))**2) % 29 < 14) for x in range(256)],
            [int(x == 23) for x in range(256)],
            [((x >> (x.bit_count() % n)) ^ ((x >> 4) & (x >> 6))) & 1
             for x in range(256)]]
    acc = [[0]*7 for _ in bits]
    layouts = 0
    nonzero = [0]*len(bits)
    best_tv2 = 0
    for perm in permutations(range(n)):
        layouts += 1
        words = [0]
        for j in perm[:6]:
            words += [v+(1<<j) for v in words]
        gaps = [[0]*7 for _ in bits]
        for y, w in enumerate(words):
            u, v = w+(1<<perm[6]), w+(1<<perm[7])
            m = y.bit_count()
            for out, f in zip(gaps, bits):
                out[m] += diff[y]*(f[u]+f[v])
        best = 0
        for i, g in enumerate(gaps):
            for m in range(7):
                acc[i][m] += g[m]**2
            nonzero[i] += any(g)
            best = max(best, sum(map(abs,g)))
        best_tv2 += best**2
    assert all(nonzero)
    charge = F(0)
    for m in range(7):
        t, action, trace = row(n,1,m,a,h)
        size = comb(n,t)
        for i, f in enumerate(bits):
            yes = [x for x in range(256) if x.bit_count()==t and f[x]]
            avg = sum((action.get((y&z).bit_count(),0) for y in yes for z in yes), F()) / size
            assert avg == F(acc[i][m], layouts*(2*h[m])**2)
            charge += F(h[m],233280)*avg
    assert 0 < F(best_tv2,layouts*(2*233280)**2) <= charge
    return layouts, nonzero


if __name__ == "__main__":
    print("slices, levels, positive", spectra())
    print("layouts, detecting layouts per bit", brute())
