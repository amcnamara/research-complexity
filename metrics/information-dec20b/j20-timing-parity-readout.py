"""Exact tests of one public parity plus a simultaneous noisy Hamming weight."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, prod


def dot(s, x):
    return (s & x).bit_count() % 2


def laurent(qs, s):
    coeff = {0: F(1)}
    for j, q in enumerate(qs):
        nxt = defaultdict(F)
        d = 1-2*q
        for t, x in coeff.items():
            if s >> j & 1:
                nxt[t-1] += x*q/(2*d)
                nxt[t+1] -= x*q/(2*d)
            else:
                nxt[t-1] -= x*q/(2*d)
                nxt[t] += x*(1-q)/d
                nxt[t+1] -= x*q/(2*d)
        coeff = nxt
    return coeff


def flip_probs(qs):
    return [prod(q if e >> j & 1 else 1-q for j, q in enumerate(qs))
            for e in range(1 << len(qs))]


def correction(qs):
    n = len(qs)
    a = prod(1-2*q for q in qs)
    coeff = [laurent(qs, s) for s in range(1 << n)]
    norms = [sum(map(abs, v.values())) for v in coeff]
    for s, h in enumerate(norms):
        assert h*a <= prod(q for j, q in enumerate(qs) if s >> j & 1)
    assert sum(norms)**2*a**3 <= 1
    assert sum(2**s.bit_count()*h for s, h in enumerate(norms))*a*a <= 1

    # Reconstruct even the off-range powers at each possible raw output.
    inv = []
    for y in range(1 << n):
        col = defaultdict(F)
        for s, vector in enumerate(coeff):
            for t, v in vector.items():
                col[t+y.bit_count()] += (-1)**dot(y, s)*v
        assert all(not v for t, v in col.items() if t < 0 or t > n)
        inv.append([col[t] for t in range(n+1)])
    probs = flip_probs(qs)
    for x in range(1 << n):
        for k in range(n+1):
            assert sum(p*inv[x ^ e][k] for e, p in enumerate(probs)) == int(k == x.bit_count())
    return 1 << n


def block():
    # Pair 0 uses the lowest two bits. Compute clean and noisy distributions directly.
    support = {0: 62, 60: 125, 51: 8, 15: 125}
    flips = flip_probs([F(4, 9)]*2+[F(1, 3)]*2+[F(0)]*2)
    laws = []
    for b in (0, 1):
        out = [F(0)]*64
        for x, v in support.items():
            x ^= b*63
            assert x.bit_count() % 4 == 2*b
            for e, p in enumerate(flips):
                out[x ^ e] += v*p/320
        hist = [sum(p for y, p in enumerate(out) if y.bit_count() == k) for k in range(7)]
        assert [h*233280 for h in hist] == [8200, 29120, 50200, 58240, 50200, 29120, 8200]
        laws.append(out)

    signed = []
    for s in range(64):
        sig = [F(0)]*7
        for y, (u, v) in enumerate(zip(*laws)):
            sig[y.bit_count()] += (-1)**dot(s, y)*(u-v)
        assert all((t*233280).denominator == 1 for t in sig)
        signed.append([int(t*233280) for t in sig])

    # Two hidden blocks and one fair pair. Conditional parity mean
    # difference at a fixed total is proportional to the product polynomial.
    detectable = []
    for s in range(1 << 14):
        left, right, pair = s & 63, s >> 6 & 63, s >> 12
        col = [0]*13
        if pair in (0, 3):
            for k, x in enumerate(signed[left]):
                for j, y in enumerate(signed[right]):
                    col[k+j] += x*y
        if not left or not right or left == 63 or right == 63 or pair in (1, 2):
            assert not any(col)
        detectable.append(any(col))
    assert all(detectable[s] == detectable[s ^ 16383] for s in range(16384))
    return sum(detectable)


def placements():
    cases = 0
    for n in (63, 72, 100, 151, 262):
        for r in range(1, n//20+1):
            h = 6*r+n%2
            bg = n-h
            def paired(k):
                return F(comb(bg//2, k//2), comb(bg, k)) if k % 2 == 0 else F(0)
            for k in range(0, bg, 2):
                assert paired(k+2)*(bg-k-1) == paired(k)*(k+1)
            for s in range(n//2+1):
                # Upper bound by exact counts of subsets with at least r marks
                # containing only whole background pairs. Block positions ignored.
                good = sum(comb(h, j)*comb(bg//2, (s-j)//2)
                           for j in range(r, min(s, h)+1) if (s-j) % 2 == 0)
                p = F(good, comb(n, s))
                if s <= 9*r:
                    assert p <= comb(h, r)*F(s, n)**r <= F(162*r, n)**r
                else:
                    assert p <= paired(2*r) <= F(4*r, n)**r
                cases += 1
    for r in (2, 3, 6, 12, 24):
        n = 729**r
        assert 3*n**(r//2)*(162*r)**r < n**r
    return cases


if __name__ == "__main__":
    arrays = [[F(1, 4)]*j for j in range(1, 7)]
    arrays += [[F(0), F(1, 7), F(2, 5), F(4, 9), F(1, 10)],
               [F(4, 9)]*2+[F(1, 3)]*2+[F(0)]*2]
    print("exact inverse columns", sum(map(correction, arrays)))
    print("two-block detectable masks of 16384", block())
    print("placement bounds", placements())
