"""Finite checks of the combinatorial argument only. Run with python3 -B."""

from collections import Counter
from functools import reduce
from itertools import combinations, combinations_with_replacement, product
from operator import xor


def parity(x):
    return x.bit_count() % 2


def swaps():
    counts = Counter()
    patterns = [i for i in range(16) if i.bit_count() <= 2]
    for a, b, z in product(patterns, patterns, range(2)):
        if a == b:
            continue
        same = parity(a) == parity(b)
        blocks = [a] * 4 if same else [a, b] * 4
        total = z ^ parity(a)
        exception = total ^ parity(reduce(xor, blocks))
        images = set()
        for mask in range(16):
            current = blocks.copy()
            for i in range(4):
                if not (mask >> i) & 1:
                    continue
                changes = [(i, b)] if same else [(2 * i, b), (2 * i + 1, a)]
                for pos, new in changes:
                    other = reduce(xor, current) ^ current[pos]
                    assert parity(other) ^ exception == z
                    current[pos] = new
                assert parity(reduce(xor, current)) ^ exception == total
            images.add(tuple(current))
            counts["equal" if same else "opposite"] += 1
        assert len(images) == 16
    for h in range(2, 11):
        for w in range(1, h):
            orbit = [x for x in range(1 << h) if x.bit_count() == w]
            q = len(orbit)
            sides = [sum(parity(c & x) for x in orbit) for c in range(1 << h)]
            assert sum((2 * s - q) ** 2 for s in sides) == q * (1 << h)
            assert min((2 * s - q) ** 2 for s in sides) <= q
            assert h * sides[1] == q * w
            counts["layers"] += 1
    # Zero or a singleton in each block, represented by a single bit.
    for q in range(2, 11):
        seen = Counter()
        for x in product(range(2), repeat=q):
            total = reduce(xor, x)
            message = tuple((total ^ a) ^ parity(a) for a in x)
            assert all(v == (a ^ reduce(xor, x[:i] + x[i + 1:]))
                       for i, (a, v) in enumerate(zip(x, message)))
            seen[message] += 1
        assert len(seen) == 2 and seen[(0,) * q] == 1 << (q - 1)
        counts["mask_inputs"] += 1 << q
    # A bound for each separate restriction need not add across batches.
    grid = [[1 + i if i == j else 0 for j in range(4)] for i in range(4)]
    assert all(len(set(row)) == 2 for row in grid + list(zip(*grid)))
    assert len(set().union(*grid)) == 5 > 2 * 2
    print("parities", dict(counts))


class Graph:
    """Raw inputs, topologically ordered gates, then distinct output sinks."""

    def __init__(self, n, gates, outputs):
        self.n = n
        self.start = n + len(gates)
        self.term = set(range(self.start, self.start + len(outputs)))
        self.out = [[] for _ in range(self.start + len(outputs))]
        for i, x in enumerate(outputs):
            self.out[x].append(self.start + i)
        self.size = 0
        for j in reversed(range(len(gates))):
            y = n + j
            if self.out[y]:
                self.size += 1
                for x in gates[j]:
                    assert x < y
                    self.out[x].append(y)
        self.branch = {i for i, out in enumerate(self.out) if len(out) >= 2}
        self.next = {x: tuple(map(self.first, self.out[x])) for x in self.branch}

    def first(self, v):
        while len(self.out[v]) == 1:
            v = self.out[v][0]
        assert v in self.branch | self.term
        return v

    def hits(self, inputs, cut):
        # Check the original directed paths, without any contractions.
        reach = inputs - cut
        for x in range(self.start):
            if x in reach:
                reach.update(set(self.out[x]) - cut)
        return reach.isdisjoint(self.term)

    def classify(self, inputs):
        owner = {}
        for x in sorted(inputs):
            if not self.out[x]:
                assert self.hits({x}, set())
                return "unused"
            v = self.first(x)
            if v in owner:
                assert self.hits({x, owner[v]}, {v})
                return "pair"
            owner[v] = x
        active = self.branch & owner.keys()
        explicit = (self.branch - active) | self.term
        edges = {u: tuple(-1 if v in active else v for v in self.next[u])
                 for u in active if len(self.out[u]) == 2}
        assert all(v in explicit or v == -1 for pair in edges.values() for v in pair)
        lower = 3 * len(inputs) - self.size - 4 * len(self.term) - 1
        assert len(edges) - len(explicit) - 1 >= lower
        return owner, active, edges

    def lift(self, state, labels):
        owner, active, edges = state
        endpoints = {v for u in labels for v in edges[u]}
        assert len(endpoints) < len(labels)
        succ = {v for u in labels for v in self.next[u]}
        W = (succ & active) - labels
        P = succ - active
        assert P == endpoints - {-1}
        batch = {owner[v] for v in labels | W}
        cut = P | W
        assert len(cut) < len(batch) <= 3 * len(labels)
        assert self.hits(batch, cut)
        return batch, cut


def small_graphs():
    count = Counter()
    # Both input orders have the same topology. Permit parallel pins.
    pairs = [list(combinations_with_replacement(range(i), 2)) for i in range(4, 7)]
    for gates in product(*pairs):
        for outputs in [(6,), (6, 6), (6, 0)]:
            g = Graph(4, gates, outputs)
            count["graphs"] += 1
            for mask in range(16):
                state = g.classify({i for i in range(4) if mask >> i & 1})
                if isinstance(state, str):
                    count[state] += 1
                    continue
                count["density"] += 1
                _, _, edges = state
                for j in range(2, len(edges) + 1):
                    for labels in combinations(edges, j):
                        if len({v for u in labels for v in edges[u]}) < j:
                            g.lift(state, set(labels))
                            count["lifts"] += 1
    assert all(count[k] for k in ("unused", "pair", "density", "lifts"))
    print("topologies", dict(count))


def many_incoming():
    # Each x has two exits that meet at the final branching owner of z.
    # All gates before this owner have one exit. The two sinks read the root.
    for n in (16, 64, 256):
        z = n - 1
        gates = [(i, i) for i in range(z)]
        root = n
        for leaf in range(n + 1, n + z):
            gates.append((root, leaf))
            root = n + len(gates) - 1
        gates.append((root, z))
        root = n + len(gates) - 1
        g = Graph(n, gates, (root, root))
        pins = set(range(n))
        before = g.classify(pins)
        after = g.classify(pins - {z})
        assert all(before[2][x] == (-1, -1) and after[2][x] == (root, root)
                   for x in range(z))
        assert len(before[2]) - len(after[2]) == 1
        # Exercise the cap bookkeeping with batches of size at most three.
        B, t, R = 8, 4, 3
        used, cut = set(), set()
        for j in range(n // B):
            load = Counter(i // B for i in used)
            frozen = used | {i for i in pins if load[i // B] >= t - R + 1}
            assert (t - R + 1) * len(frozen) <= B * len(used)
            state = g.classify(pins - frozen)
            batch, sep = g.lift(state, {j * B, j * B + 1})
            assert batch.isdisjoint(frozen) and sep == {root}
            used.update(batch)
            cut.update(sep)
            assert max(Counter(i // B for i in used).values()) <= t
            assert len(cut) + j + 1 <= len(used)
            assert g.hits(used, cut)
        print("incoming", 2 * z, "batches", n // B, "used", len(used), "cut", len(cut))


def guard_control():
    # Three four-bit OR trees and one exterior bit. On a nonempty
    # single group, all other gates are constant or index-dependent.
    r, t, d = 3, 4, 5
    groups = [((1 << t) - 1) << (t * i) for i in range(r)]
    nodes = (1, 2, 4, 8, 3, 12, 15)
    taps = [(i, mask) for i in range(r) for mask in nodes]
    for x in range(1 << (r * t + 1)):
        active = [bool(x & g) for g in groups]
        a, b, c = active
        guard = (a and b) or ((a or b) and c) or bool(x >> (r * t))
        assert guard == (sum(active) > 1 or bool(x >> (r * t)))
        if not guard:
            assert any(x & g == x for g in groups)
    checked = 0
    for choice in combinations(taps, d):
        local = [[mask for i, mask in choice if i == j] for j in range(r)]
        masks = min(local, key=len)
        assert len(masks) <= d // r
        pinned = 1
        for mask in masks:
            pinned |= mask & -mask
        free = [1 << j for j in range(t) if not (pinned >> j) & 1]
        other = pinned | free[0] | free[1]
        assert parity(pinned) == parity(other) and other != pinned
        assert all((m & pinned) and (m & other) for m in masks)
        checked += 1
    print("guard inputs", 1 << (r * t + 1), "tap sets", checked)


if __name__ == "__main__":
    swaps()
    small_graphs()
    many_incoming()
    guard_control()
