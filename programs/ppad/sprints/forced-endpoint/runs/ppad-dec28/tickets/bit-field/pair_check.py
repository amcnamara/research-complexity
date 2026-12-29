"""Additional checks for the product prefix, with independent signed pairing."""
from itertools import product
from math import prod
from check import V, T, U, columns, tables, graph


def pair_tables(n, k, data, padded, mixed):
    """Replace only the first k difference tables by gated pair products."""
    names, spec = tables(n, k, data, padded, mixed)
    for i in range(1, k+1):
        coord = (i+1, V)
        slot = names.index(coord)
        wires, old = spec[slot]
        values = []
        for pattern in range(len(old)):
            row = {names[w]: (pattern >> j) & 1 for j, w in enumerate(wires)}
            values.append(row[coord] if row.get('g') else
                          row[i, T] & row[i, U] & data[2*i-1])
        spec[slot] = wires, tuple(values)
    return names, spec


def graph_cases(n, k, padded, mixed):
    records = []
    count = 0
    for j, data in enumerate(product((0, 1), repeat=2*n)):
        names, spec = pair_tables(n, k, data, padded, mixed)
        if j == 0:
            wires = [w for w, _ in spec]
            c = columns(len(names))
        assert wires == [w for w, _ in spec]
        records.append((data, tuple(b for _, t in spec for b in t)))
        if n <= 2 or j in (0, 22, 26, 37, 63):
            # The path checker expects v = x XOR y. For the product rows
            # give it x, x XOR (x AND y), leaving all actual tables unchanged.
            expect = list(data)
            for i in range(k):
                x, y = data[2*i:2*i+2]
                expect[2*i+1] = x ^ (x & y)
            graph(n, k, expect, padded, mixed, names, spec, c)
            count += 1
    bits = set(zip(*(d for d, _ in records)))
    cells = set(zip(*(t for _, t in records)))
    assert bits <= cells
    allowed = bits | {tuple(1-x for x in b) for b in bits}
    assert all(b in allowed or len(set(b)) == 1 for b in cells)
    return count, count << len(names)


def rank(rows, p):
    """Elementary row reduction for small answer tables over F_2 and F_3."""
    basis = {}
    for row in rows:
        row = list(row)
        for j in range(len(row)):
            if row[j] == 0:
                continue
            if j not in basis:
                inv = pow(row[j], -1, p)
                basis[j] = [(x * inv) % p for x in row]
                break
            row = [(a - row[j]*b) % p for a, b in zip(row, basis[j])]
    return len(basis)


def matrix_check(n, k):
    r = n-k
    rows = []
    signed = 0
    masks = [(i, (-2)**(i.bit_count()-1)) for i in range(1, 1 << k)]
    copies = 1 << r
    assert len(masks) * copies == ((1 << k)-1) * copies
    assert sum(abs(w) for _, w in masks) * copies == ((3**k-1)//2)*copies
    if not r:
        assert sum(2*i.bit_count() for i, _ in masks) == 2*k * 2**(k-1)
        assert sum(2*i.bit_count()*abs(w) for i, w in masks) == 2*k * 3**(k-1)
    for x in range(1 << n):
        row = []
        for y in range(1 << n):
            bits = x & y & ((1 << k)-1)
            good = ((x ^ y) >> k) == copies-1
            f = (bits.bit_count() % 2) * good
            assert f == good * sum(w for i, w in masks if i & bits == i)
            row.append(f)
            signed += f * prod((Y if i < k else D)[(x >> i) & 1][(y >> i) & 1]
                               for i in range(n))
        rows.append(row)
    assert signed == (1-3**k)//2 * copies
    assert rank(rows, 2) == k * copies
    assert rank(rows, 3) == len(masks) * copies


Y = ((0, 1), (1, -1))
D = ((-1, 1), (1, -1))

if __name__ == '__main__':
    assert __debug__
    for weights in (Y, D):
        for a, b in product(range(4), repeat=2):
            assert abs(sum(weights[x][y] for x, y in product(range(2), repeat=2)
                           if a >> x & 1 and b >> y & 1)) <= 1
    for n in range(1, 7):
        for k in range(1, n+1):
            matrix_check(n, k)
    print("All rank, pairing and expansion checks passed through n=6")
    count = positions = 0
    for n in range(1, 4):
        for k in range(1, n+1):
            for pad, mix in ((False, False), (True, False), (True, True)):
                graphs, vertices = graph_cases(n, k, pad, mix)
                count += graphs
                positions += vertices
    print(f"{count} graphs, {positions} vertices checked")
