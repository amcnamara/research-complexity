"""Exhaustive checks of (5)-(6) and promise-based gate merging, standard library."""

from collections import Counter
from functools import reduce
from itertools import combinations, permutations
from math import factorial


def join(left, right):
    return (1, *sorted((left, right)))


def tree(edges):
    """Encode unordered OR trees by tagging leaves 0 and internal nodes 1."""
    blocks = []
    while edges:
        count = 1 << (len(edges).bit_length() - 1)
        level = [(0, *sorted(e)) for e in edges[:count]]
        edges = edges[count:]
        while len(level) > 1:
            level = [join(*level[i:i+2]) for i in range(0, len(level), 2)]
        blocks.append(level[0])
    return reduce(join, blocks)


def copy_count():
    checks = 0
    for v in range(2, 8):
        for m in range(2, v+1):
            def code(p):
                if m % 2:
                    return tree([(p[0], p[i]) for i in range(1, m)])
                return tree([(p[i], p[i+1]) for i in range(0, m, 2)])
            orbit = Counter(code(p) for p in permutations(range(v)))
            exp = sum(m // (1 << j) for j in range(1, m.bit_length()))
            assert set(orbit.values()) == {factorial(v-m) * 2**exp}
            assert len(orbit) == factorial(v) // factorial(v-m) // 2**exp
            checks += 1
    print("exact binary copy minima:", checks, "instances")


def check_union():
    """For every gate type and translate identify functions on a promise.
    Compare to evaluating the union of all translated decompositions.
    Include a noninvariant output to test equal orbit weights in the mean.
    """
    v = 6
    group = list(permutations(range(v)))
    pairs = list(combinations(range(v), 2))
    pos = {e: i for i, e in enumerate(pairs)}
    def perm(edge, p):
        return pos[tuple(sorted(p[i] for i in edge))]
    def cycle(seq):
        return list(zip(seq, seq[1:] + seq[:1]))
    a = cycle(list(range(v)))
    b = cycle([0, 1, 2]) + cycle([3, 4, 5])
    def graphs(edges):
        return [sum(1 << perm(e, p) for e in edges) for p in group]
    x, y = graphs(a), graphs(b)
    omega = sorted(set(x + y))
    assert len(omega) == 70
    # Truth tables are packed into integers with one bit per promised graph.
    table = {i: sum(((g >> i) & 1) << j for j, g in enumerate(omega))
             for i in range(len(pairs))}
    types = [[perm(edge, p) for p in group] for edge in pairs]
    sizes = []
    merged = 0

    def gate(children, op):
        nonlocal merged
        copies = {}
        output = []
        for wires in zip(*(types[i] for i in children)):
            truth = reduce(op, (table[j] for j in wires))
            if truth not in copies:
                copies[truth] = (len(table), set())
                table[len(table)] = truth
            node, preds = copies[truth]
            preds.update(wires)
            output.append(node)
        for truth, (_, preds) in copies.items():
            assert reduce(op, (table[j] for j in preds)) == truth
            merged += len(preds) > len(children)
        freq = Counter(output)
        assert len(set(freq.values())) == 1
        idx = len(types)
        types.append(output)
        sizes.append(len(freq))
        return idx

    triangles = [gate([pos[e] for e in combinations(t, 2)], int.__and__)
                 for t in combinations(range(v), 3)]
    # Binary sequential OR has a fixed root but intermediate orbits vary.
    root = reduce(lambda i, j: gate([i, j], int.__or__), triangles)
    assert sizes[-1] == 1 and merged > 0
    tri = table[types[root][0]]
    assert all(((tri >> j) & 1) == (g in y) for j, g in enumerate(omega))
    test = gate([root, 0], int.__or__)
    counts = Counter(table[i] for i in types[test])
    for j in range(len(omega)):
        direct = sum(c * ((t >> j) & 1) for t, c in counts.items())
        compressed = sum((t >> j) & 1 for t in counts)
        assert direct * len(counts) == compressed * len(group)
    print("promise graphs:", len(omega), "merged fan-ins widened:", merged,
          "maximum restricted gate orbit:", max(sizes), "readout orbit:", sizes[-1])


if __name__ == "__main__":
    copy_count()
    check_union()
