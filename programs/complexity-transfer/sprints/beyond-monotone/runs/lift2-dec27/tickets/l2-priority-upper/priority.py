"""Exact finite tests of priority changes, overlaps and geometric estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random


def edges():
    rng = Random(20261228)
    tested = pivots = 0
    for n in range(4, 11):
        words = [[] for _ in range(n+1)]
        for z in range(1 << n):
            words[z.bit_count()].append(z)
        for _ in range(30):
            rules = []
            for _ in range(22):
                mask = rng.randrange(1, 1 << n)
                rules.append((mask, mask & rng.randrange(1 << n), rng.randrange(n+1)))
            rules.append((0, 0, 0))
            active = [next(i for i, (m, u, _) in enumerate(rules) if z & m == u)
                      for z in range(1 << n)]
            first, last = (n+3)//4, 3*n//4
            hits = changes = widths = F(0)
            for t in range(first, last+1):
                for z in words[t]:
                    i = active[z]
                    mask, ones, value = rules[i]
                    hits += F(int(value == t), len(words[t]))
                    widths += F(mask.bit_count(), len(words[t]))
                    if t == last:
                        continue
                    for pos in range(n):
                        bit = 1 << pos
                        if z & bit:
                            continue
                        tested += 1
                        j = active[z+bit]
                        if i == j:
                            continue
                        pivots += 1
                        if i < j:
                            assert mask & bit and not (ones & bit)
                        else:
                            assert rules[j][1] & bit
                        changes += F(1, len(words[t])*(n-t))
            assert hits <= 1+changes
            assert changes*n <= 4*widths
    print("central edges", tested, "changed priorities", pivots)


def overlaps():
    terms = 0
    for n in range(1, 33):
        for d in range(n+1):
            for a in range(d+1):
                masses = [F(comb(t, a)*comb(n-t, d-a), comb(n, d)*comb(d, a))
                          for t in range(n+1)]
                average = sum(masses)/(n+1)
                assert average == F(1, (d+1)*comb(d, a))
                for t in range((n+3)//4, 3*n//4+1):
                    if 4*d*d <= n:
                        assert masses[t]**2 <= 64*(d+1)*average**2
                    assert masses[t]**2 <= F(3, 4)**d
                    terms += 1
    print("layer and term pairs", terms)


def intervals():
    windows = laws = 0
    worst = F(1)
    for size in range(2, 34):
        for w in range(1, size.bit_length()+1):
            length = 4*2**w
            power = size**w
            for j in range(1, length+1):
                possible = [t for t in range(size+1) if power <= 4*j*t**w <= 16*power]
                assert len(possible) <= (3*size+w-1)//w+1
                windows += 1
            for t in range((size+1)//2, size+1):
                q = F(t, size)**w
                first = max(1, (q.denominator+4*q.numerator-1)//(4*q.numerator))
                last = 4*q.denominator//q.numerator
                assert first <= last <= length
                success = (1-q)**(first-1) - (1-q)**last
                assert success > F(7, 10)
                worst = min(worst, success)
                laws += 1
    print("geometric intervals", windows, "heavy sign laws", laws,
          "least probability", round(float(worst), 6))


def sharing():
    # Every choice of two dispersed priority tests of width at most two
    # on six bits, followed by a default, leaves a common constant face.
    n = 6
    tests = [(mask, pattern) for mask in range(1 << n) if mask.bit_count() == 2
             for pattern in range(1 << n) if not pattern & ~mask]
    comparisons = 0
    for pair in combinations(tests, 2):
        known = value = 0
        for mask, ones in pair:
            if (ones ^ value) & known & mask:
                continue
            known |= mask
            value |= ones
        face = [z for z in range(1 << n) if z & known == value]
        assert len({tuple(z & m == y for m, y in pair) for z in face}) == 1
        assert len({z.bit_count() for z in face}) == 1+n-known.bit_count() >= 3
        comparisons += 1
    print("shared fixed faces", comparisons)


if __name__ == "__main__":
    edges()
    overlaps()
    intervals()
    sharing()
