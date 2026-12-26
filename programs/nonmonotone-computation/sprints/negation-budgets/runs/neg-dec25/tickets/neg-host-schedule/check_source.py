"""Truth-table, wire-order and schedule tests for the structural compiler."""
from itertools import product
from unittest.mock import patch

import source
from source import Shape, compiled, count, gates, graph, schedule, tree_cost


def even(pairs, edges, mask):
    # Independent component calculation for the small truth tables.
    labels = list(range(2 * pairs))
    for j, (a, b) in enumerate(edges):
        if mask & (1 << j):
            x, y = labels[a], labels[pairs + b]
            labels = [x if t == y else t for t in labels]
    return all(labels.count(v) % 2 == 0 for v in set(labels))


def inputs(n):
    return [sum(((x >> j) & 1) << x for x in range(1 << n)) for j in range(n)]


def simulate(n, stream):
    values = inputs(n)
    one = (1 << (1 << n)) - 1
    neg = []
    for gate in stream:
        op, *wires = gate
        assert all(0 <= i < len(values) for i in wires)
        if op in ("zero", "one"):
            assert not wires
            out = 0 if op == "zero" else one
        elif op == "not":
            i, = wires
            neg.append(values[i])
            out = one ^ values[i]
        else:
            i, j = wires
            assert op in ("and", "or")
            out = values[i] & values[j] if op == "and" else values[i] | values[j]
        values.append(out)
    return values, neg


def check(shape):
    n, m, width = shape.n, shape.m, shape.width
    edges = list(source.core_edges(shape.e, shape.copies))
    assert len(edges) == m
    values, neg = simulate(n, compiled(shape))
    assert len(values) - n == count(shape)
    assert len(neg) == shape.bits
    step = tree_cost(m, shape.vertices, width)
    for x in range(1 << n):
        w = (x & ((1 << m) - 1)).bit_count()
        f = even(shape.vertices // 2, edges, x)
        for j in range(shape.bands):
            root = n + 2 + (j + 1) * step - 1
            got = (values[root] >> x) & 1
            assert got == (w >= (j + 1) * width or (w >= j * width and f))
        # High to low comparison bits before complementing.
        address = sum(((bit >> x) & 1) << j for j, bit in enumerate(reversed(neg)))
        assert address == w // width
        want = f and (x >> m == (1 << (n - m)) - 1)
        assert (values[-1] >> x) & 1 == want
    return 1 << n, count(shape)


def tiny():
    tables, gates_checked = 0, 0
    for n in range(1, 10):
        values, neg = simulate(n, gates(n))
        assert not neg and len(values) == 2 * n - 1
        assert values[-1] == (1 << ((1 << n) - 1))
        assert list(graph(n)) == [(i, i) for i in range(n)]
    # The real small palette gives single pairs. Also inject nontrivial small
    # graphs into the same compiler to exercise odd components and cycles.
    for e, t, d, bits in [(1, 1, 1, 1), (2, 1, 1, 2), (2, 1, 2, 2),
                          (3, 1, 4, 0), (2, 2, 3, 1), (1, 5, 2, 2)]:
        rows, charged = check(Shape(e * t + 2, e, t, d, bits))
        tables += rows
        gates_checked += charged
    for v, edges, width, bits in [
        (2, [(0, 0), (0, 1), (1, 1)], 2, 1),
        (2, list(product(range(2), repeat=2)), 3, 2),
        (3, [(i, (i + j) % 3) for i in range(3) for j in range(2)], 2, 2),
        (3, [(0, 0), (0, 1), (0, 2), (1, 0), (2, 1)], 2, 3),
    ]:
        # Reconstruct the edge iterator at every replay.
        with patch.object(source, "seed_pairs", return_value=v), \
             patch.object(source, "core_edges", lambda _e, _t: iter(edges)):
            rows, charged = check(Shape(len(edges) + 1, len(edges), 1, width, bits))
            tables += rows
            gates_checked += charged
    print(tables, "compiled truth-table rows,", gates_checked, "gates,", 9, "initial lengths")


def full_counts():
    # Count without emitting a large circuit. Include both sides of each
    # power-of-two boundary of floor(log2 N) and its logarithm.
    tested = 0
    for p in range(9, 17):
        for length in (2**p - 1, 2**p, 2**p + 1, 3 * 2**(p - 1)):
            for delta in (-1, 0, 1):
                n = (1 << length) + delta
                spec = schedule(n)
                L = n.bit_length() - 1
                r = L.bit_length() - 1
                if r < 10:
                    assert spec is None
                    continue
                assert spec.bits == 2 * r
                assert spec.bands == 2**(2 * r)
                assert spec.copies == 6 * (2**r - 1) + 1
                m, d = spec.m, spec.width
                assert 1 <= m < spec.bands * d <= n
                bill = count(spec)
                majorant = 2**16 * (m + 1)**(4 + d) * spec.bands**2
                assert bill - (n - m) <= majorant <= 2**L
                assert bill <= 2 * n <= n**2
                tested += 1
    print(tested, "full schedule prices with exact integers")


if __name__ == "__main__":
    tiny()
    full_counts()
