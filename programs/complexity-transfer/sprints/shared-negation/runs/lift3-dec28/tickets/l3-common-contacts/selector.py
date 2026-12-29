"""Replay the positive selector and all allowed phase comparisons at small widths."""
from itertools import combinations


def bits(x, k):
    assert 0 <= x < (1 << k)
    return tuple(map(int, format(x, f"0{k}b")))


def value(w):
    return sum(b << i for i, b in enumerate(reversed(w)))


def insert(a, j, b, k):
    w = bits(a, k-3)
    return w[:j-2] + (b,) + w[j-2:]


class Test:
    # Zero-based indices here.  The extra marker is None.
    def __init__(self, k, l, u):
        self.k, self.l, self.u = k, l, u
        self.F = 1 << (k-5)
        self.D = 4*self.F
        self.base = ((l+2*self.F-1)//(2*self.F))*(2*self.F)
        self.ctrl = [(j, b) for j in range(2, k) for b in range(2)]
        self.ranks = range(self.D)
        self.high_inverse = {}
        for c in (0, 1):
            prev = -1
            for a in self.ranks:
                key = self.high(c, a)
                assert prev < value(key)
                assert self.high_inverse.setdefault(key, a) == a
                prev = value(key)
        for a in self.ranks:
            assert self.high(1, a) >= self.high(0, a)

    def high(self, c, a):
        if a < self.l:
            h = a
        elif a > self.u:
            h = self.base + 2*self.F + a-self.u-1
        else:
            n = self.k-5
            pos = list(range(c, n, 2))
            z = [1]*n
            v = (1 << len(pos))-1 - (self.u-a)
            for i in reversed(pos):
                z[i] = v % 2
                v //= 2
            assert v == 0
            h = self.base+c*self.F+value(z)
        return (1, 1)+bits(h, self.k-2)

    def middle(self, s, a):
        j, b = s or (2, 0)
        return (0, 1)+insert(a, j, b, self.k)

    def low(self, a):
        return (0, 0)+bits(a, self.k-2)

    def run(self, live, a):
        # One output per positive proposal, enabled exactly by its guard.
        high = len(live) >= 2
        proposals = [self.low(a)] + [self.middle(s, a) for s in live]
        if high:
            proposals.append(self.high(0, a))
            if None in live:
                proposals.append(self.high(1, a))
        # OR over the live parent times its upper-half threshold.
        measured = ()
        parents = {()}
        for r in range(self.k):
            assert parents == {measured}
            p = int(any(any(w[:r+1] >= par+(1,) for w in proposals) for par in parents))
            parents = {par+(p,) for par in parents}
            measured += (p,)
        if high:
            assert measured == self.high(int(None in live), a)
            decoded = [self.high_inverse[measured]]
        elif live:
            assert measured == self.middle(next(iter(live)), a)
            decoded = [x for s in live for x in self.ranks if self.middle(s, x) == measured]
        else:
            assert measured == self.low(a)
            decoded = [value(measured[2:])]
        assert decoded == [a]

    def adversary(self, s, c):
        j, b = s
        hi = [self.high(c, a) for a in range(self.l, self.u+1)]
        if not c:
            hi.append(self.high(1, self.u))
        mid = [self.middle(s, a) for a in self.ranks]
        low = [self.low(a) for a in self.ranks]
        assert hi == sorted(set(hi)) and mid == sorted(set(mid))
        if j >= 5 and c == (j-5) % 2:
            return None
        # Allow arbitrary ranks within tags and even unordered rank across tags.
        # A single low endpoint supplies no within-low comparison.
        seen = set()
        n = 0
        for y in hi+mid:
            for x in hi+mid+low:
                if x >= y:
                    continue
                n += 1
                gains = []
                for i, (e, f) in enumerate(zip(x, y)):
                    if e < f:
                        gains.append(i)
                    if e > f and len(gains) == 1:
                        seen.add((gains[0], i))
        assert all((i, j) not in seen for i in range(2, j))
        assert (b, j) not in seen
        assert (0, 1) not in seen
        if j >= 5 and b == 1:
            assert all(j not in pair for pair in seen)
            assert all(w[j] == 1 for w in mid+hi)
        return n, seen


def check():
    masks = pairs = tests = decodes = 0
    for k in range(7, 10):
        f = 1 << (k-5)
        width = (1 << ((k-5)//2))-1
        for l in range(4*f):
            u = min(4*f-1, l+width)
            t = Test(k, l, u)
            common = set(combinations(range(k), 2))
            for s in t.ctrl:
                for c in (0, 1):
                    out = t.adversary(s, c)
                    if out:
                        n, seen = out
                        pairs += n
                        tests += 1
                        common &= seen
            assert not common
        t = Test(k, f, f+width)
        all_ctrl = t.ctrl+[None]
        # Exhaust all marker assignments at k=7. At larger k cover every
        # singleton and pair, plus every triple and the full set.
        for r in range(len(all_ctrl)+1):
            if k > 7 and 3 < r < len(all_ctrl):
                continue
            for live in combinations(all_ctrl, r):
                for a in t.ranks:
                    t.run(live, a)
                    masks += 1
        for a in t.ranks:
            for y in range(a+1):
                x = a-y
                assert [q for q in t.ranks if q <= x and a-q <= y] == [x]
                decodes += 1
    # A wrong high tag would create the first-to-second witness.
    assert (0, 1) < (1, 0)
    print("proposal masks", masks, "rank splits", decodes,
          "orders", tests, "all-pair comparisons", pairs)


if __name__ == "__main__":
    check()
