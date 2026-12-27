"""Actual acyclic gate lists for the deterministic and public constructions.

The two address words are numbered from the low bit in each. Physical
gates hold only a wire and two destinations, or one terminal bit.
"""

from collections import Counter
from functools import cache
from itertools import product
from random import Random


class Graph:
    def __init__(self, n):
        self.n = n
        self.h = 1 << n
        self.nodes = [0, 1]
        self.start = None

    def gate(self, wire, left, right):
        v = len(self.nodes)
        assert 0 <= wire < 2*self.n+self.h and max(left, right) < v
        self.nodes.append((wire, left, right))
        return v

    def discard(self, cells, ends):
        for j in reversed(cells):
            ends = tuple(self.gate(2*self.n+j, v, v) for v in ends)
        return ends

    def walk(self, x, i, table):
        z = x | (i << self.n) | (table << (2*self.n))
        v = self.start
        while v >= 2:
            j, lo, hi = self.nodes[v]
            yield v
            v = hi if (z >> j) & 1 else lo
        yield v

    def test(self, s, x, i, table):
        path = list(self.walk(x, i, table))
        wires = [self.nodes[v][0] for v in path[:-1]]
        assert len(set(wires)) == len(wires)
        assert set(range(2*self.n)) <= set(wires)
        assert 2*self.n+self.h-s <= len(wires) <= 2*self.n+self.h
        return path[-1], 2*self.n+i in wires

    def audit(self, s):
        """Propagate the union of pasts and the shortest arrival at every gate."""
        past = {self.start: 0}
        pathlen = {self.start: 0}
        for v in range(self.start, 1, -1):
            if v not in past:
                continue
            j, lo, hi = self.nodes[v]
            assert not (past[v] >> j) & 1
            for w in (lo, hi):
                past[w] = past.get(w, 0) | past[v] | (1 << j)
                pathlen[w] = min(pathlen.get(w, 2*self.n+self.h), pathlen[v]+1)
        address = (1 << (2*self.n)) - 1
        must = {0: 0, 1: 0}
        for v, node in enumerate(self.nodes[2:], 2):
            j, lo, hi = node
            must[v] = (must[lo] & must[hi]) | (1 << j)
        assert must[self.start] & address == address
        for v in (0, 1):
            if v in past:
                assert pathlen[v] >= 2*self.n+self.h-s
        assert all(past[v].bit_count()-pathlen[v] <= s for v in past)
        return len(past)


def exact(n, s):
    """Read the target, then all siblings starting at the allowed block."""
    g = Graph(n)
    u = (s+1).bit_length()-1

    @cache
    def resume(e, j):
        if e == n:
            return (0, 1)
        start = (j ^ 1) << e
        return g.discard(range(start, start+(1 << e)), resume(e+1, j//2))

    def pairs(k, i):
        if k == n:
            v0, v1 = resume(u, i >> u)
            return (g.gate(2*n+i, v0, v0), g.gate(2*n+i, v0, v1))
        a = pairs(k+1, i)
        b = pairs(k+1, i+(1 << k))
        return tuple(g.gate(n+k, g.gate(k, a[f], a[0]), g.gate(k, b[0], b[f]))
                     for f in range(2))

    g.start = pairs(0, 0)[1]
    assert len(g.nodes) == (8+2*(n-u))*g.h-4
    return g


def parity(masks, z):
    ans = 0
    for k, mask in enumerate(masks):
        if (z >> k) & 1:
            ans ^= mask
    return ans


def public(n, q, rounds, masks, trials=None):
    """Compile first-zero partitions with two parity bits. Small controls
    may use fewer trials and take the actual largest leaf as the cap.
    """
    g = Graph(n)
    if trials is None:
        trials = q << q
    c = rounds*q*trials
    assert c <= n and len(masks) == n
    suffix = (0, 1)
    sizes = []

    def update(wire, left, right):
        return tuple(g.gate(wire, left[f], right[f ^ masks[wire % n]]) for f in range(4))

    def finish(cells, k):
        if k == n:
            j, = cells
            return tuple(g.gate(2*n+j, suffix[0], suffix[int(f == 0)]) for f in range(4))
        lo = [j for j in cells if not (j >> k) & 1]
        hi = [j for j in cells if (j >> k) & 1]
        a = finish(lo, k+1) if lo else None
        b = finish(hi, k+1) if hi else None
        # Redirect an absent child, but update the sketch with the real bit.
        return update(n+k, a or b, b or a)

    def partition(cells, stage):
        nonlocal suffix
        if stage == rounds:
            sizes.append(len(cells))
            ans = finish(cells, 0)
            for k in reversed(range(c, n)):
                ans = update(k, ans, ans)
            suffix = g.discard(cells, suffix)
            return ans
        base = stage*q*trials
        chunks = [[] for _ in range(trials+1)]
        for j in cells:
            bucket = next((r for r in range(trials)
                           if ((j >> (base+r*q)) & ((1 << q)-1)) == 0), trials)
            chunks[bucket].append(j)
        assert all(chunks)
        # Compile right to left so the saved suffix starts after this subtree.
        nxt = partition(chunks[-1], stage+1)
        for r in reversed(range(trials)):
            success = partition(chunks[r], stage+1)
            for k in reversed(range(base+(r+1)*q, base+trials*q)):
                success = update(k, success, success)
            failure = g.discard(chunks[r], nxt)
            for k in reversed(range(base+r*q, base+(r+1)*q)):
                success, failure = update(k, success, failure), update(k, failure, failure)
            nxt = success
        return nxt

    g.start = partition(list(range(g.h)), 0)[0]
    assert sum(sizes) == g.h
    if trials == q << q:
        assert max(sizes) <= (g.h >> (q*rounds))
    return g, max(sizes)-1


def run():
    rng = Random(678)
    total = 0
    for n in range(1, 11):
        h = 1 << n
        for s in range(h) if n <= 3 else sorted({0, 1, h//3, h//2-1, h-2, h-1}):
            g = exact(n, s)
            g.audit(s)
            cases = product(range(h), range(h), range(1 << h)) if n <= 3 else (
                (x, x if j%2 else rng.randrange(h), rng.getrandbits(h))
                for j in range(24) for x in [rng.randrange(h)])
            for x, i, table in cases:
                value, used = g.test(s, x, i, table)
                assert used and value == ((x == i) & (table >> i))
                total += 1
    print("deterministic inputs", total)
    for n in (2, 3):
        h = 1 << n
        misses = queries = 0
        errors = Counter()
        for masks in product(range(4), repeat=n):
            g, s = public(n, 1, 1, masks)
            g.audit(s)
            for x, i, table in product(range(h), range(h), range(1 << h)):
                value, used = g.test(s, x, i, table)
                assert (x != i or used) and (not value or parity(masks, x ^ i) == 0)
                queries += used
                misses += not used
                if value != ((x == i) & (table >> i)):
                    errors[x, i, table] += 1
        assert max(errors.values()) == 4**n//4
        print("public", n, s, "asked", queries, "skipped", misses,
              "maximum bad seeds", max(errors.values()), "of", 4**n)
    for n, q, p, trials in ((4, 1, 2, None), (8, 2, 1, 4), (10, 2, 2, 2), (12, 1, 3, None)):
        masks = [rng.randrange(4) for _ in range(n)]
        g, s = public(n, q, p, masks, trials)
        seen = g.audit(s)
        for i in range(1 << n):
            for x in (i, rng.randrange(1 << n)):
                table = rng.getrandbits(g.h)
                v, used = g.test(s, x, i, table)
                if x == i:
                    assert used and v == (table >> i) & 1
                if parity(masks, x ^ i):
                    assert v == 0
        print("sample", n, q, p, s, seen)


if __name__ == "__main__":
    run()
