"""Exact record probabilities with and without replacement.

Use the 64-label block, k=R=2 and a 4096-label pool. Three of the
distinguished labels take part and 58 are isolated. The three random
slots may contain any labels of the pool. Only nine are incident with
a requirement, so all other draws can be counted by multiplicity.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import perm

D = (0, 4, 8)
ACTIVE = tuple(i for i in range(12) if i not in D)
POOL = 4096
OTHER = POOL-len(ACTIVE)
SLOTS = range(3, 6)
# Three fixed edges and up to three more per sampled label.
UNIT = 2**12


def requirements(names):
    def key(edge):
        u, v = sorted(names[i] for i in edge)
        return ((u+7*v) % 17, u, v, edge)
    edges = list(combinations(range(3), 2))
    for i in SLOTS:
        x = names[i]
        if x in ACTIVE:
            edges.extend((v, i) for v in range(3) if (x+v) % 4 != 0)
    return sorted(edges, key=key)


def runs(edges, priority):
    """Branch on every coin and record only the queried ones.
    Edges omitted from edges have a deterministic negative reply.
    """
    for bits in range(1 << len(edges)):
        matched = set()
        read, pos = set(), set()

        def query(i):
            read.add(i)
            if bits >> i & 1:
                pos.add(i)
                return True
            return False

        for i, (u, v) in enumerate(edges):
            if u not in matched and v not in matched and query(i):
                matched.update((u, v))
        if len(matched) > 4:
            continue
        z, saturated = matched.copy(), set()
        for u in sorted(matched, key=priority):
            count = 0
            for i, pair in enumerate(edges):
                if i in read or u not in pair:
                    continue
                v = sum(pair)-u
                if v not in z and query(i):
                    z.add(v)
                    count += 1
                    if count == 2:
                        saturated.add(u)
                        break
        for i, (u, v) in enumerate(edges):
            if i not in read and u in z and v in z:
                query(i)
        positive = frozenset(edges[i] for i in pos)
        ordered = sorted(z, key=priority)
        chosen = next((c for k in range(3) for c in combinations(ordered, k)
                       if all(i in c or j in c for i, j in positive)), None)
        if chosen is None:
            continue
        marks = frozenset(chosen) | saturated
        assert len(marks) <= 3
        assert all(i in marks or j in marks for e, (i, j) in enumerate(edges) if e not in read)
        yield positive, frozenset(edges[i] for i in read), frozenset(z), marks


def slotsums(vals, count):
    """Values are 2^12 times the ordinary-slot factors on the active names.
    The other names have factor one. Count all injective ordered tuples."""
    powers = [OTHER*UNIT**j + sum(v**j for v in vals) for j in (1, 2, 3)]
    p, q, r = powers
    return p**count, (1, p, p*p-q, p**3-3*p*q+2*r)[count]


def check():
    fixed, local = {}, defaultdict(dict)
    total, distinct = Counter(), Counter()
    holes = 0
    for raw in product(ACTIVE+(None,), repeat=3):
        # Isolates never answer positively or affect a coin. Use distinct
        # placeholders even in the repeat count, and price the copies below.
        names = D + tuple(x if x is not None else 20+i for i, x in enumerate(raw))
        edges = requirements(names)
        missing = raw.count(None)
        mult = OTHER**missing
        exact = perm(OTHER, missing) if len(set(names)) == 6 else 0
        outcomes = Counter(runs(edges, lambda i: (names[i], i)))
        assert sum(outcomes.values()) <= 1 << len(edges)
        for (pos, read, z, marked), count in outcomes.items():
            assert count == 1 << (len(edges)-len(read))
            if any(names.count(names[i]) > 1 for i in z if i in SLOTS):
                continue
            reserved = tuple((i, names[i]) for i in SLOTS if i in z)
            key = pos, reserved
            ordinary = set(SLOTS)-z
            internal = frozenset(e for e in read if ordinary.isdisjoint(e))
            assert fixed.setdefault(key, (internal, marked)) == (internal, marked)
            for i in ordinary:
                x = names[i]
                j = sum(i in e for e in read)
                if x in ACTIVE:
                    assert local[key].setdefault(x, j) == j
                else:
                    assert j == 0
            if any(i in ordinary and e not in read for e in edges for i in e):
                holes += 1
            coin = count*(UNIT >> len(edges))
            total[key] += mult*coin
            distinct[key] += exact*coin

    strict = 0
    for key, (internal, _) in fixed.items():
        reserved = {x for i, x in key[1]}
        r = 3-len(reserved)
        if r:
            assert set(local[key]) == set(ACTIVE)-reserved
        vals = [UNIT >> j for j in local[key].values()]
        iid, unique = slotsums(vals, r)
        # Cancel the common probability denominator POOL^3 * UNIT.
        scale = (1 << len(internal))*UNIT**r
        assert total[key]*scale == iid*UNIT
        assert distinct[key]*scale == unique*UNIT
        assert distinct[key] <= total[key]
        strict += distinct[key] < total[key]
    assert sum(total.values()) <= POOL**3 * UNIT
    assert sum(distinct.values()) <= perm(POOL, 3) * UNIT
    assert strict and holes
    print('accepted records', len(fixed), 'strict drops', strict,
          'cases with ordinary unread comparisons', holes)
    print('reserved repeat and distinct totals', sum(total.values()), sum(distinct.values()),
          'over', POOL**3*UNIT)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check()
