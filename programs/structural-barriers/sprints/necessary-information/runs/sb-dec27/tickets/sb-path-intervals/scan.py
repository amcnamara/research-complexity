"""Single-wire program for equality-selected lookup with bounded table runs."""

from dataclasses import dataclass


def interval_cap(n):
    """The least positive k with n**k >= 2**n. Avoid log rounding."""
    assert n >= 2
    lo, hi = 0, n
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if n**mid >= 1 << n:
            hi = mid
        else:
            lo = mid
    return hi


@dataclass(frozen=True)
class Group:
    start: int
    bits: int
    radix: int
    block: int


class Scan:
    # R = ready, P = pending after one i bit, W = waiting, S = saved.
    initial = ("R", 0, 0, 0, 1)

    def __init__(self, n):
        self.n, self.h = n, 1 << n
        self.k = interval_cap(n)
        self.length = 2*n + self.h
        q, r = divmod(n, self.k)
        self.groups = []
        a = 0
        for g in range(self.k):
            c = q + (g < r)
            self.groups.append(Group(a, c, 1 << c, 1 << (n-a-c)))
            a += c
        assert a == n
        self.width = 2 + sum(8*group.radix-6 for group in self.groups)
        assert self.width <= 16*n*self.k

    def gate(self, t, state):
        """Return wire family, index and the two successor labels."""
        phase, g, d, j, f = state
        if phase == "S":
            return "V", t-2*self.n, state, state
        group = self.groups[g]
        if phase == "W":
            z = t-2*(group.start + group.bits)
            if z % (group.block * group.radix) != j * group.block:
                return "V", z, state, state
            if g+1 == self.k:
                return "V", z, ("S", 0, 0, 0, 0), ("S", 0, 0, 0, f)
            # On arrival the current gate already reads the next i bit.
            g, d, j, phase = g+1, 0, 0, "R"
            group = self.groups[g]
        if phase == "R":
            return ("i", group.start+d,
                    ("P", g, d, 2*j, f), ("P", g, d, 2*j+1, f))
        assert phase == "P"
        if d+1 == group.bits:
            tag = ("W", g, 0, j)
        else:
            tag = ("R", g, d+1, j)
        return ("x", group.start+d,
                (*tag, f & (j % 2 == 0)), (*tag, f & (j % 2 == 1)))

    @staticmethod
    def output(state):
        assert state[:4] == ("S", 0, 0, 0)
        return state[4]
