"""The optional link by direct signed atoms. All coordinates in the
projection are actual raw bits. A 'row' includes every internal cut of
the first left port. The column contains the right activity endpoint.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial

from panel import faces


def assignments(n):
    # Integer masses in units of 1/n!. Image on z, row zero, column zero.
    for s in range(n+1):
        wt = (-1)**(n-s)*factorial(n-s)
        for cols in combinations(range(n), s):
            for rows in permutations(range(n+1), s):
                left, right = dict(zip(rows, cols)), dict(zip(cols, rows))
                acts = [int(j in right) for j in range(n)]
                row = [int(left.get(0, -1) >= j) for j in range(1, n)]
                col = [int(right.get(0, -1) >= i) for i in range(1, n+1)]
                bits = acts+row+col
                yield sum(b << i for i, b in enumerate(bits)), wt, (0 not in left)


def audit(n):
    width = 3*n-1
    den = factorial(n)
    raw = [0]*(1 << width)
    missing = raw.copy()
    for mask, value, miss in assignments(n):
        raw[mask] += value
        if miss:
            missing[mask] += value
    assert sum(raw) == den
    assert sum(missing) == 0

    # Compare the entire restriction to the signed differences on the n!
    # perfect matchings that omit row zero. Each retained subset is explicit.
    other = [0]*(1 << width)
    for perm in permutations(range(1, n+1)):
        for a in range(1 << n):
            t = (1 << perm[0])-1 if a & 1 else 0
            other[a | (t << (2*n-1))] += (-1)**(n-a.bit_count())
    assert missing == other
    if n > 4:
        print(n, "direct signed projections agree", len(raw))
        return

    stats = Counter()
    peak = F(0)
    for x, v, r in faces(raw, missing):
        k = width-x.count(-1)
        stats["masks"] += 1
        assert abs(v) <= den << k
        if abs(v) > den:
            stats["amplify"] += 1
        if r:
            assert k >= n and abs(r) <= den
        row, col = (1,)+x[n:2*n-1]+(0,), (x[0],)+x[2*n-1:]+(0,)
        if any(a == 0 and b == 1 for cuts in (row, col)
               for a, b in zip(cuts, cuts[1:])):
            assert not v
        if -1 not in row[:2]+col[:2] and ((row[:2] == (1, 0)) != (col[:2] == (1, 0))):
            assert v == r
            stats["mismatch"] += 1
            price = F(abs(v), den << k)
            peak = max(peak, price)
    assert peak == F(1, 2**(n+2))
    print(n, dict(stats), "first-pair peak", peak)


if __name__ == "__main__":
    for n in range(2, 6):
        audit(n)
    n = 32
    # All patterns of positive and negative retention tests by counts.
    cases = 0
    for h in range(n+1):
        for d in range(n-h+1):
            signed = sum((-1)**r * comb(d, r) * F(n+1, n+1-h-r) for r in range(d+1))
            assert signed == F((-1)**d*(n+1), (n+1-h)*comb(n-h, d))
            assert abs(signed) <= h+1 <= 2**h
            cases += 1
    print(n, "retention count pairs", cases)
