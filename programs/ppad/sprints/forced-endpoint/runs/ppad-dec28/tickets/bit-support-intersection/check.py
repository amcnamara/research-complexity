"""Synthetic matching labels, physical output records and their F2 degrees."""
from itertools import product

# Table index 2a+b for the two ordered old bits.
AND, OR, COPY = 8, 14, 12


def read(x, record):
    a, b, table = record
    return (table >> (2 * (x >> a & 1) + (x >> b & 1))) & 1


def serialize(records, count):
    width = count.bit_length()
    bits, shift = 0, 0
    for a, b, table in records:
        assert 0 <= a < count and 0 <= b < count and 0 <= table < 16
        bits |= (a | b << width | table << (2 * width)) << shift
        shift += 2 * width + 4
    return bits


def label(h, x, flip):
    """Address fields at the input, one group of h literal bits per row."""
    r, inputs = 1 << h, h + 2
    gates = []

    def gate(a, b, table):
        i = inputs + len(gates)
        assert a < i and b < i
        gates.append((a, b, table))
        return i

    for _ in range(2 * r - inputs):
        gate(0, 1, 0)
    for j in range(r):
        idx = gate(0, 1, 15 if j else 0)
        assert idx == 2 * r + j
    rows = [gate(2 * r + (x >> (h * i) & (r - 1)), 0, COPY) for i in range(r)]
    for i in range(h):
        rows = [gate(gate(a, i, 4), gate(b, i, AND), OR)
                for a, b in zip(rows[::2], rows[1::2])]
    gate(rows[0], h, 7 if flip else AND)
    return gates


def matching(h, x, flip):
    gates = label(h, x, flip)
    r, inputs = 1 << h, h + 2
    weights = [0, 0]
    colours = set()
    for word in range(1, 4 * r):
        data = word
        for i, rec in enumerate(gates, inputs):
            data |= read(data, rec) << i
        row = word & (r - 1)
        expected = bool(word & r and x >> (row * h) & (r - 1)) ^ flip
        bit = data >> (inputs + len(gates) - 1)
        assert bit == expected
        weights[bit] += 1 if word & (2 * r) else -1
        colours.add(bit)
    assert weights[flip] == 1 and weights[not flip] == 0
    return colours, serialize(gates, inputs + len(gates))


def output(length, d, x, fixed):
    """Construct all S and P records with literal addresses or fixed wiring."""
    codes = [int(bool(x >> i & ((1 << d) - 1))) for i in range(0, length, d)]
    if fixed:
        n = len(codes)
    else:
        k = 1
        while k * (1 << k) < len(codes):
            k += 1
        n = 1 << k
        word = sum(b << i for i, b in enumerate(codes))
    m = 6 * n + 1 + 2 * fixed
    s, p = [[(0, 1, 0)] * m for _ in range(2)]

    def clock(j):
        return 2 * n + j

    def stage(coord, j, rec):
        s[coord] = rec
        if j < 2 * n:
            p[coord] = (clock(j + 1), coord, AND)

    s[clock(0)] = (0, 1, 15)
    s[clock(1)] = (clock(0), 0, COPY)
    for j in range(2 * n):
        p[clock(j)] = (clock(j + 1), 0, COPY)
        if j:
            s[clock(j + 1)] = (clock(j), clock(j - 1), AND)

    for j in range(n):
        if fixed:
            # Extra two coordinates have both proposals constantly zero.
            bank = (m - 2, m - 1, codes[j])
            address = n + j
        else:
            bank = (0, 1, 15 if j else 0)
            address = n + (word >> (j * k) & (n - 1))
        stage(n + j, 0, bank)
        h = 4 * n + 1 + 2 * j
        stage(h, 2 * j + 1, (clock(2 * j), j, AND if j else 0))
        stage(h + 1, 2 * j + 1, (clock(2 * j), address, AND))
        stage((j + 1) % n, 2 * j + 2, (h, h + 1, OR))
    assert all(a != b for a, b, _ in s + p)
    return n, s, p


def apply(records, x):
    return sum(read(x, rec) << i for i, rec in enumerate(records))


def check_edges(graph, expected, exhaustive):
    n, s, p = graph
    v = 0
    assert apply(p, v) == 0
    chain = {}
    for _ in range(2 * n + 1):
        w = apply(s, v)
        assert v != w and v not in chain and apply(p, w) == v
        chain[v] = w
        v = w
    assert v not in chain and (v & 1) == expected and apply(p, apply(s, v)) != v
    if exhaustive:
        actual = {}
        for v in range(1 << len(s)):
            w = apply(s, v)
            if apply(p, w) == v:
                actual[v] = w
        assert actual == chain


def degree_histogram(images, length):
    """Simultaneous subset transform across every physical bit of the print."""
    coeff = list(images)
    assert len(coeff) == 1 << length
    for i in range(length):
        for mask in range(1 << length):
            if mask & (1 << i):
                coeff[mask] ^= coeff[mask ^ (1 << i)]
    masks = [0] * (length + 1)
    for mask, value in enumerate(coeff):
        masks[mask.bit_count()] |= value
    seen = 0
    hist = {}
    for d in range(length, 0, -1):
        new = masks[d] & ~seen
        if new:
            hist[d] = new.bit_count()
        seen |= masks[d]
    return hist


def main():
    h, length = 2, 8
    supports = []
    for flip in (0, 1):
        cases = [matching(h, x, flip) for x in range(1 << length)]
        assert degree_histogram([s for c, s in cases], length) == {1: length}
        supports.append([c for c, s in cases])
    counts = [0, 0, 0]
    for (x, left), (y, right) in product(*map(enumerate, supports)):
        common = left & right
        assert common == ({1} if x else set()) | ({0} if y else set())
        counts[len(common)] += 1
    print("empty, singleton, double intersections:", counts)

    graphs = exhaustive = 0
    for fixed in (False, True):
        for d in range(1, length + 1):
            images = []
            for x in range(1 << length):
                g = output(length, d, x, fixed)
                check_edges(g, int(bool(x)), False)
                graphs += 1
                n, s, p = g
                images.append(serialize(s + p, len(s)))
            hist = degree_histogram(images, length)
            assert max(hist) == d
            assert sum(i * count for i, count in hist.items()) == length
            assert sum(hist.values()) == (length + d - 1) // d
        for x in range(4):
            check_edges(output(2, 1, x, fixed), int(bool(x)), True)
            exhaustive += 1
    print(graphs, "output paths, both layouts, every cap 1 to 8 and all printed degrees")
    print(exhaustive, "full mutual-edge comparisons at widths 13 and 15")


if __name__ == "__main__":
    main()
