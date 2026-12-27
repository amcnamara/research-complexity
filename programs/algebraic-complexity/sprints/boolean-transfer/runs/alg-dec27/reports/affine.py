"""Supervisor controls for the depth-four restriction. Python 3.12+, no packages."""
from fractions import Fraction
from itertools import permutations, product
from math import comb


def partitions(n, cap):
    if not n:
        yield ()
    for x in range(min(n, cap), 0, -1):
        for tail in partitions(n - x, x):
            yield (x,) + tail


def weighted_count(parts, m):
    # Coefficient of z^m, one factor per block. k hits pay 2^max(k-1,0).
    p = [1] + [0]*m
    for b in parts:
        p = [sum(p[t-k]*comb(b, k)*2**max(0, k-1)
                 for k in range(min(b, t)+1)) for t in range(m+1)]
    return p[m]


def det(a):
    if not a:
        return 1
    return sum((-1)**j * v * det([row[:j]+row[j+1:] for row in a[1:]])
               for j, v in enumerate(a[0]))


def check():
    for m in (2, 3, 4):
        n = 2*m*m
        count = 0
        for blocks in partitions(n, n):
            total = weighted_count(blocks, m)
            assert total <= comb(n, m) * 2**(blocks[0]-1)
            count += 1
        print(m, n, count, "uniform partition moments")

    # All affine injections of the binary plane into five binary coordinates.
    n = 32
    seen = [set() for _ in range(4)]
    moment = 0
    for a, b, c in permutations(range(n), 3):
        w = (a, b, c, a ^ b ^ c)
        for i in range(4):
            seen[i].add(w[:i]+w[i+1:])
        moment += 2**(4-len({t//2 for t in w}))
        diff = a ^ b
        assert tuple(t ^ diff for t in w) == (w[1], w[0], w[3], w[2])
        assert {t ^ diff for t in range(n) if t not in w}.isdisjoint(w)
    assert all(len(s) == n*(n-1)*(n-2) for s in seen)
    print("triple projection sizes", [len(s) for s in seen])
    words = list(product(range(2), repeat=2))
    a = [[2**sum(i == j for i, j in zip(left, right))
          for right in words] for left in words]
    assert det(a) == 81
    # A fixed perfect matching has two hits per touched pair on the
    # rare event that its difference lies in the live direction space.
    assert Fraction(moment, len(seen[0])) == Fraction(40, 31)
    assert weighted_count((2,)*16, 4) == 16*comb(16, 4) + 8*16*comb(15, 2) + 4*comb(16, 2)
    print("four-live-bit flattening determinant", det(a))


if __name__ == "__main__":
    check()
