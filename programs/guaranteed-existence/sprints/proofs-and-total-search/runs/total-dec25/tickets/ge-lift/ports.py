"""Check the directed and undirected prefix wiring. No search or path following."""

from itertools import combinations, product


def wire(a, b):
    """Wires run from the right to the left. Each endpoint is a distinct port."""
    degree = (b, a)
    roots = [("root", j) for j in range(b - a)]
    # (local group, port number). Right group i receives on port 0.
    # Left groups reverse all the right directions.
    wires = []
    for left, right in product(range(a), range(b)):
        wires.append(((1, right, left, 1), (0, left, right, 1)))
    for side in (0, 1):
        d = degree[side]
        for v in range(degree[1 - side]):
            for i in range(d):
                source = (side, v, i + 1, 2 if i + 1 < d else 0)
                target = (side, v, i, 0)
                wires.append((source, target) if side else (target, source))
    fixed = [((0, j, b, 1), (1, j, a, 1)) for j in range(a)]
    fixed += [(root, (1, j + a, a, 1)) for j, root in enumerate(roots)]
    assert len(wires) == 3 * a * b
    return roots, fixed, wires


def clauses(d, i, word):
    cur = word[0]
    if i == d:
        assert word[1] == 1
        return [not cur]
    x = word[1]
    if i == 0:
        return [x and not cur, cur and not x]
    last = word[2]
    return [last and not cur, x and not cur, cur and not last and not x, last and x]


def patch(d, i, side, word):
    # All ports above the wire range carry fixed labels, two per clause.
    bad = clauses(d, i, word)
    count = len(word)
    vertices = list(range(count + 2 * len(bad)))
    active = [j for j, value in enumerate(word) if value]
    start = [j for j in active if (j == 0) == (bool(side) != (i == d))]
    end = [j for j in active if j not in start]
    gap = len(start) - len(end)
    assert abs(gap) <= 2 and bool(gap) == any(bad)
    if gap:
        label = next(j for j, violation in enumerate(bad) if violation)
        extra = [count + 2 * label + j for j in range(abs(gap))]
        (end if gap > 0 else start).extend(extra)
    assert len(start) == len(end)
    if not start:
        arcs = list(zip(vertices, vertices[1:] + vertices[:1]))
    else:
        unused = [v for v in vertices if v not in start + end]
        path = [start[0], *unused, end[0]]
        arcs = list(zip(path, path[1:])) + list(zip(start[1:], end[1:]))
    for v in vertices:
        ext_in = v in active and v in start
        ext_out = v in active and v in end
        incoming = sum(y == v for _, y in arcs) + ext_in
        outgoing = sum(x == v for x, _ in arcs) + ext_out
        assert incoming <= 1 and outgoing <= 1
        assert (incoming, outgoing) != (0, 0)
        if not (incoming and outgoing):
            assert v >= count and bad[(v - count) // 2]
    return vertices, arcs, bad


def graph(a, b, bits):
    roots, fixed, wires = wire(a, b)
    live = fixed + [edge for edge, bit in zip(wires, bits, strict=True) if bit]
    values = {v: int(edge in live) for edge in wires + fixed for v in edge}
    assert len(values) == 2 * len(wires + fixed)
    vertices = set(roots)
    allowed = set()
    for side, length, d in [(0, a, b), (1, b, a)]:
        for v, i in product(range(length), range(d + 1)):
            key = (side, v, i)
            count = 2 if i in (0, d) else 3
            word = [values[key + (j,)] for j in range(count)]
            local, arcs, bad = patch(d, i, side, word)
            vertices.update(key + (x,) for x in local)
            allowed.update(
                key + (x,) for x in local if x >= count and bad[(x - count) // 2]
            )
            live.extend((key + (x,), key + (y,)) for x, y in arcs)
    succ, pred = dict(live), {y: x for x, y in live}
    assert len(succ) == len(pred) == len(live)
    # Missing pointers point to their own endpoint.
    actual = {
        (v, succ.get(v, v))
        for v in vertices
        if pred.get(succ.get(v, v), succ.get(v, v)) == v
    }
    assert actual == set(live)
    for root in roots:
        assert root in succ and root not in pred
    assert vertices - succ.keys() <= allowed
    assert vertices - pred.keys() <= allowed | set(roots)
    live.extend(zip(roots[1::2], roots[2::2], strict=True))
    assert len({frozenset(edge) for edge in live}) == len(live)
    neighbours = {v: set() for v in vertices}
    for x, y in live:
        assert x != y
        neighbours[x].add(y)
        neighbours[y].add(x)
    assert len(neighbours[roots[0]]) == 1
    for v, adj in neighbours.items():
        assert 1 <= len(adj) <= 2
        if len(adj) != 2 and v != roots[0]:
            assert v in allowed
    return len(vertices)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for side in range(2):
        for i in range(3):
            for word in product((0, 1), repeat=(3 if i == 1 else 2)):
                if i != 2 or word[1]:
                    patch(2, i, side, word)
    print("28 local cases passed")
    # Toy graph with surplus three. This is only a wiring check.
    for bits in product((0, 1), repeat=12):
        graph(1, 4, bits)
    print("K(1,4) all 4096 assignments passed")
    # Actual p=3 family. Test Hamming distances 0,1,2 from both constant words.
    cases = 0
    for weight in range(3):
        for selected in combinations(range(30), weight):
            for flip in (False, True):
                bits = [(i in selected) != flip for i in range(30)]
                count = graph(2, 5, bits)
                cases += 1
    print("K(2,5) structured assignments and vertices", cases, count)
