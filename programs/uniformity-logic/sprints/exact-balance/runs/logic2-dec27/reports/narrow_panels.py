"""Finite controls on Boolean test families, with exact rational arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import runpy

base = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                          "tickets/l2-clock-moving/amplify.py"))


def offsets():
    # m=4, D=4, degree s=6. Differences of two shifts have the
    # one-pair histogram although the tuple is far from independent.
    m, d, s = 4, 4, 6
    n = 1 << m
    f, shift = base["field"](s), base["shifts"](m, s)
    hist = Counter(x for row in shift for x in row)
    masks = [sum(v*(-1)**((i & k).bit_count()) for k, v in hist.items())
             for i in range(1, n)]
    assert all(0 <= h*4*d <= sum(hist.values()) for h in masks)
    samples = Counter()
    for a, c in product(range(1 << s), repeat=2):
        seq = tuple(shift[a][base["mul"](u, c, f)] for u in range(d))
        samples[seq] += 1
        assert seq[0] == 0 and seq[1] ^ seq[2] == seq[3]
    for i, j in combinations(range(d), 2):
        deltas = Counter()
        for seq, count in samples.items():
            deltas[seq[i] ^ seq[j]] += count
        assert hist == deltas
    assert all(sorted(r ^ k for r in range(n)) == list(range(n)) for k in hist)
    rows = Counter()
    for seq, count in samples.items():
        for r in range(n):
            rows[tuple(sorted(r ^ k for k in seq))] += count
    repeat = sum(count for row, count in rows.items() if len(set(row)) < d)
    assert 0 < repeat < sum(rows.values())
    least = 1
    for other in range(1, n):
        for sign in range(1, n):
            if (other & sign).bit_count() % 2 == 0:
                continue
            crossed = [0]*d
            for row, count in rows.items():
                x = sum((i & sign).bit_count() % 2 for i in row)
                y = x + row.count(0) - row.count(other)
                for j in range(min(x, y), max(x, y)):
                    crossed[j] += count
            least = min(least, Q(max(crossed), sum(rows.values())))
    assert least > 0
    return sum(rows.values()), repeat, least


def corr2(x, y, z):
    denom = x*(1-x)*y*(1-y)
    return (z-x*y)**2/denom if denom else Q(0)


def disjunction(x, y, z):
    # Probability of 00 after two independent ORs.
    a, b = 1-(1-x)**2, 1-(1-y)**2
    return a, b, a+b-1+(1-x-y+z)**2


def pair_laws():
    counts = [0]*5
    den = 20
    for i, j in product(range(den+1), repeat=2):
        for l in range(max(i+j-den, 0), min(i, j)+1):
            x, y, z = Q(i, den), Q(j, den), Q(l, den)
            p = x+y-2*z
            h = corr2(x, y, z)
            assert h <= max(p, 1-p)
            a, b, c = disjunction(x, y, z) if 2*x < 1 else (x*x, y*y, z*z)
            assert corr2(a, b, c) <= h
            counts[0] += 1
            if Q(1, 4) <= x <= Q(3, 4):
                assert Q(1, 4) <= a <= Q(3, 4)
                assert 7*corr2(a, b, c) <= h*(6+h)
                counts[1] += 1
            counts[2] += x != y
            counts[3] += z < x*y
            counts[4] += y in (0, 1)
    return counts


def lex():
    # Exact product law on four pairs. Take the least prefix crossing
    # 1/2 in decreasing integer order, using the same cutoff on both sides.
    count = 0
    for a, b, c in product(range(5), repeat=3):
        d = 4-a-b-c
        if d < 0 or c+d in (0, 4):
            continue
        pairs = [(0, 0)]*a + [(0, 1)]*b + [(1, 0)]*c + [(1, 1)]*d
        x, y, z = Q(c+d, 4), Q(b+d, 4), Q(d, 4)
        words = [(sum(u << j for j, (u, v) in enumerate(row)),
                  sum(v << j for j, (u, v) in enumerate(row)))
                 for row in product(pairs, repeat=4)]
        threshold = max(t for t in range(16) if sum(u >= t for u, _ in words) >= 128)
        X = Q(sum(u >= threshold for u, _ in words), 256)
        Y = Q(sum(v >= threshold for _, v in words), 256)
        Z = Q(sum(min(u, v) >= threshold for u, v in words), 256)
        assert 0 <= X-Q(1, 2) <= max(x, 1-x)**4
        assert corr2(X, Y, Z) <= corr2(x, y, z)
        count += 1
    return count


def rates():
    assert Q(7, 4)**64 > 2**33
    assert Q(15, 14)**512 > 2**32 and Q(13, 14)**28 < Q(1, 4)
    for k in range(1, 513):
        r, l = 1024+32*k, 4*k
        if k >= 128:
            assert (4*r+2*l)*(r+l+8) < 1024**2*k*k//128
        assert l*(2**(r+1)+1)*2**k < 2**(r+l+8)
        assert Q(3, 4)**l <= Q(1, 2)**k
    assert (4*32 + 2*4)*36*128 < 1024**2
    assert Q(9*128+1, 128)*Q(5, 2) < 23
    return 512


if __name__ == "__main__":
    print("expanded rows, repeated rows, minimum swap", offsets())
    print("pair laws, central, unequal, negative, deterministic Y", pair_laws())
    print("lexicographic controls, rate settings", lex(), rates())
