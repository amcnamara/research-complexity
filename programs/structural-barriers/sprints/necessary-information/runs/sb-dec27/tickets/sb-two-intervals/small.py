"""Exact deterministic minima at one and two address bits by forward enumeration."""

from collections import Counter
from functools import cache
from itertools import permutations


class Tiny:
    def __init__(self, n):
        assert n in (1, 2)
        self.d = 2*n
        self.h = 1 << n
        self.N = self.d + self.h
        self.mask = (1 << self.N)-1
        # A truth table is an integer indexed by assignments. Duplicate
        # fixed coordinates to keep all subfunctions in a common format.
        assignments = range(1 << self.N)
        self.zero = [sum(1 << x for x in assignments if not (x >> j) & 1)
                     for j in range(self.N)]
        self.truth = 0
        for z in assignments:
            x, i = z % self.h, (z >> n) % self.h
            if x == i and (z >> (self.d+i)) & 1:
                self.truth |= 1 << z

    @cache
    def split(self, table, j):
        d = 1 << j
        lo, hi = table & self.zero[j], (table >> d) & self.zero[j]
        return lo | (lo << d), hi | (hi << d)

    @cache
    def residuals(self, seen):
        if seen == 0:
            return {self.truth}
        bit = seen & -seen
        return {child for f in self.residuals(seen-bit)
                for child in self.split(f, bit.bit_length()-1)}

    def orders(self):
        hist = Counter()
        for order in permutations(range(self.N)):
            seen, peak, count, last = 0, 1, 0, False
            for j in order:
                seen |= 1 << j
                peak = max(peak, len(self.residuals(seen)))
                table = j >= self.d
                count += table and not last
                last = table
            hist[count, peak] += 1
        return hist

    def impossible_even_uncapped(self, width):
        # A state needs the unread set as well as the residual function.
        # For this lower test relax the interval cap completely. Any
        # duplicate pair can use a single representative's outgoing gate.
        counts = Counter()

        @cache
        def visit(layer):
            left = layer[0][0].bit_count()
            counts[left] += 1
            if left == 0:
                return True

            def place(r, new):
                if r == len(layer):
                    return visit(tuple(sorted(new)))
                m, f = layer[r]
                choices = m
                while choices:
                    bit = choices & -choices
                    choices -= bit
                    suffixes = self.split(f, bit.bit_length()-1)
                    nxt = new | {(m-bit, child) for child in suffixes}
                    if len(nxt) <= width and place(r+1, nxt):
                        return True
                return False

            return place(0, set())

        ok = visit(((self.mask, self.truth),))
        print("uncapped frontiers by unread count", sorted(counts.items()))
        visit.cache_clear()
        return not ok


def small():
    for n, expected in ((1, 3), (2, 5)):
        print("n =", n)
        p = Tiny(n)
        hist = p.orders()
        print("all permutations by run count and exact width", sorted(hist.items()))
        assert sum(hist.values()) == (24 if n == 1 else 40320)
        # Matching upper witnesses even for exactly two prescribed starts.
        for runs in (1, 2):
            assert min(w for k, w in hist if k == runs) == expected
        assert p.impossible_even_uncapped(expected-1)
        print("exact deterministic minimum for each model", expected)


if __name__ == "__main__":
    small()
