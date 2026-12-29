"""Finite adverse examples for the certificate restrictions."""
from itertools import product

BITS = (0, 1)
WORDS = tuple(product(BITS, repeat=3))
ZERO = WORDS[0]


def f(x, bit):
    return (x[0] & (1-x[1]), bit, 1)


def g(x):
    return x[0], 0, x[0]


def endpoints(bit):
    links = [(x, f(x, bit)) for x in WORDS if g(f(x, bit)) == x]
    return links, [v for x, v in links if v[0] and g(f(v, bit)) != v]


def failure():
    u, v = (1, 0, 1), (1, 1, 1)
    for b in BITS:
        assert g(ZERO) == ZERO and f(ZERO, b) != ZERO and g(f(ZERO, b)) == ZERO
        assert g(f(u, b)) == u
        print("middle bit", b, "edges and red sinks", endpoints(b))
    assert f(u, 1) == v and g(f(v, 1))[0] != v[0]
    assert f(u, 0) == u and g(f(u, 0))[0] == u[0]
    assert endpoints(1)[1] == [v] and not endpoints(0)[1]
    # P ignores the middle bit, S_first and P_first are unchanged.
    # The new head of the mutual pair has become an internal loop.


def packing():
    # Two names in one record can address two independent bits using
    # the same two free source positions (in opposite orders).
    # With the table fixed it is enough to retain just the output.
    checks = double = 0
    table_rows = tuple(product(BITS, repeat=4))
    for target, tab in product(table_rows, repeat=2):
        cells = {}
        for a, b in product(BITS, repeat=2):
            pair = (target[2*a+b], target[2*b+a])
            cells[a, b] = (pair, tab[2*pair[0]+pair[1]])
        for (old, x), (new, y) in product(cells.values(), repeat=2):
            if x == y:
                assert tab[2*old[0]+old[1]] == tab[2*new[0]+new[1]]
                checks += 1
                double += old[0] != new[0] and old[1] != new[1]
    assert double
    print("equal record outputs", checks, "changing both values", double)


if __name__ == "__main__":
    failure()
    packing()
