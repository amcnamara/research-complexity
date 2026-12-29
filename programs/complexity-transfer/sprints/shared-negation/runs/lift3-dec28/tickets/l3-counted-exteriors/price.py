"""Finite controls on the clipped recurrence, partition and reserve volume."""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb


def clipping():
    n = 3
    cube = range(1 << n)
    passed = variants = corrupted = 0
    for truth in product((0, 1), repeat=len(cube)):
        if any(truth[i] > truth[j] for i in cube for j in cube if i & j == i):
            continue
        for signed in cube:
            # Least and greatest positive extensions from the genuine rails.
            # u is below (x,y) when u is contained in x and y contains
            # the signed absences of u. Use the converse for the upper one.
            def rails(x, y):
                least = any(truth[u] and u & x == u and signed & ~u & ~y == 0 for u in cube)
                most = all(truth[u] or u & x != x or y & u for u in cube)
                return least, most

            for x in cube:
                assert rails(x, signed & ~x) == (truth[x], truth[x])
                variants += 1
            for a, which in product(range(-1, n + 2), range(2)):
                for word, width in product(cube, range(n + 2)):
                    seen = set()

                    @lru_cache(None)
                    def visit(cleared):
                        nonlocal corrupted
                        seen.add(cleared)
                        x = word & ~cleared
                        z = x.bit_count()
                        b = width - cleared.bit_count()
                        if not b:
                            return z >= a
                        y = cleared
                        for j in range(n):
                            bit = 1 << j
                            if signed & bit and not cleared & bit and visit(cleared | bit):
                                y |= bit
                        value = rails(x, y)[which]
                        if y != signed & ~x and value != truth[x]:
                            corrupted += 1
                        out = z >= a + b or (z >= a and value)
                        assert out == (z >= a + b or (z >= a and truth[x]))
                        return out

                    result = visit(0)
                    wt = word.bit_count()
                    assert result == (wt >= a + width or (wt >= a and truth[word]))
                    assert len(seen) == sum(comb(signed.bit_count(), j) for j in range(width + 1))
                    passed += 1
    assert corrupted
    print("clipped roots", passed, "genuine rails", variants, "wrong internal bits", corrupted)


def partition():
    checked = short = 0
    for g in range(2, 6):
        M = 2 * g
        for q in range(1, 2 * g + 1):
            sizes = [2 * M // q + (j < 2 * M % q) for j in range(q)]
            for r in set(sizes):
                for x, tie in product(range(r + 1), range(2)):
                    assert sum(x > i or (x == i and tie) for i in range(r + 1)) == x + tie
            if q < g:
                assert M + q <= M + g - 1
                short += 1
                continue
            # Enumerate pairs of numbers of actual mistakes, including ties
            # that make the worst scores equal just beyond the safe budget.
            for ep, en in product(range(q + 1), repeat=2):
                low, high = M + q - ep, M + g - 1 + en
                assert (high < low) == (ep + en <= q - g)
                checked += 1
    print("partition budgets", checked, "too few parts", short)


def reserve():
    checks = 0
    for u in range(1, 12):
        sums = Counter({0: 1})
        for s in range(1, 20):
            sums = Counter({i: sum(sums[i - j] for j in range(-u, u + 1))
                            for i in range(-s * u, s * u + 1)})
            assert sums[0] == max(sums.values())
            assert sums[0] * (2 * s * u + 1) >= (2 * u + 1)**s
            assert sum(sums.values()) == (2 * u + 1)**s
            checks += 1
    print("reserve balls", checks)


if __name__ == "__main__":
    clipping()
    partition()
    reserve()
