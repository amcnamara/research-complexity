"""Frozen test for lift2-dec27/l2-check. Integers encode sets of rows or columns."""

from collections import Counter
from functools import reduce
from operator import xor


def table(k, ip):
    """Bits in a column encode all of Bob's private pairs, low bit first."""
    nr, nc = (4 if ip else 2) ** k, 4**k
    cells = [sum(1 << y for y in range(nc) if y >> i & 1) for i in range(2 * k)]
    rows = []
    for x in range(nr):
        if ip:
            rows.append([reduce(xor, (cells[j] for j in (2*i, 2*i+1) if x >> j & 1), 0)
                         for i in range(k)])
        else:
            rows.append([cells[2*i + (x >> i & 1)] for i in range(k)])
    for a in range(2**k):
        chosen = [2*i + (a >> i & 1) for i in range(k)]
        x = sum(1 << j for j in chosen) if ip else a
        assert rows[x] == [cells[j] for j in chosen]
    return rows, (1 << nc) - 1


def members(bits):
    while bits:
        b = bits & -bits
        yield b.bit_length() - 1
        bits ^= b


def check_area(k, ip):
    rows, full = table(k, ip)
    odd = [reduce(xor, r) for r in rows]
    maxima = []
    for color in (0, 1):
        masks = odd if color else [full ^ o for o in odd]
        maximum = 0
        for a in range(1, 1 << len(rows)):
            b = full
            for x in members(a):
                b &= masks[x]
            maximum = max(maximum, a.bit_count() * b.bit_count())
        assert maximum == 2 ** (2*k - (color if ip else 1))
        maxima.append(maximum)
    return tuple(maxima)


def check_dag(ip):
    # Path 0--1--2--3--4--5. Only the bipartition cuts more than four edges.
    m = 5
    rows, full = table(m, ip)
    all_rows = (1 << len(rows)) - 1
    stars = [[i for i in range(m) if v in (i, i+1)] for v in range(m+1)]
    charge = (0, 1, 1, 0, 1, 0)
    defect = [[reduce(xor, (r[i] for i in star), full if c else 0)
               for c, star in zip(charge, stars)] for r in rows]
    odd = [reduce(xor, r) for r in rows]
    ref = sum(1 << (2*i) for i in range(m)) if ip else 0
    nodes, sinks, uses = [], {}, Counter()

    def node(a, b, children=(), answer=None):
        assert a and b
        if children:
            j, k = children
            assert j != k
            c, d = nodes[j]
            e, f = nodes[k]
            # Check the cover on each of the four row regions.
            assert not a & ~(c | e)
            assert not (a & c & ~e and b & ~d)
            assert not (a & e & ~c and b & ~f)
            assert not (a & c & e and b & ~(d | f))
            uses.update(children)
        else:
            assert all(not b & ~defect[x][answer] for x in members(a))
        # Both cut values actually occur somewhere inside this rectangle.
        assert any(b & odd[x] for x in members(a))
        assert any(b & ~odd[x] for x in members(a))
        nodes.append((a, b))
        return len(nodes) - 1

    def sink(side, x, v):
        mask = sum((3 << (2*i)) if ip else (1 << i) for i in stars[v])
        key = side, v, x & mask
        if key not in sinks:
            a = sum(1 << y for y in range(len(rows)) if not (x ^ y) & mask)
            sinks[key] = node(a, defect[x][v], answer=v)
        return sinks[key]

    def merge(items, axis):
        j, *rest = items
        for k in rest:
            a, b = nodes[j]
            c, d = nodes[k]
            assert (a == c) if axis == 'columns' else (b == d)
            j = node(a | c, b | d, (j, k))
        return j

    branches = []
    for x, bad in enumerate(defect):
        pairs = []
        for p, bp in enumerate(bad):
            for q, bq in enumerate(defect[ref]):
                if bp & bq:
                    children = sink(0, x, p), sink(1, ref, q)
                    pairs.append(node((1 << x) | (1 << ref), bp & bq, children))
        j = merge(pairs, 'columns')
        assert nodes[j][1] == full
        branches.append(j)
    root = merge(branches, 'rows')
    assert nodes[root] == (all_rows, full)
    assert len(uses) == len(nodes) - 1 and max(uses.values()) > 1
    return len(rows) * full.bit_count(), len(nodes), len(sinks)


if __name__ == '__main__':
    for name, ip in [('Index', False), ('IP', True)]:
        print(name, 'max areas at k=1,2:', [check_area(k, ip) for k in (1, 2)])
        print(name, 'pairs, nodes, sinks:', check_dag(ip))
