"""Concrete acyclic programs and exhaustive checks on small instances."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product


class Program:
    """Wire order in the input bit string is x, i, table, low bits first."""

    def __init__(self, n):
        self.n, self.h = n, 1 << n
        self.high = 2*n-1
        self.nodes = [0, 1]

    def gate(self, wire, low, high):
        assert 0 <= wire < 2*self.n+self.h
        assert 0 <= min(low, high) <= max(low, high) < len(self.nodes)
        self.nodes.append((wire, low, high))
        return len(self.nodes)-1

    def table(self, cell, lo, hi):
        return self.gate(2*self.n+cell, lo, hi)

    def discard(self, cells, after):
        for j in reversed(cells):
            after = self.table(j, after, after)
        return after

    def finish(self, high, saved):
        """Compile all remaining addresses then all unread cells.
        saved maps each read cell to its bit, or None if discarded.
        """
        remaining = [w for w in range(2*self.n) if high is None or w != self.high]
        unread = [j for j in range(self.h) if j not in saved]

        def branch(k, data):
            if k < len(remaining):
                w = remaining[k]
                return self.gate(w, branch(k+1, data), branch(k+1, data | (1 << w)))
            x, i = data % self.h, data >> self.n
            if x != i:
                return self.discard(unread, 0)
            if i in saved:
                assert saved[i] is not None
                return self.discard(unread, saved[i])
            k = unread.index(i)
            tail = unread[k+1:]
            target = self.table(i, self.discard(tail, 0), self.discard(tail, 1))
            return self.discard(unread[:k], target)

        return branch(0, (high or 0) << self.high)

    def run(self, data, start=None, invert=False):
        """invert reverses the second high-bit reply to exhibit an impossible walk."""
        v = self.start if start is None else start
        seen_high = False
        while v > 1:
            w, lo, hi = self.nodes[v]
            reply = (data >> w) & 1
            if w == self.high:
                if invert and seen_high:
                    reply ^= 1
                seen_high = True
            yield v, w, reply
            v = hi if reply else lo
        yield v, None, None


def fixed():
    P = Program(2)

    def retest(bit):
        low = P.finish(0, {2: bit, 3: None})
        high = P.finish(1, {0: None, 1: None, 2: bit})
        return P.gate(P.high, low, high)

    P.merge = P.table(2, retest(0), retest(1))
    P.start = P.gate(P.high, P.discard([3], P.merge), P.discard([0, 1], P.merge))
    return P


def selector():
    P = Program(3)
    # The upper half is irrelevant on the low branch.
    low = P.finish(0, {4: None, 5: None, 6: None})
    P.merge = P.table(6, low, low)
    extra = [P.gate(j, P.merge, P.merge) for j in range(P.n)]
    choose = P.table(4, P.table(5, extra[0], extra[1]), P.table(5, extra[2], extra[0]))
    P.start = P.gate(P.high, choose, P.finish(1, {}))
    return P


def varying():
    # Two different exit masks with several address bits still unknown.
    P = Program(3)

    def before(cells, saved):
        if not cells:
            return P.finish(None, saved)
        i = cells[0]
        return P.table(i, *(before(cells[1:], {**saved, i: b}) for b in (0, 1)))

    P.start = P.table(0, before([1, 2], {0: 0}), before([3, 4, 5, 6, 7], {0: 1}))
    return P


def tree_mass(P):
    @cache
    def at(v):
        if v <= 1:
            return {0: Fraction(1)}
        w, lo, hi = P.nodes[v]
        bit = 0 if w < 2*P.n else 1 << (w-2*P.n)
        result = Counter()
        for child in (lo, hi):
            for cells, mass in at(child).items():
                result[cells | bit] += mass/2
        return result
    return at


def diagonal(P, i, V, entries, leaves, path):
    # Check the shifted marker and lag conventions at every table test.
    tests = [(v, w-2*P.n) for v, w, _ in path[:-1]]
    rows, marks, past = [], set(), 0
    for v, cell in tests:
        if cell < 0:
            if rows:
                marks.add(len(rows)-1)
        else:
            rows.append((v, past))
            past |= 1 << cell
    pivot = next(j for j, u in enumerate(rows) if P.nodes[u[0]][0]-2*P.n == i)
    f = 1 << ((P.n+1)//2)
    assert len(marks | {0}) <= 2*(P.n+1)
    # The artificial root marker is used only after early targets are identified.
    early = pivot < f or any(pivot-f <= a < pivot for a in marks)
    t, preceding = 0, 0
    for a, (v, cell) in enumerate(tests):
        if cell < 0:
            preceding = 0
            continue
        u = rows[t]
        entries[V][u] |= 1 << i
        k, after = a, u[1]
        while k < len(tests) and tests[k][1] >= 0:
            after |= 1 << tests[k][1]
            k += 1
        w = (path[k][0], after)
        assert leaves[V].setdefault(u, w) == w
        if t > 0 and any(e >= t for e in marks):
            assert min(e for e in marks if e >= t) == t+k-a-1
        if t == pivot:
            assert early == (preceding < f)
        t += 1
        preceding += 1
    return int(not early)


def replay(P, name):
    entries, leaves = defaultdict(Counter), defaultdict(dict)
    previous, addresses = defaultdict(set), defaultdict(set)
    actual_edges, repeated, late = set(), set(), 0
    n, h = P.n, P.h
    full = (1 << h)-1
    for x, i, V in product(range(h), range(h), range(1 << h)):
        path = list(P.run(x | (i << n) | (V << (2*n))))
        assert path[-1][0] == ((x == i) and (V >> i & 1))
        past = addr = probes = 0
        for v, w, bit in path:
            previous[v].add(past)
            addresses[v].add(addr)
            if w is None:
                break
            actual_edges.add((v, bit))
            if w < 2*n:
                probes += 1
                if addr >> w & 1:
                    repeated.add(w)
                addr |= 1 << w
            else:
                flag = 1 << (w-2*n)
                assert not past & flag
                past |= flag
        assert past == full and addr == (1 << (2*n))-1 and 2*n <= probes <= 2*n+1
        if x == i:
            late += diagonal(P, i, V, entries, leaves, path)

    mass = tree_mass(P)
    for v, sets in previous.items():
        assert len(sets) <= 2 and sum(mass(v).values()) == 1
        for read in sets:
            assert mass(v)[full ^ read] >= Fraction(1, 2)
    if name == "fixed":
        assert repeated == {P.high} and previous[P.merge] == {8, 3}
        assert set(mass(P.merge).values()) == {Fraction(1, 2)}
        for hi, expected in ((0, (3, 2, 3)), (1, (0, 1, 2, 0, 1))):
            path = list(P.run(hi << P.high, invert=True))
            assert all((v, bit) in actual_edges for v, _, bit in path[:-1])
            assert [b for _, w, b in path if w == P.high] == [hi, 1-hi]
            reads = tuple(w-2*n for _, w, _ in path[:-1] if w >= 2*n)
            assert reads == expected
            print("Impossible directed walk from real edges, table sequence", reads)
    if name == "selector":
        assert repeated == set(range(n)) and len(addresses[P.merge]) == n
        assert previous[P.merge] == {48}
    if name == "varying":
        assert late and not repeated

    # Membership depends on the table past alone. For each actual exit
    # run the suffix with every entry of its past overwritten by zero.
    older, hits = {}, Counter()
    masks = set()
    largest = 0
    for V, row in entries.items():
        for u, reached in row.items():
            old = u[1]
            assert older.setdefault((u, V & old), reached) == reached
            w, end = leaves[V][u]
            mask = end & ~old
            if u[0] == P.start:
                masks.add(mask)
            served = mask & reached
            largest = max(largest, served.bit_count())
            for k in range(1, served.bit_count()+1):
                hits[u, w, end, k] += 1
            for i in range(h):
                if served >> i & 1:
                    data = i | i << n | (V & ~end) << (2*n)
                    assert list(P.run(data, start=w))[-1][0] == V >> i & 1
    for (u, outside), reached in older.items():
        for V in range(1 << h):
            if V & u[1] == outside:
                assert entries[V][u] == reached
    for (*_, k), count in hits.items():
        assert count * (1 << k) <= 1 << h
    if name == "varying":
        assert masks == {7, 249} and largest == 6
    print(name, len(P.nodes), "gates,", h*h*(1 << h), "inputs,",
          sum(map(len, previous.values())), "records,", len(hits), "exit bounds,",
          largest, "max served,", late, "late diagonal cases")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the checks execute")
    for build in (fixed, selector, varying):
        replay(build(), build.__name__)
