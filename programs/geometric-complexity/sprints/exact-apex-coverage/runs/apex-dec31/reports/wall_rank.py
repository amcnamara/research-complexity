"""Exact projection, recorded slopes, and a count with simultaneous bypasses."""
from fractions import Fraction
from itertools import combinations, permutations, product


def rank(cols):
    pivots = {}
    for col in cols:
        v = list(map(Fraction, col))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = [x/v[i] for x in v]
                break
            v = [x - v[i]*y for x, y in zip(v, pivots[i])]
    return len(pivots)


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(t, x):
    return tuple(t*a for a in x)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def state_table(k, copies):
    """Retain the low two positions. Use both coherent resolutions on each wall."""
    kwords = range(2**k)
    base = [(0, i % 2, i // 2, int(i == 3)) for i in range(4)]
    height = (1, 0, 0, 0)
    inputs = [tuple(int(a == b) for a in range(4)) for b in range(4)]
    ncols = 4 + copies * len(list(combinations(kwords, 2))) + len(kwords)
    full = [[] for _ in range(ncols)]
    scalar = [[] for _ in range(ncols)]
    # Four affinely independent base vectors. All strict orders occur.
    for order in permutations(range(4)):
        b = [order.index(i) - order.index(0) for i in range(4)]
        top = order[-1]
        y = (b[top], b[1], b[2], b[3]-b[1]-b[2])
        # Four prices per order span the full 3-dimensional wall.
        prices = [y]
        for col in range(1, 4):
            direction = (base[top][col], *inputs[col][1:])
            prices.append(plus(scale(4, y), direction))
        assert rank(prices) == 3
        for w in prices:
            assert sorted(range(4), key=lambda i: dot(w, base[i])) == list(order)
            assert dot(w, base[top]) == w[0]
        for high in (False, True):
            formal = list(inputs)
            sums = [height for _ in kwords]
            for i, j in combinations(kwords, 2):
                x, z = base[i % 4], base[j % 4]
                win = max((x, z), key=lambda p: dot(p, y))
                formal.extend([win] * copies)
                for t in (i, j):
                    sums[t] = plus(sums[t], scale(copies, win))
            for i in kwords:
                a = sums[i]
                c = scale(1 + copies*(len(kwords)-1), base[i % 4])
                assert (dot(a, y) == dot(c, y)) == (i % 4 == top)
                if i % 4 == top:
                    assert plus(a, scale(-1, c)) == plus(height, scale(-1, base[top]))
                formal.append(a if high or i % 4 != top else c)
            assert len(formal) == ncols
            for i, slope in enumerate(formal):
                full[i].extend(slope)
                scalar[i].extend([dot(slope, w) for w in prices] + [slope[0]])
    reduced = [tuple(x[i]-x[i % 4] for i in range(len(x))) for x in full[4:]]
    vals = rank(full)-4, rank(scalar)-4, rank(reduced)
    assert vals[0] == vals[1] == vals[2] <= 10
    return ncols-4, vals


def bypasses(copies):
    """Two retained bits. Each pair gate can remain, select left, or select right."""
    edges = list(combinations(range(4), 2)) * copies
    good = 0
    for mask in product((0, 1, 2), repeat=len(edges)):
        surviving = 15
        for (i, j), mark in zip(edges, mask):
            if mark:
                surviving &= ~(1 << (i if mark == 2 else j))
            if surviving != 15:
                break
        good += surviving == 15
    assert good == 1
    return 3**len(edges), good


def labels():
    # When k=3 and n=2 test all selections of projected terminal labels.
    # The support criterion forces exactly the cross-class pairs inside the set.
    feasible = 0
    minimum = 10**9
    for bits in range(256):
        sel = [i for i in range(8) if bits & 2**i]
        if {i % 4 for i in sel} != set(range(4)):
            continue
        feasible += 1
        edges = sum(i % 4 != j % 4 for i, j in combinations(sel, 2))
        minimum = min(minimum, edges)
    assert (feasible, minimum) == (81, 6)
    return feasible, minimum


if __name__ == '__main__':
    for k, d in [(2, 1), (2, 3), (3, 2), (3, 5)]:
        print('input bits, copies, original maxima and three ranks', k, d, state_table(k, d))
    print('pair-gate masks and survivors', bypasses(2))
    print('terminal selections and minimum pairs', labels())
