"""Small combinatorial checks of level choices and incident edge charges."""
from itertools import combinations, combinations_with_replacement, permutations, product


def depths(vertices, arrows):
    result = {}
    rest = set(vertices)
    while rest:
        roots = {v for v in rest if not any(y == v and x in rest for x, y in arrows)}
        if not roots:
            return None
        for v in roots:
            result[v] = max([0]+[1+result[x] for x, y in arrows if y == v])
        rest -= roots
    return result


def menus():
    # Two slots may use different catalogs even when their targets are joined.
    vertices = range(4)
    arcs = tuple(permutations(vertices, 2))
    acyclic = shortcut = 0
    for flags in product((False, True), repeat=len(arcs)):
        edges = [e for e, yes in zip(arcs, flags) if yes]
        d = depths(vertices, edges)
        if d is None:
            continue
        assert all(1 <= d[y]-d[x] <= 3 for x, y in edges)
        acyclic += 1
        shortcut += any(d[y]-d[x] != 1 for x, y in edges)
    assert acyclic == 543 and shortcut > 0
    print("acyclic arrow sets, requiring skips under longest depth", acyclic, shortcut)

    # Every target gets a disjoint unique pair, plus entries overlapping
    # across catalogs at labels outside the targets.
    catalogs = [[{100*i+2*j, 100*i+2*j+1} for j in range(10)] + [{50, 51+i}]
                for i in range(3)]
    cases = 0
    for triple in product(range(3), repeat=3):
        options = [catalogs[j] for j in triple]
        valid = []
        for idx in product(range(11), repeat=3):
            if len(set().union(*(a[i] for a, i in zip(options, idx)))) == 6:
                valid.append(idx)
        assert len(valid)*8 >= 11**3
        for t in range(1, 4):
            for subset in combinations(range(3), t):
                counts = {}
                for idx in valid:
                    key = tuple(idx[i] for i in subset)
                    counts[key] = counts.get(key, 0)+1
                for key in product(range(11), repeat=t):
                    allowed = len(set().union(*(options[i][j] for i, j in zip(subset, key)))) == 2*t
                    if allowed:
                        assert 2**(3-t)*counts[key] >= 11**(3-t)
                    else:
                        assert key not in counts
                    cases += 1
    print("partly prescribed catalog menus", cases)


def assign(edges, anchor):
    # Every nonempty connected component is charged independently.
    pending = set(range(len(edges)))
    trees = cycles = anchored = 0
    while pending:
        root = edges[min(pending)][0]
        vertices = {root}
        while True:
            sub = {i for i in pending if vertices.intersection(edges[i])}
            new = vertices.union(*(edges[i] for i in sub))
            if new == vertices:
                break
            vertices = new
        pending -= sub
        # Build a spanning tree and leave loops and duplicate edges in extras.
        used = set()
        seen = {root}
        while seen != vertices:
            i = min(j for j in sub if set(edges[j]) & seen and set(edges[j])-seen)
            seen.update(edges[i])
            used.add(i)
        extras = sub-used
        match = {}
        if anchor in vertices:
            anchored += 1
            root = anchor
        elif extras:
            cycles += 1
            j = min(extras)
            root = edges[j][0]
            match[root] = j
        else:
            trees += 1
        seen = {root}
        while seen != vertices:
            i = min(j for j in used if set(edges[j]) & seen and set(edges[j])-seen)
            v, = set(edges[i])-seen
            seen.add(v)
            match[v] = i
        assert len(match) == len(set(match.values()))
        assert all(v in edges[i] for v, i in match.items())
        if anchor in vertices or extras:
            assert vertices-{anchor} == set(match)
        else:
            assert set(match.values()) == sub
    return trees, cycles, anchored


def graphs():
    totals = [0, 0, 0]
    count = 0
    for order in range(1, 5):
        pairs = tuple(combinations_with_replacement(range(order), 2))
        for size in range(1, 6):
            for edges in combinations_with_replacement(pairs, size):
                for anchor in (None, 0):
                    totals = [x+y for x, y in zip(totals, assign(edges, anchor))]
                    count += 1
    print("multigraph cases, tree, cyclic without anchor, anchored", count, *totals)


if __name__ == "__main__":
    menus()
    graphs()
