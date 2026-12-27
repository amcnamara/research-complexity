"""Finite combinatorial checks for balls.md. All probabilities are rational."""

from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial


@cache
def hits(d, k, a):
    """Walk probability with d remaining fair signed steps and k fair losses."""
    if a <= 0:
        return Fraction(1)
    if a > d:
        return Fraction(0)
    p = 0
    if d:
        p += d * (hits(d-1, k, a-1) + hits(d-1, k, a+1))
    if k:
        p += k * (hits(d, k-1, a) + hits(d, k-1, a+1))
    return p / (2*(d+k))


def swap(word, i, j):
    return word ^ (i | j) if bool(word & i) != bool(word & j) else word


def stable(m, fam, a):
    """Replay both shifts, checking all ordered pairs after each operation."""
    bits = [1 << i for i in range(m)]
    count = len(fam)
    while True:
        old = fam
        for bit in bits:
            fam = {(x, c) if (x | bit, c) in fam else (x | bit, c) for x, c in fam}
            assert len(fam) == count
            assert all(m-((x ^ y) | c).bit_count() >= a for x, c in fam for y, _ in fam)
        if old == fam:
            break

    def rank(x, c, bit):
        return 2*bool(x & bit) + (not c & bit)

    while True:
        old = fam
        for i, j in combinations(bits, 2):
            new = set()
            for x, c in fam:
                target = swap(x, i, j), swap(c, i, j)
                new.add(target if rank(x, c, i) < rank(x, c, j) and target not in fam
                        else (x, c))
            fam = new
            assert len(fam) == count
            assert all((x & ~c & y).bit_count() >= a for x, c in fam for y, _ in fam)
        if old == fam:
            break
    prefixes = [(1 << t) - 1 for t in range(m+1)]
    for x, c in fam:
        assert max((x & s).bit_count() + (x & ~c & s).bit_count() - s.bit_count()
                   for s in prefixes) >= a


def families(m):
    """All row supports. Include every compatible mask for each supported row."""
    size = 1 << m
    checks = 0
    for k in range(m+1):
        masks = [c for c in range(size) if c.bit_count() == k]
        for a in range(1, m-k+1):
            cap = hits(m-k, k, a) * size * comb(m, k)
            assert cap.denominator == 1
            # For each pair precompute the set of rows violating (3).
            tests = [(x, c, sum(1 << y for y in range(size) if m-((x ^ y) | c).bit_count() < a))
                     for x in range(size) for c in masks]
            for support in range(1, 1 << size):
                fam = {(x, c) for x, c, bad in tests if support >> x & 1 and not support & bad}
                assert len(fam) <= cap
                if m <= 3:
                    stable(m, fam, a)
                checks += 1
    return checks


def rectangles(n):
    """All signatures and all orders/centers for a representative input.
    Row bit flips and coordinate permutations preserve the random construction.
    Test the minimum s-count on each row ball by enumerating *all* other rows.
    """
    size = 1 << n
    positions = range(n)
    prefix_lists = [[sum(1 << i for i in order[:t]) for t in range(n+1)]
                    for order in permutations(positions)]
    count = 0
    for k0 in range(n+1):
        for k1 in range(n-k0+1):
            k = k0+k1
            for d1 in range(n-k+1):
                # Table codes are the actual entries at addresses 0 and 1.
                tables = [(0, 0)]*k0+[(1, 1)]*k1+[(1, 0)]*d1+[(0, 1)]*(n-k-d1)
                x = 0
                for s in (0, 1):
                    z = [sum((a, b)[row >> i & 1] == s for i, (a, b) in enumerate(tables))
                         for row in range(size)]
                    ks = (k0, k1)[s]
                    d = z[x] - ks
                    maxima = []
                    for center in range(size):
                        diff = x ^ center
                        scores = []
                        for pref in range(size):
                            r = (diff & pref).bit_count()
                            bob = ks + sum(a != b and (pref >> i & 1)
                                           and (a, b)[center >> i & 1] == s
                                           for i, (a, b) in enumerate(tables))
                            minimum = min(z[row] for row in range(size)
                                          if ((row ^ center) & pref).bit_count() <= r)
                            assert bob - r <= minimum
                            scores.append(bob - r)
                        maxima.extend(max(scores[t] for t in order) for order in prefix_lists)
                    for h in range(1, n+1):
                        num = sum(score >= h for score in maxima)
                        assert Fraction(num, size*factorial(n)) == hits(d, k, h-ks)
                        count += 1
    return count


def cost_check():
    eps = Fraction(1, 128)
    best = (0, None)
    for i in range(281):
        for j in range(i, 281):
            u, v = Fraction(i, 280), Fraction(j, 280)
            c = u+v
            t = min(1, max(eps, 2*(1-v)/c)) if c else Fraction(1)
            value = (1+(v-u)/2)**2+(1-v+t*c/2)**2/t
            if value > best[0]:
                best = value, (u, v, t)
    assert best == (Fraction(16, 7), (0, Fraction(6, 7), Fraction(1, 3)))
    print("largest sum on mesh and parameters", best)


if __name__ == "__main__":
    print("row support checks", sum(families(m) for m in range(1, 5)))
    print("rectangle probability checks", sum(rectangles(m) for m in range(1, 6)))
    cost_check()
