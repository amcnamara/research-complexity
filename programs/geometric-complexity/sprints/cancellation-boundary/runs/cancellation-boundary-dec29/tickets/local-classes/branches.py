"""Fixed finite witnesses for branches.md. No general matching routines."""

from collections import Counter
from itertools import combinations, product
from math import prod
from random import Random


def block(length):
    # Edge order is first connector, then six edges and a new connector per slot.
    edges = [(0, 1)]
    for i in range(length):
        left = 6*i+1
        right = left+5
        for v in (left+1, left+3):
            edges.extend(((left, v), (v, v+1), (v+1, right)))
        edges.append((right, right+1))
    return edges


def read(selected, word):
    bits = [selected]
    for choice in word:
        for branch in (0, 1):
            active = int(not selected and choice == branch)
            bits.extend((active, 1-active, active))
        bits.append(selected)
    return tuple(bits)


def table(length):
    graph = block(length)
    assert len(graph) == 7*length+1
    wanted = {read(b, w) for b in (0, 1) for w in product((0, 1), repeat=length)}
    seen = set()
    for x in product((0, 1), repeat=len(graph)):
        count = [0]*(6*length+2)
        for (a, b), used in zip(graph, x):
            count[a] += used
            count[b] += used
        if all(c == 1 for c in count[1:-1]):
            assert count[0] == count[-1] == x[0]
            seen.add(x)
    assert seen == wanted
    for w in product((0, 1), repeat=length):
        disabled = [1+7*i+3*(1-c) for i, c in enumerate(w)]
        assert {x for x in seen if not any(x[a] for a in disabled)} == {
            read(0, w), read(1, w)}
    print("block", length, "edge subsets", 2**len(graph), "valid", len(seen))


def expand(vertex_count, graph, length):
    out = []
    for u, v in graph:
        renaming = [u, *range(vertex_count, vertex_count+6*length), v]
        vertex_count += 6*length
        out.extend((renaming[a], renaming[b]) for a, b in block(length))
    assert len(out) == (7*length+1)*len(graph)
    assert len(set(frozenset(q) for q in out)) == len(out)
    assert max(Counter(v for edge in out for v in edge).values()) <= 3
    # Check a bipartition without assuming that the internal numbering
    # agrees with the parts. These fixed test graphs are connected.
    part = {0: 0}
    while len(part) < vertex_count:
        old = len(part)
        for a, b in out:
            if a in part:
                part[b] = 1-part[a]
            elif b in part:
                part[a] = 1-part[b]
        assert len(part) > old
    assert all(part[u] != part[v] for u, v in out)
    assert sum(part.values()) == vertex_count//2
    return vertex_count, out


def lift(x, w):
    return tuple(bit for b in x for bit in read(b, w))


def dot(x, scores):
    return sum(a*b for a, b in zip(x, scores, strict=True))


def compare(length):
    # All eight old points in the second test arise from one unrestricted
    # expansion of the square. Subsequent layers are restricted by a mask.
    square = [(0, 2), (0, 3), (1, 2), (1, 3)]
    points = [(1, 0, 0, 1), (0, 1, 1, 0)]
    n, graph = expand(4, square, 1)
    old = {tuple(y for t in choices for y in t)
           for x in points for choices in product(*({read(b, (0,)), read(b, (1,))} for b in x))}
    assert len(old) == 8
    new_n, new_graph = expand(n, graph, length)
    rng = Random(429)
    probes = [(0,)*len(graph)] + [tuple(rng.randrange(-1, 2) for _ in graph) for _ in range(24)]
    words = list(product((0, 1), repeat=length))
    width = 7*length+1
    different = {}
    for w in words:
        images = {x: lift(x, w) for x in old}
        for x, row in images.items():
            assert row[::width] == x
            vertices = [v for e, used in zip(new_graph, row) if used for v in e]
            assert sorted(vertices) == list(range(new_n))
        for x, y in combinations(old, 2):
            a, b = images[x], images[y]
            signature = tuple(i for i, (u, v) in enumerate(zip(a, b)) if u != v)
            assert different.setdefault(signature, w) == w
            e = next(i for i, v in enumerate(x) if y[i] != v)
            for j, c in enumerate(w):
                offset = e*width+7*j+1
                assert a[offset+3*c]-b[offset+3*c] == y[e]-x[e]
                assert a[offset+3*(1-c)] == b[offset+3*(1-c)] == 0
        for s in probes:
            before = {x: dot(x, s) for x in old}
            after = {x: dot(y[::width], s) for x, y in images.items()}
            assert before == after
    print("second level", length, new_n, len(new_graph), len(words), "words",
          len(different), "displacement supports", len(probes), "scores")


def ties():
    # Evaluate only the two-slot local table. Check the complete optimum
    # fiber from the independent slot ties at all signs of three score types.
    rows = {read(0, w) for w in product((0, 1), repeat=2)}
    cases = 0
    for costs in product((-1, 0, 1), repeat=4):
        for middle in product((-1, 1), repeat=4):
            scores = [0]
            gains = []
            for j in range(2):
                pair = []
                for c in (0, 1):
                    i = 2*j+c
                    scores.extend((costs[i], middle[i], 1))
                    pair.append(costs[i]+1-middle[i])
                scores.append(0)
                gains.append(pair)
            best = sum(middle)+sum(max(p) for p in gains)
            winners = {q for q in rows if dot(q, scores) == best}
            assert max(dot(q, scores) for q in rows) == best
            assert len(winners) == prod(p.count(max(p)) for p in gains)
            assert winners == {read(0, w) for w in product((0, 1), repeat=2)
                               if all(gains[j][c] == max(gains[j]) for j, c in enumerate(w))}
            cases += 1
    print("two-slot complete tie tests", cases)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    table(1)
    table(2)
    ties()
    for size in (1, 2, 3, 5):
        compare(size)
