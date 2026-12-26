"""Finite tests for monotone disjunctions, witness counts and upper intervals."""

from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial


def inside(x, y):
    return not (x & ~y)


def first_bit(x):
    assert x > 0
    return x & -x


def holds(family, word):
    return any(inside(t, word) for t in family)


def pairs():
    """First four bits form the isolated word, last two lie outside it."""
    word, cutoff = 15, 2
    probes = []
    for p in range(word + 1):
        for n in range(64):
            loss = p & ~n
            if loss.bit_count() == 1:
                probes.append((p, n, loss))

    counts = [0, 0]
    transfers = [0, 0]
    failures = [0, 0, 0]
    for terms in combinations_with_replacement(range(64), 2):
        overlap = int(bool(terms[0] & terms[1]))
        counts[overlap] += 1
        representatives = [x for x in terms if x.bit_count() == 1]
        mark = min(representatives, default=0)
        for p, n, lost in probes:
            if not holds(terms, p) or mark == lost:
                continue
            must_hit = lost in representatives
            blocked = 0
            long_ok = True
            for term in terms:
                if not inside(term, word):
                    continue
                if term.bit_count() > cutoff:
                    long_ok &= not inside(term, p)
                elif term.bit_count() == 2 and term & lost:
                    blocked |= first_bit(term & ~lost)
            checks = (not must_hit or bool(mark & n), not (blocked & p), long_ok)
            if all(checks):
                assert holds(terms, n)
                transfers[overlap] += 1
            elif sum(checks) == 2 and not holds(terms, n):
                failures[checks.index(False)] += 1
    assert all(failures) and all(transfers)
    # Swapping positions 0 and 2 in either direction can lose a passing pair.
    for p, n in ((3, 6), (12, 9)):
        assert holds((3, 12), p) and not holds((3, 12), n | 48)
    print("term pairs disjoint/overlap", counts, "transfers", transfers,
          "failures dropping hit/avoid/long", failures)


def affine():
    """S is an affine image. Test H=L={1} and target pivot j=0."""
    m, k = 11, 4
    universe = range(1 << m)
    sets = {sum(1 << ((a * x + b) % m) for x in range(1, k + 1))
            for a in range(1, m) for b in range(m)}
    wins = [holds(sets, q) for q in universe]
    # Group by pivot so the slopes yielding a hit at 1 are precomputed.
    masks = [r for r in universe if r.bit_count() > k and not wins[r]]
    tried, smallest = 0, m
    for a in range(m):
        slots = [(a + pow(s, -1, m)) % m for s in range(1, m)]
        assert len(set(slots)) == m - 1 and a not in slots
        for S in sets:
            if not (S >> a) & 1:
                continue
            for r in masks:
                n = (S | r) ^ (1 << a)
                if (r >> a) & 1 or wins[n]:
                    continue
                hits = [t for t in slots if (r >> t) & 1]
                available = [t for t in hits if not (S >> t) & 1]
                assert len(hits) == r.bit_count() and len(available) >= len(hits) - k
                assert available
                tried += 1
                smallest = min(smallest, len(available))
    assert tried
    print("overlapping hit and avoidance", tried, "minimum slopes", smallest)


def geometry():
    """Each witness uses anchors and a triangle with three usable pairs."""
    w, K = 7, 5
    free = tuple(range(w - K + 3))
    pairs = list(combinations(free, 2))
    # Pick one witness for each edge and delete its third free vertex.
    rest = {}
    for edge in pairs:
        third = next(x for x in free if x not in edge)
        clique = set(edge) | {third} | set(range(len(free), w))
        assert len(clique) == K and sum(set(e) <= clique for e in pairs) == 3
        rest[edge] = set(range(w)) - (clique - {third})
        assert len(rest[edge]) == w - K + 1
        assert all(rest[edge] & set(other) for other in pairs if other != edge)
    events = dict.fromkeys(pairs, 0)
    for order in permutations(range(w)):
        pos = {a: i for i, a in enumerate(order)}
        which = [e for e in pairs if max(map(pos.get, e)) < min(map(pos.get, rest[e]))]
        assert len(which) == 1
        events[which[0]] += 1
    assert all(value * comb(w - K + 3, 2) == factorial(w) for value in events.values())
    print("physical edges", len(pairs), "permutations", factorial(w),
          "hits per pair", events[pairs[0]])


def closure():
    """Every pair family on five positions and every possible insertion core."""
    universe = range(32)
    pool = [t for t in universe if t.bit_count() == 2]
    steps, backgrounds = 0, 0
    for code in range(1, 1 << len(pool)):
        family = [x for j, x in enumerate(pool) if (code >> j) & 1]
        old = [holds(family, x) for x in universe]
        for core in (0, 1, 2, 4, 8, 16):
            supersets = [t for t in family if inside(core, t)]
            if not supersets:
                continue
            shortened = [core] + [t for t in family if t not in supersets]
            new = [holds(shortened, x) for x in universe]
            assert all(not old[x] or new[x] for x in universe)
            steps += 1
            for r in universe:
                if not any(inside(t & ~core, r) for t in supersets):
                    continue
                assert all(old[x] == new[x] for x in universe if inside(r, x))
                backgrounds += 1
    # Agreement at the empty mask by itself is insufficient.
    assert not holds([3, 5], 0) and not holds([1], 0)
    assert not holds([3, 5], 1) and holds([1], 1)
    print("core insertions", steps, "certified upper intervals", backgrounds)


def cyclic():
    """Coverage of a pivot in every affine copy of the identity support."""
    for m, k in ((101, 10), (257, 16), (1009, 31)):
        radius = (2 * m + k - 1) // k
        assert 2 * radius < m
        minimum = k
        for slope in range(1, m):
            image = [slope * x % m for x in range(1, k + 1)]
            for pivot in image:
                hits = sum(0 < min((z-pivot) % m, (pivot-z) % m) <= radius
                           for z in image)
                minimum = min(minimum, hits)
        assert minimum
        print("cyclic", (m, k), "distinct pairs", m * radius,
              "minimum partners", minimum)


if __name__ == "__main__":
    pairs()
    affine()
    geometry()
    closure()
    cyclic()
