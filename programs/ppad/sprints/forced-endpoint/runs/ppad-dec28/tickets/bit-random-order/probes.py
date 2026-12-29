"""Check a pair of truthful words differing only at the charged physical name."""
from orders import Products, THROUGH, ROWS


def compare(a, b, row):
    w, full, labels, legal = a
    v, other, changed, ok = b
    assert legal and ok and full != other
    assert labels ^ changed == row
    assert (w ^ v).bit_count() == 1
    return w ^ v


def crossing(g, r, z, cap):
    # At Q=0 the two whole-cube changes agree. Use the actual cap-three
    # crossing coordinates and verify the cap-two image on these same inputs.
    item = g.sample(r, 0, z, 3)
    X, Y = divmod(item[0] >> 1, 1 << (g.m+6))
    u, v = g.shift(X, Y, 3)
    assert g.split(u >> 4)[7] == g.split(v >> 4)[7] == 0
    assert g.shift(u, v, cap) == (X, Y)
    return item


def test(g, l, cap):
    diagonal = through = 0
    for r, row in enumerate(ROWS):
        if r in THROUGH:
            base = crossing(g, r, 0, cap)
            names = {compare(base, crossing(g, r, 1 << i, cap), row) for i in range(g.f)}
            assert len(names) == g.f
            through += g.f
            continue
        names = set()
        for side in (0, 1):
            x = ((1 << l)-1) << ((1-side)*l)
            base = g.sample(r, x, 0, cap)
            for i in range(side*l, (side+1)*l):
                changed = g.sample(r, x | (1 << i), 0, cap)
                names.add(compare(base, changed, row))
        assert len(names) == 2*l
        diagonal += len(names)
    print('cap', cap, 'diagonal pairs', diagonal, 'through pairs', through)


if __name__ == '__main__':
    core = [(i, 4+j) for i in range(4) for j in (i, (i+1) % 4)] * 2
    graph = Products(10, core + [(8, i) for i in range(4, 8)])
    for degree in (2, 3):
        test(graph, 4, degree)
