"""Finite synthetic checks of triple-only agreement. Run with python3 -B.

The tables know the tiny sets to simulate pick replies. The score computation
uses only anchor probes and membership checks on reconstructed candidates.
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


# Each row gives anchor multiplicity and the two left/right profiles.
ROWS = ((1, (1, 1), (2, 0)), (1, (1, 1), (0, 2)), (2, (1, 0), (0, 1)))


def scan(m, pair):
    i = j = a = b = 0
    while i < m and j < m:
        l, r = pair(i, j)
        if l == r:
            a |= l << i
            i += 1
        else:
            b |= l << j
            j += 1
    assert i+j <= 2*m-1
    return (0, a) if i == m else (1, b)


def law():
    cases = 0
    for m in range(1, 5):
        limit = 2**m
        for y, z, phase in product(range(limit), range(limit), (0, 1)):
            for noise in range(2**(2*m-1)):
                def reply(i, j):
                    a, b = (y >> i) & 1, (z >> j) & 1
                    forced = phase ^ a
                    other = (noise >> (i+j)) & 1
                    return (forced, other) if a == b else (other, forced)
                which, word = scan(m, reply)
                assert word ^ (phase * (limit-1)) == (y, z)[which]
                cases += 1
    return cases


def old_control():
    # A failing transcript for the earlier linear coordinate routine.
    # Print the blank separately, and preserve the anchor and experiment
    # type in the syntax of all nonblank masks.
    words = {0, 1, 2}
    weak = []
    small = defaultdict(set)
    seen = defaultdict(set)
    for x in sorted(words):
        def probe(kind, mask):
            own = 2 if kind == "own" else 1
            copies = 2 if kind == "others" else 1
            anchor = frozenset(2*x+i for i in range(own))
            block = anchor.union(2*v+i for v in words - {x}
                                 if mask is not None and mask(v)
                                 for i in range(copies))
            pick = None
            if len(block) == 3:
                # If a word is doubled, pick its second copy.
                # Otherwise this is the ordinary triple, picking 00.
                pick = next((w for w in block if w % 2), 0)
                assert pick in block
                seen[block].add(pick)
            elif kind == "own":
                pick = 2*x+1
            elif kind == "ordinary" and mask is not None and x == 0:
                pick = 0
            if len(block) < 3:
                small[block].add(pick)
            return int(pick in anchor)

        found = set()
        blank = probe("ordinary", None)
        for kind in ("ordinary", "others", "own"):
            base = probe("own", None) if kind == "own" else blank
            signals = [[probe(kind, lambda v: (v >> i) & 1 == b) != base
                        for b in range(2)] for i in range(2)]
            if kind == "ordinary":
                full = probe(kind, lambda v: True)
                assert full == int(x == 0)
            if kind != "ordinary" or x != 0:
                assert not any(any(row) for row in signals)
                continue
            assert all(all(row) for row in signals)
            # Both sides of the first split signal. No silent split.
            for b in range(2):
                decoded = sum((probe(kind, lambda v: (v & 1) == b and (v >> j) & 1)
                               ^ base) << j for j in range(2))
                assert decoded == 3
                if decoded in words - {x}:
                    found.add(decoded)
        assert not found
        weak.append(1)
    assert all(len(picks) == 1 for picks in seen.values())
    assert small[frozenset({0})] == {0, None}
    assert sum(weak) == 3
    return tuple(weak)


class Table:
    def __init__(self, m, words, seed):
        self.m, self.words = m, words
        self.rng = Random(seed)
        self.replies = {}
        self.off = defaultdict(set)
        self.cost = 0
        self.rechecks = 0

    def pick(self, x, own, copies, code):
        anchor = frozenset(2*x+i for i in range(own))
        block = anchor.union(2*v+i for v in self.words - {x}
                             for i in range(copies(v)))
        key = block if len(block) == 3 else (block, x, own, code)
        if key not in self.replies:
            if len(block) == 3:
                choice = {self.rng.choice(sorted(block))}
            elif len(block) > 3:
                choice = {v for v in sorted(block) if self.rng.randrange(2)}
            elif self.rng.randrange(2):
                choice = {self.rng.choice(sorted(block))}
            else:
                choice = set()
            self.replies[key] = frozenset(choice)
        picked = self.replies[key]
        assert picked <= block
        if len(block) == 3:
            assert len(picked) == 1 and self.replies[block] == picked
        else:
            self.off[block].add(picked)
        self.cost += own
        return int(bool(anchor & picked))

    def discover(self, x):
        m = self.m
        found = set()
        for cut in range(m):
            for row, (own, zero, one) in enumerate(ROWS):
                def pair(i, j):
                    replies = []
                    for swap in (0, 1):
                        def copies(u):
                            side = (u >> cut) & 1
                            bit = (((u >> j) ^ swap) if side else (u >> i)) & 1
                            return (zero, one)[bit][side]
                        replies.append(self.pick(x, own, copies, (cut, row, i, j, swap)))
                    return replies
                _, value = scan(m, pair)
                for v in (value, value ^ (2**m-1)):
                    self.rechecks += 1
                    if v != x and v in self.words:
                        found.add(v)
        return set(sorted(found)[:2])

    def score(self, x):
        if x not in self.words:
            return None
        initial = self.cost, self.rechecks
        edges = {}

        def observe(v):
            if v not in edges:
                edges[v] = self.discover(v)

        def reach(v):
            return {v}.union(edges[v], *(edges[u] for u in edges[v]))

        def a(v):
            return self.pick(v, 1, lambda _: 1, "ordinary")

        def partial(v):
            view = reach(v)
            if len(view) == 1:
                return 1
            if len(view) == 3:
                return 0
            z, = edges[v]
            if v in edges[z]:
                return 0
            # Exclude z. No identifier of the third word is used.
            h = self.pick(v, 1, lambda u: 0 if u == z else 2, ("p", z))
            h += self.pick(v, 2, lambda u: int(u != z), ("q", z))
            bz = a(z)
            dz = 1-self.pick(v, 1, lambda u: 2*int(u == z), ("known", z))
            return {(0, 0): h-1, (0, 1): 1-2*a(v),
                    (1, 0): 0, (1, 1): 1-h}[bz, dz]

        observe(x)
        for v in sorted(edges[x]):
            observe(v)
        view = reach(x)
        result = 0
        if len(view) < 3:
            result = partial(x)
        if len(view) == 3:
            for v in sorted(view):
                observe(v)
            if all(edges[v] <= view for v in view):
                first = min(v for v in view if reach(v) == view)
                if x == first:
                    result = max(-1, min(1, 1-sum(partial(v) for v in sorted(view))))
        m = self.m
        assert len(edges) <= 3
        assert self.cost-initial[0] <= 3*(8*m*(2*m-1)+6)
        assert self.rechecks-initial[1] <= 18*m
        return result


def silent_tables():
    # On one triple exhaust all orientations and every ordinary and
    # doubled choice (the position within a chosen double is irrelevant).
    vertices = range(3)
    arcs = tuple(permutations(vertices, 2))
    counts = Counter()
    for mask in product((0, 1), repeat=len(arcs)):
        edges = {x: {y for (u, y), b in zip(arcs, mask) if b and x == u}
                 for x in vertices}
        for winner in vertices:
            for table in product((0, 1), repeat=len(arcs)):
                p = dict(zip(arcs, table))
                a = [int(x == winner) for x in vertices]
                silent = [x for x in vertices if not edges[x]]
                if any({p[x, y] for y in vertices if y != x} != {a[x]}
                       or len({p[y, x] for y in vertices if y != x}) > 1
                       for x in silent):
                    continue
                assert len(silent) < 3
                counts[len(silent)] += 1
                b, d = {}, {}
                for x in vertices:
                    others = set(vertices) - {x}
                    side = min(others - edges[x] or others)
                    b[x], d[x] = p[x, side], 1-p[side, x]
                    if x in silent:
                        assert b[x] == a[x]
                        assert all(d[x] == 1-p[u, x] for u in others)
                assert all(b[x]+d[y] == 1 for x, y in arcs
                           if y not in edges[x] and x not in edges[y])
    return dict(counts)


def batch_conflicts():
    # Two disjoint symbol pairs. Each has two forced profiles giving
    # different bits. Some single table entry must be assigned both bits.
    cases = 0
    for own, zero, one in ROWS:
        for other, other0, other1 in ROWS:
            if own != other:
                continue
            for phase, other_phase in product((0, 1), repeat=2):
                conflict = 0
                for assignment in product(range(3), repeat=4):
                    if assignment[:2] not in (zero, one):
                        continue
                    if assignment[2:] not in (other0, other1):
                        continue
                    left = phase ^ int(assignment[:2] == one)
                    right = other_phase ^ int(assignment[2:] == other1)
                    conflict += int(left != right)
                assert conflict == 2
                cases += 1
    return cases


def synthetic():
    counts = Counter()
    for m in range(4):
        for k in range(2**m + 1):
            for sub in combinations(range(2**m), k):
                words = frozenset(sub)
                for seed in range(3):
                    test = Table(m, words, seed)
                    total = 0
                    for x in range(2**m):
                        s = test.score(x)
                        if x not in words:
                            assert s is None
                            counts["invalid"] += 1
                            continue
                        assert test.score(x) == s and s in (-1, 0, 1)
                        counts["members"] += 1
                        total += s
                        for sign in (-1, 1):
                            tags = [sign] + ([1] if s > sign else [-1])*abs(s-sign)
                            assert sum(tags) == s and tags[0] == sign and len(tags) <= 3
                    if k in (1, 3):
                        assert total == 1
                    counts["sets"] += 1
                    counts["inconsistent small sets"] += sum(
                        len(block) < 3 and len(results) > 1
                        for block, results in test.off.items())
    assert counts["inconsistent small sets"]
    return dict(counts)


def dense():
    test = Table(5, frozenset(range(32)), 21)
    copies = []
    for x in sorted(test.words):
        s = test.score(x)
        sign = -1 if x & 2 else 1
        tags = [sign] + ([1] if s > sign else [-1])*abs(s-sign)
        assert sum(tags) == s and 1 <= len(tags) <= 3
        copies.extend((x, x & 1, i) for i in range(len(tags)))
    count = Counter(x for x, _, _ in copies)
    assert set(count) == set(test.words) and len(copies) == len(set(copies))
    assert {label for _, label, _ in copies} == {0, 1}
    return len(copies), max(count.values())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required")
    print("reply streams", law())
    print("old coordinate control", old_control())
    print("admissible tables by silent count", silent_tables())
    print("four-symbol conflict cases", batch_conflicts())
    print("synthetic", synthetic())
    print("dense passing slots, maximum per word", dense())
