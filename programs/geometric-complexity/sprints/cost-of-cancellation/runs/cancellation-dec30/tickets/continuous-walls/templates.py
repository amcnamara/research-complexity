"""Small exact tests of compatible comparisons, transfer directions and (14)."""
from itertools import product, permutations


def network(blocks, part):
    arcs = []
    for side in (0, 1):
        for k, block in enumerate(blocks):
            node = (side, k)
            if k:
                arcs.append((node, (side, k-1)))
                arcs.extend((v, (side, k-1)) for v in block if part(v) == side)
            arcs.extend((node, v) for v in block if part(v) != side)
    reach = set(arcs)
    for _ in range(len(arcs)):
        new = {(u, y) for u, v in reach for x, y in arcs if x == v}
        if not new - reach:
            break
        reach |= new
    return {(u, v) for u, v in reach if isinstance(u, int) and isinstance(v, int)}


def templates(blocks, p):
    vertices = tuple(sorted(v for b in blocks for v in b))
    index = {v: k for k, block in enumerate(blocks) for v in block}
    part = lambda v: int(v >= p)
    edges = list(product(vertices[:p], vertices[p:]))
    fixed = {(u, v) for u in vertices for v in vertices
             if part(u) != part(v) and index[u] > index[v]}
    paths = network(blocks, part)
    assert fixed <= paths
    subsets = [set(v for v, bit in zip(vertices, bits) if bit)
               for bits in product((0, 1), repeat=len(vertices))]
    ideals = [s for s in subsets if all(u not in s or v in s for u, v in fixed)]
    assert ideals == [s for s in subsets if all(u not in s or v in s for u, v in paths)]
    weights = {e: 13+i for i, e in enumerate(edges)}
    counts = {}
    tight = set()
    for perm in product(*[list(permutations(b)) for b in blocks]):
        order = sum(perm, ())
        late = {e: max(e, key=order.index) for e in edges}
        degree = tuple(sum(w == v for w in late.values()) for v in vertices)
        assert counts.setdefault(degree, late) == late
        bx = [sum(weights[e] for e in edges if late[e] == v) for v in vertices]
        test = [v**2-2*v for v in vertices]
        test[-1] += sum(bx)-sum(test)
        changed = [test[v]-bx[v]+degree[v] for v in vertices]
        for s in subsets:
            internal = [e for e in edges if set(e) <= s]
            loss = sum(bx[v] for v in s)-sum(weights[e] for e in internal)
            assert loss >= 0
            if loss:
                continue
            assert s in ideals
            tight.add(tuple(sorted(s)))
            assert sum(test[v] for v in s)-sum(weights[e] for e in internal) == (
                sum(changed[v] for v in s)-len(internal))
    assert tight == {tuple(sorted(s)) for s in ideals}
    print("labels, possible ideals, deepest orientations", len(vertices), len(ideals), len(counts))


if __name__ == "__main__":
    templates(((0, 1, 3, 4), (2, 5)), 3)
    templates(((0, 4), (1, 2, 5, 6), (3, 7)), 4)
    templates(((0, 1, 2, 3, 4, 5),), 3)
