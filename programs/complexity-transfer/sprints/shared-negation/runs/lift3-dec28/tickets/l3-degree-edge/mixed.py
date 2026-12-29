"""Mixed-weight recursion with two opposing choices of incoming edges.

Use bit sets of all affine solutions as a semantic reference for a
projected system. This checks transfer and use, not elimination cost.
"""
from collections import defaultdict
from functools import cache
from random import Random


def bits(x):
    return [j for j in range(x.bit_length()) if x >> j & 1]


class Layout:
    def __init__(self, weights, gap):
        self.gap = gap
        self.weights = weights
        self.units = weights if gap == 8 else (1,)*len(weights)
        self.root = (1 << len(weights))-1
        self.cap = sum(weights)
        self.initial = [sum(1 << i for i in range(len(weights)) if w == self.units[i])
                        for w in sorted(set(self.units))]
        self.edges = defaultdict(list)
        self.parents = defaultdict(list)
        self.count = 0
        self.pool = [self.initial]
        cur = self.initial[:]
        while max(map(int.bit_count, cur)) > 1:
            old = max(cur, key=int.bit_count)
            places = bits(old)
            side = sum(1 << j for j in places[:len(places)//2])
            cur = [part for part in cur if part != old]+[side, old ^ side]
            assert max(map(int.bit_count, cur))*len(cur) <= 4 * len(weights)
            self.pool.append(cur)
        self.build(self.root)
        self.order = sorted(self.builds, key=int.bit_count, reverse=True)

    @property
    def builds(self):
        return set(self.parents) | {self.root}

    def unit(self, part):
        unit, = {self.units[j] for j in bits(part)}
        return unit

    def capacity(self, part):
        return sum(self.weights[i] for i in bits(part))

    def build(self, node):
        if node in self.edges:
            return
        self.edges[node] = []
        for stage in self.pool:
            parts = [b for b in stage if b & node]
            if sum(parts) != node:
                continue
            if sum(self.unit(b) for b in parts) > self.gap:
                for b in parts:
                    child = node ^ b
                    self.edges[node].append((child, self.unit(b), b))
                    self.parents[child].append((node, b))
                    self.build(child)
                return
        assert all(p.bit_count() == 1 for p in parts)
        if node.bit_count() == 8:
            assert self.gap == 8 and all(self.unit(p) == 1 for p in parts)
        if node.bit_count() > 7 and any(self.unit(p) == 2 for p in parts):
            raise AssertionError("heavy terminal of order eight")

    def run(self, free, valid, full, a, last):
        # valid[i] is the mask of global solutions admitted by group i.
        @cache
        def score(mask):
            return self.capacity(free & mask)

        @cache
        def restrict(mask):
            good = full
            for j in bits(mask):
                good &= valid[j]
            return good

        target = bool(restrict(self.root))
        answers = {}
        for node in self.order:
            t = a - score(self.root ^ node)
            if not 0 <= t <= self.capacity(node):
                continue
            if node == self.root:
                avail = full
            else:
                parent, b = self.parents[node][-1 if last else 0]
                j, = [x for x in range(self.capacity(b)+1)
                      if score(self.root ^ parent)+t+x >= a and score(b) >= x]
                assert j == score(b) and answers[parent][0] == t+j
                avail = answers[parent][1] & restrict(b)
            assert avail == restrict(self.root ^ node)
            answers[node] = [t, avail, None]
        for node in reversed(self.order):
            if node not in answers:
                continue
            t, avail, _ = answers[node]
            if not self.edges[node]:
                answer = bool(avail & restrict(node))
            else:
                paid = needed = 0
                for child, unit, block in self.edges[node]:
                    needed += unit
                    best = 0
                    for j in range(0, min(t, score(block))+1, unit):
                        if t-j > self.capacity(child):
                            continue
                        if child in answers and t-j == answers[child][0]:
                            ok = answers[child][2]
                            assert ok is not None
                        else:
                            # Force each unprotected lookup against the true output.
                            ok = not target
                        if ok:
                            best = j+unit
                    paid += best
                answer = paid >= t+needed
            if score(node) == t and target:
                assert answer
            if t <= score(node) <= t+self.gap and not target:
                assert not answer
            answers[node][2] = answer
        return answers[self.root][2]


def starts(cap, rank):
    count = cap//9+1
    n = 1 << (count-1).bit_length()
    flags = [True]
    while len(flags) < n:
        step = n//(2*len(flags))
        take = any(bit and (2*j+1)*step*9 <= rank for j, bit in enumerate(flags))
        flags = [bit and go for bit in flags for go in (not take, take)]
    assert sum(flags) == 1 and flags.index(True) < count
    return flags.index(True)*9


def test():
    rng = Random(128317)
    cases = hits = bypass = repeated = 0
    for light, heavy in [(9, 0), (9, 1), (8, 3), (5, 7), (0, 9), (1, 8)]:
        weights = (1,)*light + (2,)*heavy
        n = len(weights)
        cap = sum(weights)
        rows = [rng.randrange(1, 16) for _ in range(n)]
        allowed = [sum(((a & u).bit_count() % 2) << a for a in range(16)) for u in rows]
        full = 2**16-1
        layouts = {g: Layout(weights, g) for g in range(1, 9)}
        repeated += sum(len(v) > 1 for lay in layouts.values() for v in lay.parents.values())
        for k in range(n+1):
            for sweep in range(2):
                free = sum(1 << j for j in rng.sample(range(n), k))
                rank = sum(weights[j] for j in bits(free))
                start = starts(cap, rank)
                assert start <= rank < start+9
                for feasible in (True, False):
                    mask = [full if free >> i & 1 else (
                            full ^ value if feasible or rng.randrange(2) else value)
                            for i, value in enumerate(allowed)]
                    target = full
                    for x in mask:
                        target &= x
                    for last in (False, True):
                        out = False
                        for offset in range(9):
                            a = start+offset
                            if a > cap or a > rank:
                                bypass += 1
                                continue
                            if offset == 8:
                                assert a == rank
                                out |= bool(target)
                            else:
                                out |= layouts[8-offset].run(free, mask, full, a, last)
                        assert out == bool(target)
                        hits += int(out)
                        cases += 1
    print("layouts", 6*8, "shared nodes", repeated, "cases", cases,
          "accepted", hits, "omitted or masked", bypass)


if __name__ == "__main__":
    test()
