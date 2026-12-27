"""Single-class tests for the converse. All path checks use integer counts."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb


def exercise(h, cells, D, k):
    addresses = list(product(range(h), repeat=D))
    values = range(1 << D)
    balls = [[{v for v in values if (v ^ a).bit_count() <= b} for a in values]
             for b in (0, 1)]
    children = [[sum(1 << v for v in range(1 << h) if ((v >> i) & 1) == bit)
                 for bit in (0, 1)] for i in range(h)]

    @cache
    def bound(cell, floor, remaining):
        # Cap over reachable prefix classes only. The second return value
        # counts exact answer paths with multiplicity (final class size)^k.
        n = cell.bit_count()
        assert n >= floor
        if remaining == 0:
            return F(), n**k
        cap, weight, first = F(), 0, 0
        for pair in children:
            for event in pair:
                sub = cell & event
                if sub.bit_count() >= floor:
                    first += sub.bit_count()**k
                    nextcap, add = bound(sub, floor, remaining-1)
                    cap = max(cap, nextcap)
                    weight += add
        cap = max(cap, F(first, n**k))
        assert weight <= n**k * cap**remaining
        return cap, weight

    checked = root_fails = 0
    for cell in cells:
        tables = [v for v in range(1 << h) if (cell >> v) & 1]
        n = len(tables)
        # Uniform table conditional on this class. The observer has already
        # sent the class name. Each tuple can have its own best answer vector.
        laws = [Counter(sum(((v >> j) & 1) << u for u, j in enumerate(y))
                        for v in tables) for y in addresses]
        for b in (0, 1):
            ball = sum(comb(D, i) for i in range(b+1))
            assert all(len(a) == ball for a in balls[b])
            for need in {(n+1)//2, (2*n+2)//3, n}:
                floor = (need+ball-1)//ball
                cap, moment = bound(cell, floor, D)
                direct = good = 0
                for law in laws:
                    peak = max(sum(law[z] for z in a) for a in balls[b])
                    good += peak >= need
                    if peak >= need:
                        assert max(law.values()) >= floor
                    direct += sum(cnt**k for cnt in law.values() if cnt >= floor)
                    checked += 1
                assert direct == moment
                assert good * floor**k <= moment <= n**k * cap**D
                rootcap, _ = bound(cell, floor, 1)
                root_fails += moment > n**k * rootcap**D
    print("h, cells, checked tuples, invalid root-only estimates:",
          h, len(cells), checked, root_fails)
    assert root_fails


def overlap():
    # Three rows, all three pairs. Give each of the eight private messages
    # its own report rules and maximize the weighted product over messages.
    # Each report specifies two of the three table bits. Score tuples with
    # best whole-vector success at least two thirds, with no allowed errors.
    h = 3
    pairs = [(0, 1), (1, 2), (2, 0)]
    words = list(product(range(h), repeat=h))
    totals = [0]*len(words)
    for m in range(8):
        goods = []
        for j in range(h):
            omit = (j+((m >> j) & 1)) % h
            goods.append({y for y in product(range(h), repeat=2) if omit not in y})
        second = [F(4*len(g) + (h*h-len(g)), h*h) for g in goods]
        scores = []
        for a, x in enumerate(words):
            score = 2**sum((x[i], x[l]) in g for (i, l), g in zip(pairs, goods))
            scores.append(score)
            totals[a] = max(totals[a], score)
        assert F(sum(scores), len(words))**2 <= second[0]*second[1]*second[2]
    assert F(sum(totals), len(words))**2 <= 8**2 * F(7, 3)**3
    print("Mean after choosing the best private message:", F(sum(totals), len(words)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exercise(3, range(1, 256), 3, 3)
    # Four-bit cells defined by all one-bit and two-bit parity reports.
    cells = {sum(1 << v for v in range(16)
                 if (v & i).bit_count() % 2 == a and (v & j).bit_count() % 2 == b)
             for i, j in product(range(16), repeat=2)
             for a, b in product(range(2), repeat=2)}
    exercise(4, sorted(cells-{0}), 4, 3)
    overlap()
