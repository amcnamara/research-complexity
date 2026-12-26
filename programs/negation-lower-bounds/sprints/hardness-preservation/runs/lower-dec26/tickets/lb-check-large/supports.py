"""Compare minimal positive edge sets with direct Boolean evaluation on small cubes."""

from collections import Counter
from itertools import combinations, product
from operator import and_, not_, or_, xor


def assignments(length):
    return product((0, 1), repeat=length)


def evaluate(m, w, gates, word):
    for y in assignments(w):
        wires = [word >> i & 1 for i in range(m)] + list(y)
        for ins, op in gates:
            wires.append(int(op(*(wires[i] for i in ins))))
        if wires[-1]:
            return True
    return False


def minimal(masks):
    return {x for x in masks if not any((x & y) == y and x != y for y in masks)}


def direct(test, rows, cols):
    m, w, gates = test
    good = {word for word in range(1 << m) if evaluate(m, w, gates, word)}
    return {word << (b*m) for word in minimal(good) for b in range(rows*cols)}


def graph(test, rows, cols, fault=None):
    m, w, gates = test
    # Each option gives a partial assignment plus optional row and column.
    parts = [[({i: bit}, a, None) for a in range(rows) for bit in (0, 1)]
             for i in range(m)]
    for _ in range(m if fault == "columns" else 1):
        parts.append([({}, None, j) for j in range(cols)])
    for i in range(m, m+w):
        parts.append([({i: bit}, None, None) for bit in (0, 1)])
    for out, (ins, op) in enumerate(gates, m+w):
        options = []
        for bits in assignments(len(ins)):
            label = dict(zip(ins, bits, strict=True))
            if all(label[i] == b for i, b in zip(ins, bits, strict=True)):
                label[out] = int(op(*bits))
                options.append((label, None, None))
        parts.append(options)
    parts.append([({m+w+len(gates)-1: 1}, None, None)])

    # An absent edge is forbidden. Mask zero means an unconditional edge.
    edges, indices, flags = {}, [], Counter()
    vertices = []
    for p, part in enumerate(parts):
        indices.append([])
        for values, row, col in part:
            v = len(vertices)
            indices[-1].append(v)
            for u, (i, other, a) in enumerate(vertices):
                if i == p:
                    continue
                if row is not None and a != row and fault != "rows":
                    continue
                if any(values[k] != other[k] for k in values.keys() & other.keys()
                       if not (fault == "witness" and k == m)):
                    continue
                mask = 0
                if col is not None and a is not None and other[i]:
                    if fault != "columns" or p == m+i:
                        mask = 1 << ((a*cols+col)*m+i)
                        flags[mask] += 1
                edges[u, v] = mask
            vertices.append((p, values, row))
    assert flags == Counter(1 << i for i in range(rows*cols*m))
    return indices, edges


def supports(choices, edges):
    masks = set()
    for choice in choices:
        mask = 0
        for pair in combinations(choice, 2):
            if pair not in edges:
                break
            mask |= edges[pair]
        else:
            masks.add(mask)
    return minimal(masks)


def check(test, fault=None):
    parts, edges = graph(test, 2, 2, fault)
    actual = supports(product(*parts), edges)
    expected = direct(test, 2, 2)
    m, w, gates = test
    width = 4 * m
    truth = [evaluate(m, w, gates, word) for word in range(1 << m)]
    for x in range(1 << width):
        accepted = any(x & a == a for a in actual)
        wanted = any(truth[(x >> (b*m)) & ((1 << m)-1)] for b in range(4))
        if accepted != wanted:
            assert fault and accepted
            return x
    assert fault is None and actual == expected
    return 1 << width


def padded():
    # Enumerate actual k-subsets, including filler and isolate choices.
    test = (1, 0, [])
    for v in (12, 13):
        parts, edges = graph(test, 2, 2)
        k = (v+1)//2
        core = sum(map(len, parts))
        for t in range(core, core+k-len(parts)):
            edges.update({(i, t): 0 for i in range(t)})
        assert core+k-len(parts) < v
        assert supports(combinations(range(v), k), edges) == direct(test, 2, 2)


if __name__ == "__main__":
    both = (2, 0, [((0, 1), and_)])
    either = (2, 1, [((0, 2), or_), ((2,), not_), ((1, 4), or_), ((3, 5), and_)])
    cases = [
        (1, 0, []), (1, 0, [((), lambda: 0)]), (1, 0, [((), lambda: 1)]),
        (1, 1, []), (1, 0, [((0, 0), xor)]), both, either,
        (3, 0, [((0, 1), and_), ((3, 3), or_)]),  # Shared gate and ignored bit
        (3, 0, [((0,), not_), ((3, 1), and_), ((0, 4), or_), ((2, 5), and_)]),
    ]
    print("Intact verifiers, joint inputs", len(cases), sum(map(check, cases)))
    padded()
    for test, fault, first in [(both, "rows", 18), (both, "columns", 6),
                               (either, "witness", 0), ((1, 0, [((0,), not_)]), "decreasing", 15)]:
        witness = check(test, fault)
        print(fault, witness)
        assert witness == first
