"""Independent two-pebble checks on the original vertex set. Python 3, stdlib.
No import of the proposed record, projection or covering routines.
"""

from itertools import permutations


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(row) <= 3 for row in adj)
    return adj


def transpose(rel, m):
    other = [set() for _ in range(m)]
    for x, matches in enumerate(rel):
        for y in matches:
            other[y].add(x)
    return other


def forward(g, h, rel):
    # For each desired move to x, which w in h allow a matching answer
    # adjacent to w? Which allow an answer distinct and nonadjacent to w?
    universe = set(range(len(h)))
    # Requests with the same available answers can be grouped. An empty
    # answer set is retained, so a missing type really causes a failure.
    groups = {}
    for x, choices in enumerate(rel):
        groups.setdefault(frozenset(choices), set()).add(x)
    possible = []
    for ys, xs in groups.items():
        near = set().union(*(h[y] for y in ys))
        far = set().union(*(universe - h[y] - {y} for y in ys))
        possible.append((xs, near, far))
    out = []
    for v, matches in enumerate(rel):
        keep = set(matches)  # includes the equality move
        for xs, near, far in possible:
            if xs & g[v]:
                keep.intersection_update(near)
            if xs - g[v] - {v}:
                keep.intersection_update(far)
        out.append(keep)
    return out


def game(g, h, r, s, rounds=4):
    # First placement leaves one fixed pebble. The other name can then
    # move either way. Forgetting either name must leave a viable match.
    rel = [{y for y in range(len(h)) if (x == r) == (y == s)}
           for x in range(len(g))]
    for _ in range(rounds-1):
        a = forward(g, h, rel)
        b = forward(h, g, transpose(rel, len(h)))
        rel = [x & y for x, y in zip(a, transpose(b, len(h)))]
    return all(rel) and all(transpose(rel, len(h)))


def cycles(parts, tails, padding=0, isolates=0):
    m = sum(parts)
    edges = []
    start = 0
    for size in parts:
        edges += [(start+i, start+(i+1) % size) for i in range(size)]
        start += size
    for j in range(tails):
        edges += [(i+j*m, i+(j+1)*m) for i in range(m)]
    n = m*(1+tails)
    if padding:
        edges += [(n+i, n+(i+1) % padding) for i in range(padding)]
    return graph(n+padding+isolates, edges)


def triple(split):
    # Three paths between poles in each copy. Switch the last incidence
    # on just one of the three paths across the first two copies.
    edges = []
    for j in range(3):
        b = 8*j
        for i in range(3):
            dest = 8*(1-j)+7 if split and i == 2 and j < 2 else b+7
            edges.extend([(b, b+i+1), (b+i+1, b+i+4), (b+i+4, dest)])
    return graph(24, edges)


def strip(m, groups, twist=(0, 1, 2), defect=False):
    # Each group contains an ordered list of sites. A path keeps the same
    # two ends even when the middle is cut out into a separate circuit.
    edges = [(4*i, 4*i+1+j) for i in range(m) for j in range(3)]
    for sites, close in groups:
        for a, b in zip(sites, sites[1:]):
            edges += [(4*a+1+j, 4*b+1+j) for j in range(3)]
        if close:
            edges += [(4*sites[-1]+1+j, 4*sites[0]+1+twist[j]) for j in range(3)]
    end = 4*m
    if defect:
        # A bridge from the path end to a diamond. One additional isolate.
        edges += [(1, end), (end, end+1), (end, end+2), (end+1, end+2),
                  (end+1, end+3), (end+2, end+3)]
        end += 5
    return graph(end, edges)


def check(g, h, agree):
    assert list(map(len, g)) == list(map(len, h))
    results = [game(g, h, i, i) for i in range(len(g))]
    assert all(results) == agree
    if not agree:
        assert not results[0]
    return len(g), results.count(False)


def main():
    # Keep the first two tests at 23 and 24 live vertices respectively.
    # Each graph has the same degrees at the same labels as its comparison.
    bad = []
    for tails, pad in ((0, 11), (1, 0)):
        g = cycles([6, 6], tails, pad)
        h = cycles([12], tails, pad)
        assert game(g, h, 0, 0, 3)
        bad.append(check(g, h, False))
    g, h = triple(False), triple(True)
    assert game(g, h, 0, 0, 3)
    bad.append(check(g, h, False))
    print("omitted protections (order, differing marks)", bad)

    good = []
    # Longer tails leave a partial contact with a spare incidence.
    for cap in range(5):
        good.append(check(cycles([12], 2, isolates=cap),
                          cycles([6, 6], 2, isolates=cap), True))
    for m in (14, 15, 17):
        for perm in permutations(range(3)):
            old = strip(m, [(list(range(m)), True)], perm)
            new = strip(m, [(list(range(7)), True), (list(range(7, m)), True)])
            good.append(check(old, new, True))
    for length in (7, 8, 9):
        m = 14+length
        ends = list(range(7)) + list(range(m-7, m))
        middle = list(range(7, m-7))
        old = strip(m, [(list(range(m)), False)], defect=True)
        new = strip(m, [(ends, False), (middle, True)], defect=True)
        good.append(check(old, new, True))
    print("agreeing pairs, same-label mark comparisons", len(good), sum(n for n, _ in good))

    # A marked isolate with just one other isolate differs from one with two.
    a = cycles([23], 0, isolates=2)
    b = cycles([23], 0, isolates=3)
    c = cycles([23], 0, isolates=4)
    assert not game(a, b, 23, 23)
    assert game(b, c, 23, 23)
    print("isolate comparisons at 2/3 and 3/4 passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
