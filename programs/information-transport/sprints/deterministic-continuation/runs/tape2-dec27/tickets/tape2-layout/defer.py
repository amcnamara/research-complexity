"""Finite checks of paired evaluation spans and delayed slot order.

Fields and lengths are tiny. Sample sizes for the theorem are set in defer.md.
"""
from itertools import product

from tags import multiply


def add(pivots, x):
    while x:
        i = x.bit_length() - 1
        if i not in pivots:
            pivots[i] = x
            return 1
        x ^= pivots[i]
    return 0


def cols(x, field, f, length, reverse):
    v = [1 << i for i in range(f)]
    orbit = []
    for _ in range(length):
        orbit.append(v)
        v = [multiply(a, x, field) for a in v]
    return orbit[::-1] if reverse else orbit


def spans():
    cases = zero_loss = 0
    for f, moduli in ((2, (7,)), (3, (11, 13)), (4, (19, 25, 31)), (5, (37, 41))):
        q = 1 << f
        for x, m, m2, reverse, reverse2, short in product(
                range(q), moduli, moduli, (0, 1), (0, 1), range(1, f+1)):
            length = 3*f + 2
            a = cols(x, m, f, length, reverse)
            b = cols(x, m2, f, length, reverse2)
            pivots = {}
            for i in range(2*f):
                for u, v in zip(a[i], b[i]):
                    add(pivots, u*q + v)
            old = len(pivots)
            for i in range(2*f, length):
                width = short if i == length-1 else f
                for u, v in zip(a[i][:width], b[i][:width]):
                    add(pivots, u*q + v)
            if x:
                assert len(pivots) == old
                cases += 1
            elif reverse or reverse2:
                assert len(pivots) > old
                zero_loss += 1
    print('nonzero spans, failures of initial-only span at zero', cases, zero_loss)


def axes():
    # One bit function of either field, tested where one of the fields is zero.
    n = 4
    grid = list(product(range(n), repeat=2))
    bases = [(which, fn) for fn in product((0, 1), repeat=n) for which in (0, 1)]
    checks = 0
    for (a, f), (b, g) in product(bases, repeat=2):
        agree = lambda cell: f[cell[a]] == g[cell[b]]
        if all(agree(cell) for cell in grid if 0 in cell):
            assert all(map(agree, grid))
        checks += 1
    print('axis comparisons', checks)


def order():
    tested = 0
    for t in (1, 2, 4, 8, 16, 32):
        for q in (2, 4, 8, 16):
            marked = [0] * t
            rows = [[w*t+s for w in range(q)] for s in range(t)]
            for stop in range(1, t*q+1):
                marked[:] = [0] * t
                source = 0
                for target in range(stop):
                    assert rows[source][marked[source]] == target
                    marked[source] += 1
                    source = (source + 1) % t
                    tested += 1
    print('raw cells located by slot marks, with every truncation', tested)


if __name__ == '__main__':
    spans()
    axes()
    order()
