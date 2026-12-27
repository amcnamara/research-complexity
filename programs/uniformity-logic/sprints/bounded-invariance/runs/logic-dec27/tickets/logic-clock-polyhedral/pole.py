"""Finite certificate for a cubic plane three-terminal replacement."""
from itertools import combinations

# Expand u into the triangle (u, a, a+1) with a the next unused index.
# The three entries of the row specify their old neighbors in order.
TRACE = [
    (1, [-2, 2, 0]), (0, [-1, 4, 2]), (0, [6, 5, -1]),
    (8, [0, 7, -1]), (0, [7, 8, 6]), (6, [2, 5, 12]),
    (1, [-2, 3, 4]), (16, [15, 4, 1]), (8, [11, 10, 9]),
    (2, [3, -3, 6]),
]
PORT = (10, 1, 21)
GOOD = (0, 4, 5, 6, 8, 11, 12, 13, 14, 16, 17, 20)


def pole():
    # Negative neighbors are the three incidences to the deleted apex.
    g = [{1, 2, -1}, {0, 2, -2}, {0, 1, -3}]
    for u, old in TRACE:
        assert set(old) == g[u]
        tri = [u, len(g), len(g)+1]
        g.extend([set(), set()])
        for v, y in zip(tri, old):
            g[v] = (set(tri)-{v}) | {y}
            if y >= 0:
                g[y].remove(u)
                g[y].add(v)
    for i, x in enumerate(PORT):
        g[x].remove(-1-i)
    assert len(g) == 23
    for x, ns in enumerate(g):
        assert len(ns) == 3-(x in PORT) and x not in ns
        assert all(y >= 0 and x in g[y] for y in ns)
    return g


P = pole()


def layers(g, x):
    seen, layer = set(), {x}
    while layer:
        yield len(layer)
        seen.update(layer)
        layer = set.union(*(g[u] for u in layer)) - seen


def refine(seed):
    """Compute a fixed sequence of neighbor-set tests on model positions.
    The last block also contains an implicit exterior token, even when empty.
    """
    cells = [{seed}, set(range(23))-{seed}]
    stop = set(PORT)-{seed}
    instructions = []
    while len(cells) < 24:
        use = [a for a in cells[:-1] if not (a & stop)]
        nbr = [set.union(*(P[x] for x in a)) for a in use]
        signatures = [tuple(i for i, ns in enumerate(nbr) if x in ns)
                      for x in range(23)]
        new = []
        for block in cells:
            parts = {}
            for x in block:
                parts.setdefault(signatures[x], set()).add(x)
            if block is cells[-1]:
                rest = parts.pop((), set())
            new.extend(parts.values())
        new.append(rest)
        if len(new) == len(cells):
            return None
        instructions.append(([min(a) for a in use], signatures))
        cells = new
    assert not cells[-1] and all(len(a) == 1 for a in cells[:-1])
    return instructions


def designate(g, seed, point, previous=None):
    """Run the actual unary operations. None represents a failed check."""
    assert (previous is not None) == (seed in PORT)
    sets = [{point} if i == seed else set(range(len(g)))-{point} for i in range(23)]
    for use, signatures in TRACE_BY_SEED[seed]:
        nbr = [set().union(*(g[x] for x in sets[i])) for i in use]
        if previous is not None:
            for row in nbr:
                row.discard(previous)
        new = []
        for row, sig in zip(sets, signatures):
            out = row.copy()
            for i, test in enumerate(nbr):
                if i in sig:
                    out &= test
                else:
                    out -= test
            new.append(out)
        sets = new
    if not all(len(a) == 1 for a in sets):
        return None
    ids = tuple(next(iter(a)) for a in sets)
    if len(set(ids)) != 23:
        return None
    exterior = []
    for u, x in enumerate(ids):
        inside = {ids[y] for y in P[u]}
        if g[x] & set(ids) != inside:
            return None
        extra = g[x]-inside
        if len(extra) != int(u in PORT):
            return None
        exterior.extend(extra)
    if len(set(exterior)) != 3:
        return None
    if previous is not None and previous not in g[point]-set(ids):
        return None
    return ids


TRACE_BY_SEED = {s: refine(s) for s in PORT+GOOD}


def connected_after(g, omit):
    start = next(i for i in range(len(g)) if i not in omit)
    seen, stack = {start}, [start]
    while stack:
        for y in g[stack.pop()]:
            if y not in omit and y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen)+len(omit) == len(g)


def deletions(g):
    assert all(len(row) == 3 and i not in row and all(i in g[j] for j in row)
               for i, row in enumerate(g))
    count = 0
    for k in range(3):
        for omit in combinations(range(len(g)), k):
            assert connected_after(g, set(omit)), omit
            count += 1
    return count


if __name__ == "__main__":
    profiles = [tuple(layers(P, t)) for t in PORT]
    assert len(set(profiles)) == 3
    print("terminal profiles", profiles)
    assert all(TRACE_BY_SEED.values())
    print("seed and rounds", [(s, len(row)) for s, row in TRACE_BY_SEED.items()])
    augmented = [row.copy() for row in P]+[set(PORT)]
    for x in PORT:
        augmented[x].add(23)
    print("apex restored, deletion checks", deletions(augmented))
