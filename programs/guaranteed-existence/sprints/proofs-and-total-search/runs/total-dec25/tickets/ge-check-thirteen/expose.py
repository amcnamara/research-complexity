"""Finite truth tables for the common exposure in (42).
All graphs use the fixed lexicographic pair order, even off a test's support.
"""
from collections import Counter
from itertools import combinations


class Table:
    def __init__(self, m):
        assert m in (6, 7)
        self.m = m
        self.edges = list(combinations(range(m), 2))
        self.full = (1 << len(self.edges)) - 1
        self.bits = [(1 << i, x, y) for i, (x, y) in enumerate(self.edges)]
        self.subsets = [frozenset(s) for i in range(m+1)
                        for s in combinations(range(m), i)]
        self.hit = {s: sum(b for b, x, y in self.bits if x in s or y in s)
                    for s in self.subsets}
        self.edge = {(x, y): b for b, x, y in self.bits}
        self.edge.update({(y, x): b for b, x, y in self.bits})

    def record(self, coins, K):
        read = 0
        h = set()
        for b, x, y in self.bits:
            if x not in h and y not in h:
                read |= b
                if coins & b:
                    h.update([x, y])
                    if len(h) > 2*K:
                        return read, coins & read, None, 0
        mate = {}  # outside to inside
        longest = 0
        while True:
            pool = h.union(mate)
            for b, x, y in self.bits:
                if x in pool and y in pool:
                    read |= b
            # Keep an alternating forest rooted at each free member of h.
            pred = {v: None for v in sorted(h.difference(mate.values()))}
            queue = list(pred)
            for v in queue:
                for out, w in sorted(mate.items()):
                    if w not in pred and coins & self.edge[v, out]:
                        pred[w] = v, out
                        queue.append(w)
            for b, x, y in self.bits:
                if read & b:
                    continue
                if y in pred:
                    x, y = y, x
                if x not in pred or y in pool:
                    continue
                read |= b
                if coins & b:
                    length = 0
                    while True:
                        mate[y] = x
                        length += 1
                        if pred[x] is None:
                            break
                        x, y = pred[x]
                    longest = max(longest, length)
                    assert len(mate) == len(set(mate.values()))
                    assert all(coins & self.edge[v, u] for u, v in mate.items())
                    break
            else:
                forced = h.difference(pred)
                assert (self.full ^ read) & ~self.hit[frozenset(forced)] == 0
                known = coins & read
                D = next(s for s in self.subsets if forced <= s <= pool
                         and not known & ~self.hit[s])
                return read, known, D if len(D) <= K else None, longest


def audit():
    t = Table(6)
    for K in (1, 2, 3):
        counts = Counter()
        stats = Counter()
        longest = 0
        for g in range(t.full+1):
            read, pos, D, depth = t.record(g, K)
            longest = max(longest, depth)
            tau = next(len(s) for s in t.subsets if not g & ~t.hit[s])
            touched = {v for b, x, y in t.bits if pos & b for v in (x, y)}
            assert len(touched) <= 4*min(K, tau)
            assert (D is None) == (tau > K)
            if D is not None:
                assert len(D) == tau
                assert not (pos | (t.full ^ read)) & ~t.hit[D]
            stats["reject" if D is None else "accept"] += 1
            if read != t.full:
                stats["unread"] += 1
            counts[read, pos, D] += 1
        for (read, pos, D), value in counts.items():
            assert value == 1 << (len(t.edges)-read.bit_count())
        print("m=6 K", K, "records", len(counts), dict(stats),
              "longest augment", longest)


if __name__ == "__main__":
    audit()
