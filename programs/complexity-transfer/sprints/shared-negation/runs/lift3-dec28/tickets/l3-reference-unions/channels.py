"""Small checks of forced complementary profiles, joins, and transcript bins."""
from collections import Counter
from itertools import combinations, product
from math import comb

from paths import signs


def check_gadget():
    # Subdivide one edge of K4 once and attach a controlling leaf.
    skeleton = [(0, 4), (1, 4), (4, 5), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    incident = [[i for i, e in enumerate(skeleton) if v in e] for v in range(6)]
    wires = []
    colors = {0: [], 1: []}
    for i, (u, v) in enumerate(skeleton):
        # Shift the first of three incidences to exclude both 000 and 111.
        ends = [int(len(incident[z]) == 3 and incident[z][0] == i) for z in (u, v)]
        s = signs(3+i % 4, *ends)
        path = [u] + [(i, j) for j in range(len(s)-1)] + [v]
        wires.extend(zip(path, path[1:]))
        for b in colors:
            colors[b].extend(c ^ b for c in s)
    nodes = set(sum(([u, v] for u, v in wires), []))
    profiles = {}
    for b in colors:
        active = [e for e, flag in zip(wires, colors[b]) if flag]
        deg = Counter(v for e in active for v in e)
        assert max(deg.values()) <= 2
        assert all(deg[u] + deg[v] <= 3 for u, v in active)
        profiles[b] = {v: tuple(a for e, a in zip(wires, colors[b]) if v in e) for v in nodes}
    assert all(profiles[0][v] != profiles[1][v] for v in nodes)
    # Binary consistency for the two local profiles is just equality
    # of their decoded bits on the endpoints of every used link.
    for i, e in enumerate(wires):
        for b, c in product(range(2), repeat=2):
            assert (colors[b][i] == colors[c][i]) == (b == c)
    seen = {5}
    while seen != nodes:
        enlarged = seen | {v for e in wires if seen.intersection(e) for v in e}
        assert enlarged != seen
        seen = enlarged
    print("signed equality gadget", len(nodes), "sites", len(wires), "links")


def paths(t):
    # Tuple at each site as a function of the decoded incoming phase.
    left = (0, 1)
    inner = ((0, 1), (1, 0))
    right = (0, 1)
    patterns = []
    for z in product(range(2), repeat=t-1):
        if all((z[i], z[i+1]) in inner for i in range(t-2)):
            entries = (left.index(z[0]),) + tuple(inner.index((z[i], z[i+1]))
                       for i in range(t-2)) + (right.index(z[-1]),)
            patterns.append(frozenset(2*i+b for i, b in enumerate(entries)))
    assert len(patterns) == 2 and not patterns[0] & patterns[1]
    data = frozenset(range(2*t))
    for b in (0, 1):
        x = data - {1-b}
        assert [p for p in patterns if p <= x] == [patterns[b]]
        for i in patterns[b]:
            assert not any(p <= x-{i} for p in patterns)
    return patterns


def joins():
    t, r = 6, 9
    pats = paths(t)
    controls = frozenset(2*t*i+b for i in range(r) for b in (0, 1))
    common = frozenset(range(2*t*r)) - controls

    def raw(u):
        return common | {2*t*i+int(i in u) for i in range(r)}

    def obligations(u):
        return frozenset(2*t*i+j for i in range(r) for j in pats[int(i in u)])

    count = 0
    for b in range(1, 5):
        sphere = [frozenset(s) for s in combinations(range(r), b)]
        for x in sphere:
            for y in sphere:
                diff = x ^ y
                z = raw(x) | raw(y)
                assert len(z) == len(raw(x)) + len(diff) <= len(raw(x))+2*b
                needed = obligations(x) | obligations(y)
                assert needed <= z
                forced = {i for i in range(r)
                          if all(2*t*i+j in needed for j in range(2*t))}
                assert forced == diff and len(diff) == 2*len(y-x)
                count += 1
            for d in range(2*b+1):
                # Exact size of the cap around a representative in the sphere.
                cap = sum(comb(b, i)*comb(r-b, i) for i in range(d//2+1))
                assert cap == sum(len(x ^ y) <= d for y in sphere)
    print("path joins", count, "paths", r, "sites per path", t)


def ranks():
    # No ambiguous path per channel. A transcript can support several
    # independent orientation preferences, tried in parallel.
    total = 0
    for r in range(1, 7):
        states = list(product((1, 2, 3), repeat=r))
        for channels in (1, 2, 4):
            # A constant transcript covers h fresh controls only if
            # the predicted orientations cover all 2^h outcomes.
            h = channels.bit_length()
            for d in range(h+1):
                b = h+d
                profiles = list(product((1, 2), repeat=b))
                for free in combinations(range(b), d):
                    choices = [z for z in profiles if all(z[i] == 1 for i in range(b)
                                                         if i not in free)]
                    assert len(choices) == 2**d
                assert channels*2**d < len(profiles)
                # Diagnostic on the exact free-count rank. Check monotonicity
                # along each covering edge, and the full chain budget.
                rank = {s: s.count(3) for s in states}
                for s in states:
                    for i, v in enumerate(s):
                        if v != 3:
                            continue
                        for a in (1, 2):
                            child = s[:i] + (a,) + s[i+1:]
                            assert rank[child] < rank[s]
                            total += 1
                assert (1 << r.bit_length()) >= 1+r//b
    print("signed-rank edge comparisons", total)


if __name__ == "__main__":
    for length in range(2, 14):
        paths(length)
    check_gadget()
    joins()
    ranks()
