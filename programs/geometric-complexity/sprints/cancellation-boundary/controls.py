"""Small falsification tests for EXPERIMENT.md. Standard library, no file I/O."""
from functools import lru_cache
from itertools import combinations, product
from random import Random


def hosts(n):
    # Grid tree plus short added edges. Check the actual earlier paths.
    grid = [(u, v) for u in range(n) for v in range(n)]
    graph = {p: set() for p in grid}

    def add(a, b, via=()):
        if b in graph[a]:
            return
        if via:
            path = (a, *via, b)
            assert len(path) <= 5
            assert all(y in graph[x] for x, y in zip(path, path[1:]))
        graph[a].add(b)
        graph[b].add(a)

    for u, v in grid:
        if v:
            add((u, v), (u, v-1))
        elif u:
            add((u, v), (u-1, v))
    for v in range(1, n):
        for u in range(1, n):
            add((u, v), (u-1, v), ((u, v-1), (u-1, v-1)))
    cells, edges = {}, set()
    for i in range(n):
        row = [('a', i, j) for j in range(n) if j != i]
        cells['s', i, 0] = tuple(sorted(row[0][1:]))
        for t, a in enumerate(row, 1):
            cells[a] = cells['s', i, t] = tuple(sorted(a[1:]))
            edges.update(combinations((('s', i, t-1), a, ('s', i, t)), 2))
            if t > 1:
                edges.add((row[t-2], a))
            if i < a[-1]:
                edges.add((a, ('a', a[-1], i)))
    for a, cell in cells.items():
        graph[a] = set()
        add(a, cell)
    for a, b in edges:
        start, end = cells[a], cells[b]
        path = [start]
        while path[-1] != end:
            i, j = path[-1]
            if i != end[0]:
                i += 1 if i < end[0] else -1
            else:
                j += 1 if j < end[1] else -1
            path.append((i, j))
        add(a, b, path)
    assert max(map(len, graph.values())) <= 10


def faces(n):
    """Enumerate the equality rows and all reciprocal one-hot rows."""
    edges = list(combinations(range(n), 2))
    others = [[j for j in range(n) if j != i] for i in range(n)]

    def readings(a, matching):
        out = []
        for i, neighbors in enumerate(others):
            row = [a[i, j] for j in neighbors]
            prefixes = [sum(row[:t]) if matching else 0 for t in range(n)]
            out.extend(row + prefixes)
            out.extend(u*v for u, v in zip(row, row[1:]))
            for s, x, t in zip(prefixes, row, prefixes[1:]):
                out.extend((s*x, s*t, x*t))
        out.extend(a[i, j]*a[j, i] for i, j in edges)
        return tuple(out)

    cube = set()
    for x in product(range(2), repeat=n):
        row = readings({(i, j): x[i] for i in range(n) for j in others[i]}, False)
        assert row[-len(edges):] == tuple(x[i]*x[j] for i, j in edges)
        cube.add(row)
    assert len(cube) == 2**n
    vectors, affine = [], set()
    for pairs in combinations(edges, n//2):
        if len(set().union(*pairs)) != n:
            continue
        a = {(i, j): int(tuple(sorted((i, j))) in pairs)
             for i in range(n) for j in others[i]}
        vectors.append((a, readings(a, True)))
    for i in range(n):
        for mask in product(range(2), repeat=n-1):
            affine.add(tuple(sum(a[i, j]*b for j, b in zip(others[i], mask))
                             for a, _ in vectors))
    assert set(zip(*(r for _, r in vectors))) <= affine
    assert len({r for _, r in vectors}) == len(vectors) == {4: 3, 6: 15, 8: 105}[n]
    print("Endpoint faces:", len(cube), "binary vectors and", len(vectors), "matchings")


def options(rows):
    """All partial matchings, with one of two exits on every uncovered row."""
    if not rows:
        yield (), ()
        return
    a, *others = rows
    for exits, pairs in options(others):
        for i in range(2):
            yield ((a, i), *exits), pairs
    for b in others:
        for exits, pairs in options([v for v in others if v != b]):
            yield exits, ((a, b), *pairs)


def compiled(pair, exits, c, coeff):
    # Solve the small weighted matching independently by subset recursion.
    # Dummy completion is implicit once all four real rows are covered.
    edges = [[] for _ in range(4)]
    for (u, v), w in pair.items():
        edges[u].append((v, w))
    base = 0
    for i, (a, b) in enumerate(coeff):
        u, v = 2*i, 2*i+1
        f, g, h, j = (max(0, c[i]+z) for z in (0, a, b, a+b))
        base += f
        delta = j-g-h+f
        left, right = exits[u, i]+g-f, exits[v, i]+h-f
        edges[u].append((v, left+right+delta))
        for row, value in ((u, left), (v, right)):
            edges[row].append((4+i, value))
            edges[row].append((6+2*row+i, value+min(0, delta)))
            edges[row].append((6+2*row+1-i, exits[row, 1-i]))

    @lru_cache(None)
    def best(used):
        if used & 15 == 15:
            return 0
        u = next(row for row in range(4) if not (used >> row & 1))
        return max(w+best(used | (1 << u) | (1 << v))
                   for v, w in edges[u] if not (used >> v & 1))

    return base + best(0)


def two():
    rng = Random(203)
    configs = list(options(list(range(4))))
    # Force the first two exits. For f(u,v)=max(0,u-v), the joint gain is zero.
    forced = {(j, i): (10 if j//2 == i else -10) for j, i in product(range(4), range(2))}
    forbid = {e: -100 for e in combinations(range(4), 2)}
    assert compiled(forbid, forced, (0, 0), ((1, -1), (0, 0))) == 40
    for case in range(256):
        def weight():
            return rng.randint(-7, 7) if case else 0
        pair = {e: weight() for e in combinations(range(4), 2)}
        exits = {e: weight() for e in product(range(4), range(2))}
        c = (weight(), weight())
        coeff = [(weight(), weight()) for _ in range(2)]
        exact = max(sum(pair[e] for e in pairs) + sum(exits[e] for e in chosen)
                    + sum(c[i]*x[i] for i in range(2))
                    + sum(coeff[i][j % 2]*x[i] for j, i in chosen if j//2 == i)
                    for chosen, pairs in configs for x in product(range(2), repeat=2))
        assert compiled(pair, exits, c, coeff) == exact, case
    print("Two interactions: 256 scores checked against all", 4*len(configs), "states each")


def three(m):
    # Enumerate the face after the forbidden choices are set to zero.
    # Six labels test the same incidence construction without padding to 4 | m.
    count = 0
    for edges in combinations(combinations(range(m), 2), 3*m//2):
        if any(sum(i in edge for edge in edges) != 3 for i in range(m)):
            continue
        count += 1
        allowed = set()
        for orientation in product(*edges):
            possible = [i for i in range(m) if orientation.count(i) == 3]
            for size in range(len(possible)+1):
                allowed.update(combinations(possible, size))
        stable = {tuple(i for i in range(m) if x[i]) for x in product(range(2), repeat=m)
                  if not any(x[i] and x[j] for i, j in edges)}
        assert allowed == stable
    assert count == {4: 1, 6: 70}[m]
    print("Three interactions:", count, "labeled cubic graphs of order", m)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for size in (4, 6, 8, 22, 44):
        hosts(size)
    print("Grid routes checked at orders 4, 6, 8, 22 and 44")
    for n in (4, 6, 8):
        faces(n)
    two()
    three(4)
    three(6)
