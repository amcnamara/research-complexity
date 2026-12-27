"""Layered gates for the deterministic reread construction, n >= 2.

Bits in each field are numbered from zero, most significant first.
A gate returns a field, an index and the two successor labels. Only its
layer and current label are available. All layout data are public.
"""

from dataclasses import dataclass
from functools import cached_property

READY, P0, P1, FAIL, MISS, FILL, SELECT, NO, YES = range(-9, 0)


@dataclass(frozen=True)
class Level:
    start: int     # C_l, address reads on entry
    a: int         # number of higher bits
    c: int         # bits in this digit
    radix: int
    block: int     # B
    probes: int    # P


class Scan:
    initial = READY

    def __init__(self, n):
        assert n >= 3
        self.n = n
        self.D = n*n
        self.length = self.D + (1 << n)
        b = (n-1).bit_length()-1
        g = max(0, (n-2*(b+1)) // b)
        m = n-g*b
        self.b, self.g, self.m = b, g, m
        self.low = 1 << m
        self.group_cost = b*((1 << b)-1)
        self.start = self.D - g*self.group_cost - m
        self.width = g+m+9
        assert self.start >= 2*n and m < 3*b+2
        assert not g or self.low >= self.D

    @cached_property
    def levels(self):
        result = []
        C, a = self.start, 0
        for c in [self.b]*self.g + [1]*self.m:
            r, B = 1 << c, 1 << (self.n-a-c)
            P = c*(r-1)
            assert P <= B
            result.append(Level(C, a, c, r, B, P))
            C += P
            a += c
        assert C == self.D and a == self.n
        return result

    def owner(self, t):
        k = ((t % self.low) - self.start) // self.group_cost
        assert 0 <= k < self.g
        return k

    def gate(self, t, state):
        if state == FAIL:
            if t < 2*self.n:
                return ("i" if t % 2 else "x"), t//2, FAIL, FAIL
            if t < self.D:
                return "i", 0, FAIL, FAIL
            return "V", t-self.D, FAIL, FAIL
        if state == READY:
            if t < 2*self.n:
                assert t % 2 == 0
                return "x", t//2, P0, P1
            target = 0 if t+1 == self.start else READY
            return "i", 0, target, target
        if state in (P0, P1):
            assert t % 2 and t < 2*self.n
            target = 0 if t+1 == self.start else READY
            return "i", t//2, target if state == P0 else FAIL, target if state == P1 else FAIL
        if state == SELECT:
            return "V", t-self.D, NO, YES
        if state in (NO, YES):
            return "V", t-self.D, state, state

        level = self.owner(t) if state in (MISS, FILL) else state
        entry = self.levels[level]
        B, c, R = entry.block, entry.c, entry.radix
        after = level+1 if level+1 < len(self.levels) else SELECT
        e = (t-entry.start) % (R*B)
        if state == FILL:
            target = after if e % B == entry.probes-1 else FILL
            return "i", 0, target, target
        k, u = divmod(e, B+c)
        assert 0 <= k <= R-2
        if u < c:
            need = (k >> (c-1-u)) & 1
            good = level if u+1 < c else (after if k == R-2 else FILL)
            bad = MISS if u+1 < c else level
            if state == MISS:
                good = bad
            return "i", entry.a+u, (bad if need else good), (good if need else bad)
        assert state == level
        target = after if (k == R-2 and u+1 == B+c) else level
        return "V", t-entry.start-(k+1)*c, target, target

    @staticmethod
    def answer(state):
        assert state in (FAIL, NO, YES)
        return int(state == YES)


class Pair:
    """n=2. The layer distinguishes prefixes from indices and saved answers."""
    n, D, length, width, initial = 2, 4, 8, 8, 0

    @staticmethod
    def gate(t, s):
        if t < 3:
            return ("x" if t < 2 else "i"), t % 2, 2*s, 2*s+1
        if t == 3:
            x = s >> 1
            return "i", 1, *(x if x == 2*(s & 1)+bit else 4 for bit in (0, 1))
        return ("V", t-4, 5, 6) if s == t-4 else ("V", t-4, s, s)

    @staticmethod
    def answer(state):
        assert state in (4, 5, 6)
        return int(state == 6)


def machine(n):
    return Pair() if n == 2 else Scan(n)
