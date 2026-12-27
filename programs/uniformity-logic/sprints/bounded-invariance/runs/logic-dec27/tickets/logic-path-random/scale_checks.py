"""Exact and synthetic tests of scales.py. No assertion of finite spectral expansion."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product, repeat
from math import factorial, isqrt
from unittest.mock import patch

import scales
from scales import (LENGTH, accept, addresses, advance, choose, cost, evaluate, evaluate_rank,
                    layout, levels, plan, runs, scores, seed_bits, vertices)
from encoding import control, relabel


def resources():
    for m in (2, 4, 8, 16, 32, 64, 128, 256):
        schedule = list(runs(m))
        c = cost(m)
        assert c.calls == sum(n for _, n in schedule)
        assert c.global_steps == sum(g is None for g, n in schedule)-1
        assert c.local == sum(n-1+(g or 0) for g, n in schedule)
        for a, b in [(1, 1), (3, 4), (1 << 1200, 1 << 4000)]:
            bits = seed_bits(m, a, b)
            space = bits+m.bit_length()-1
            assert choose(space, c.calls, a, b) == (m, bits)
            assert choose(space-1, c.calls, a, b) != (m, bits)
            assert choose(space, c.calls-1, a, b) != (m, bits)

    # Two-step toy seed consumption, including the order of both actions.
    for x, seed in product(range(16), range(16)):
        y, z = advance(2, x, seed+16, True, 2, (2, 1))
        odd = int(seed % 4 < 2) + int(seed//4 < 2)
        assert z == 1 and y == (relabel(2, x, (1, 0)) if odd % 2 else x)
        y, z = advance(2, x, seed+32, False, 2, (2, 1))
        for letter in (seed % 4, seed//4):
            if letter == 0:
                x = (x+1) % 16
            if letter == 1 and x < 2:
                x = 1-x
        assert z == 2 and y == x

    # Replace the enormous power only for this synthetic bit-order check.
    with patch.object(scales, "base", lambda n: (2, 1)):
        # All move bits zero. Each refresh adds one. A local step swaps the two names.
        xs = addresses(2, 2, 0)
        assert len(xs) == cost(2).calls
        assert xs[:4] == [0]*4
        assert xs[LENGTH*9+2:LENGTH*9+6] == [1, 8, 1, 8]
        assert xs[-4] == xs[-3] and xs[-2] == xs[-1]


def samples(m, mean, reverse=False, miss=False):
    """Exact pilot sign fractions and constant later blocks within each cluster."""
    _, r, _ = levels(m)
    for a, pilots in layout(m):
        if a:
            for b in pilots:
                n = b*LENGTH
                pos = n*(1+mean)/2
                assert pos.denominator == 1
                for j in range(r):
                    # Corrupt the first half of every vote.
                    ones = n//2 if j < r//2 else int(pos)
                    yield from repeat(1, ones)
                    yield from repeat(-1, n-ones)
            yield from repeat(1, a)
            yield from repeat(-1 if reverse else 1, a)
        else:
            yield 1
            yield -1 if miss else 1
            miss = False


def rational_scores():
    m = 4
    for p, t in ((0, 0), (Q(1, 4), 0), (Q(1, 2), 16), (Q(-1, 2), 16),
                 (Q(3, 4), 16), (Q(1), 16)):
        assert scores(m, samples(m, Q(p))) == (t, m)
        assert scores(m, samples(m, Q(p), True, True)) == (-t, m-2)
    tested = 0
    for m in (2, 4, 8):
        for f, b in product(range(-m*m, 2*m*m+1), range(-m, m+1, 2)):
            branches = min(m, max(0, 4*b-m))
            def count(y):
                return (max(1, m*m-isqrt(max(0, y)*m*m)) if b < m else 0)

            got = sum(accept(m, f, b, s, j) for s in range(m) for j in range(2*m*m))
            assert got == branches*count(m*b)+(m-branches)*count(f)
            assert (got > 0) == (b < m) and got <= m**3
            tested += 1
    return tested


def separated():
    """Exact joint moments of a pilot event and two means in a stationary two-state chain."""
    tests = 0
    for p in (Q(0), Q(1, 256), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
        pi = (1-p, p)
        for a in (1, 2, 3):
            words = list(product((0, 1), repeat=a))

            def kernel(x, y, gap):
                return pi[y]+(int(x == y)-pi[y]) / (1 << gap)

            def prob(word):
                w = pi[word[0]]
                for x, y in zip(word, word[1:]):
                    w *= kernel(x, y, 1)
                return w

            def avg(w):
                return Q(2*sum(w)-a, a)

            w = sum(prob(x) for x in words if a*avg(x)**2 >= 1)
            for gap in (1, 4, 16):
                for power in (1, 2):
                    target = w*sum(prob(y)*avg(y)**power for y in words)**2
                    total = Q(0)
                    for x, y, z in product(words, repeat=3):
                        if a*avg(x)**2 < 1:
                            continue
                        mass = prob(x)
                        for run, prev in ((y, x), (z, y)):
                            mass *= kernel(prev[-1], run[0], gap)
                            for i in range(1, a):
                                mass *= kernel(run[i-1], run[i], 1)
                        total += mass*(avg(y)*avg(z))**power
                    assert abs(total-target) <= Q(2, 1 << gap)
                    tests += 1
    return tests


def fallback():
    for extra in (1, 3):
        for u in range(2, 40):
            M, walk = plan(u, None, extra)
            assert not walk and M == factorial(vertices(u, extra))
            assert vertices(u-1, extra) < vertices(u, extra)
            assert (1 << (u*u))*(u-1) < M
        v = vertices(2, extra)
        hits = Counter()
        for z, word in enumerate(permutations(range(1, v+1))):
            def f(u, x):
                assert u == 2
                return x == 1

            r = evaluate(v, control["path"](word), f, extra=extra)
            assert r == evaluate_rank(2, z, f, extra=extra)
            hits[r] += 1
        assert hits[1] == 2 and hits[0] == factorial(v)-2


if __name__ == "__main__":
    resources()
    fallback()
    print(f"budgets through 256, two length maps, synthetic pilot scores,"
          f" {rational_scores()} rounded switches, {separated()} joint moments")
