"""Exact small checks of conditional order, transcript expansion and charge moments."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def freeze():
    # All two-bit empirical laws with a common denominator, including correlations.
    samples = list(product(range(4), repeat=3))
    count = 0
    for xs, ys in product(samples, repeat=2):
        z = 0
        for i in (1, 2):
            p = sum(bool(x & i) for x in xs)
            q = sum(not (y & i) for y in ys)
            pairs = sum(bool(x & i) and not (y & i) for x, y in product(xs, ys))
            assert pairs == p*q and min(p, q)**2 <= pairs
            if q <= p:
                z |= i
        for x, y in product(xs, ys):
            # 6 monotone functions, and raw bypass aligned from 0 to 1.
            for table in (0, 8, 10, 12, 14, 15):
                def val(t):
                    return (table >> t) & 1

                assert val(x) <= val(z) + bool(x & ~z)
                assert val(z) <= val(y) + bool(z & ~y)
                count += 1
    return count


def transcript():
    n, s, J, q = 10, 5, 6, 3
    masks = [set(w) for w in combinations(range(n), s)]
    # Deliberately biased second law. Verify expansion, without assuming tiny delta.
    weights = [1 + int(0 in w and 2 not in w) for w in masks]
    count = 0
    for seed in range(4):
        for reply in product([0, 1], repeat=J):
            free = list(range(n))
            a, d = set(), set()
            for b in reply:
                i = free.pop((seed+sum(a)*3+sum(d)+len(free)**2) % len(free))
                (a if b else d).add(i)
            if len(a) >= q:
                continue
            for law in ([1]*len(masks), weights):
                hist = [0]*(len(d)+1)
                for w, z in zip(masks, law):
                    if a <= w:
                        hist[len(w & d)] += z
                partial = sum(z*sum((-1)**l * comb(i, l) for l in range(q))
                              for i, z in enumerate(hist))
                error = sum(z*comb(i, q) for i, z in enumerate(hist))
                assert abs(partial-hist[0]) <= error
                count += 1
    return count


def moment():
    n, s, d = 6, 3, 2
    count = 0
    for c in product(range(d+1), repeat=n):
        for j in (1, 2):
            mass = 0
            for w in combinations(range(n), s):
                z = sum(c[i] if j == 1 else c[i]*c[h]
                        for i, h in permutations(w, 2))
                if j == 1:
                    z //= s-1
                b = sum(c[i] for i in w)
                if d*(j-1) <= Fraction(b, 2):
                    assert z >= Fraction(b, 2)**j
                mass += z
                count += 1
            assert Fraction(mass, comb(n, s)) <= (Fraction(s, n)*sum(c))**j
    return count


def guard():
    count = 0
    for x, k, u, v, w, a in product(range(7), repeat=6):
        if a-w <= x-u and x+k-v < a:
            assert v-u >= k-w+1
            count += 1
    return count


if __name__ == "__main__":
    print("order", freeze(), "transcripts", transcript(),
          "moments", moment(), "guards", guard())
