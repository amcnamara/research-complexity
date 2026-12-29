"""Finite counting checks for (9) and (11). No asymptotic premise."""
from collections import Counter
from itertools import combinations, product


# A triangle joined to a unit anchor by a stem. Its internal degrees
# on the active star are 3, 2, 2. One extra request is bit 4.
# All guest triangles are disjoint in the active subgraph.
unit, request = 1, 16
stars = (1, 11, 6, 12)  # stem, stem+two cycle ends, next, next
terminals = {
    "series": (unit, request),
    "parallel": (0, unit | request),
}
edges = ((0, 1), (1, 2), (2, 3), (3, 1))


def probe(dom):
    reach = {0}
    for _ in range(4):
        for i, (a, b) in enumerate(edges):
            if a in reach or b in reach:
                if all(any(s & (1 << i) for s in dom[v]) for v in (a, b)):
                    reach.update((a, b))
    second = any(s.bit_count() == 1 for j in reach - {0} for s in dom[j])
    # Directions at non-anchors. The unit edge is fixed to one.
    dirs = [{s ^ t for s in d for t in d} | {0} for d in dom[1:]]
    eligible = any(all(w & bits in opts for bits, opts in zip(stars[1:], dirs))
                   for w in range(1, 16, 2))
    z, l, p = (b in dom[0] for b in (0, unit, unit | request))
    return z or second or (l and eligible), z and p and eligible, second


def mixed_checks():
    seen = {}
    for role, ports in terminals.items():
        for word in range(8):
            dom = [ports] + [(0, bits) if word & (1 << i) else (0,)
                             for i, bits in enumerate(stars[1:])]
            val = probe(dom)
            assert val == (role == "parallel" or word == 7,
                           role == "parallel" and word == 7, False)
            seen[role, word] = val
    extra = []
    # Additional guest tree on these unused slots, through the anchor.
    for tree in (3, 9, 7, 11, 13):
        row = [(tree & s,) for s in stars]
        assert probe(row) == (True, False, True)
        extra.append(probe(row))
    stats = Counter()
    for x, s, y, tree in product(range(8), range(8), range(8), extra):
        vals = (seen["series", x], seen["series", s], seen["parallel", y], tree)
        test = all(z[0] for z in vals) or any(z[1] for z in vals)
        # d = h by summation. Series and data demand 1-d, parallel h.
        actual = any((d or (x == 7 and s == 7)) and (not d or y == 7)
                     for d in (0, 1))
        assert test == actual
        stats[test] += 1
    print("mixed profiles", dict(stats))


def tree_patterns():
    # The three-cube graph is bridgeless and edge-transitive.
    cube = [(u, u ^ (1 << i)) for u in range(8) for i in range(3)
            if u < (u ^ (1 << i))]
    trees = []
    for idx in combinations(range(12), 7):
        reach = {0}
        for _ in range(7):
            for i in idx:
                if reach.intersection(cube[i]):
                    reach.update(cube[i])
        if len(reach) == 8:
            trees.append(sum(1 << i for i in idx))
    n = len(trees)
    assert n == 384 and all(sum((t >> i) & 1 for t in trees)*12 == 7*n
                            for i in range(12))
    maxima = [0]*13
    for m in range(1 << 12):
        j = m.bit_count()
        count = Counter(t & m for t in trees)
        # Single-polarity principal minors, and arbitrary prescribed bits.
        assert count[0]*12**j <= n*5**j
        assert count[m]*12**j <= n*7**j
        mx = max(count.values())
        assert mx**2 * 12**j <= n**2 * 7**j
        maxima[j] = max(maxima[j], mx)
    print("trees", n, "masks", 1 << 12, "maxima", maxima)


if __name__ == "__main__":
    mixed_checks()
    tree_patterns()
