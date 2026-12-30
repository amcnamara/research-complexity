"""Exact small controls of the two-round proof, not a search for protocols."""

from fractions import Fraction as F
from itertools import combinations, product


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(F, row))
        for i in range(len(v)):
            if not v[i]:
                continue
            a = v[i]
            if i not in pivots:
                pivots[i] = [z / a for z in v]
                break
            v = [x - a * y for x, y in zip(v, pivots[i], strict=True)]
    return len(pivots)


def pairs(n):
    return tuple(combinations(range(n), 2))


def corr(x):
    return tuple(x) + tuple(x[i] * x[j] for i, j in pairs(len(x)))


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def times(c, row):
    return tuple(c*x for x in row)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def group_test():
    # Four buckets, two different groupings reusing labels 0 and 2.
    # The first reading fixes a sum over *all* data pair prices.
    edges = pairs(6)
    tables = [((0, 1), (2, 3)), ((0, 2), (4, 5))]
    buckets = [0, 1, 2, 3, 1, 3]
    old = (1,) * len(edges)
    rows = [old]
    for a, b in tables:
        assert len({buckets[i] for i in a+b}) == len(a+b)
        within_a = tuple(int(i in a and j in a) for i, j in edges)
        within_b = tuple(int(i in b and j in b) for i, j in edges)
        across = tuple(int(i in a and j in b or i in b and j in a) for i, j in edges)
        rows.extend((within_a, within_b, across))
    assert rank(rows) == 7
    # Solve the readings on a nonsingular minor, using exact row reduction.
    matrix = [list(map(F, row)) + [F(i == j) for j in range(7)] for i, row in enumerate(rows)]
    piv = []
    for col in range(len(edges)):
        k = len(piv)
        p = next((i for i in range(k, 7) if matrix[i][col]), None)
        if p is None:
            continue
        matrix[k], matrix[p] = matrix[p], matrix[k]
        matrix[k] = [x / matrix[k][col] for x in matrix[k]]
        for i in range(7):
            if i != k:
                matrix[i] = plus(matrix[i], times(-matrix[i][col], matrix[k]))
        piv.append(col)
    assert len(piv) == 7
    count = 0
    for v in product((-1, 0, 1), repeat=6):
        price = [0] * len(edges)
        for i, col in enumerate(piv):
            price[col] = dot(matrix[i][-7:], (0,) + v)
        assert dot(price, old) == 0
        for index, (a, b) in enumerate(tables):
            for x, y in product((0, 1), repeat=2):
                bits = tuple(x if i in a else y if i in b else 0 for i in range(6))
                assert dot(price, corr(bits)[6:]) == dot(v[3*index:3*index+3], (x, y, x*y))
                count += 1
    print("two simultaneous blocks, generator scores", count)


# Work on the intermediate maximum of two independent supports.
# Three retained bits and a five-bit register, B = 3, cap = 8*B.
R = 7
PIN = 12*R
BOX = 2*PIN
SCALE = 8*2*36*BOX
HUGE = 2**240 + 1
COORD = (0, 1, 2) + tuple(8 + pairs(8).index(e) for e in pairs(3))
WORDS = [corr(bits) for bits in product((0, 1), repeat=8)]


def base(w, tilt):
    a = w + (-1, -2, -4, -8, -16)
    c = (0, tilt) + (0,)*6
    diag = tuple(-25*u*u + v*u for u, v in zip(a, c, strict=True))
    off = tuple(-50*a[i]*a[j] + c[i]*a[j] + c[j]*a[i] for i, j in pairs(8))
    return times(SCALE, diag + off)


def embed(offset, z):
    assert max(map(abs, z)) <= BOX
    out = list(offset)
    for i, value in zip(COORD, z, strict=True):
        out[i] += value
    return tuple(out)


def optimum(raw):
    # Scale to integers before enumeration of all 256 generators.
    den = max(x.denominator for x in raw)
    scaled = tuple(int(x * den) for x in raw)
    assert raw == tuple(F(x, den) for x in scaled)
    return F(max(sum(v for v, bit in zip(scaled, word, strict=True) if bit) for word in WORDS), den)


def first_answer(t):
    h = max(t, -t)
    x = t + 2*h
    return x, 3*x+7


def path(first):
    k = first[0]
    ratio = F(HUGE) if k < 2 else F(1, HUGE)
    if k in (1, 3):
        ratio = -ratio
    # This comparison nearly ties at tilt 1. Tilt 0 is chosen for the test.
    beta = 2 * ratio * (-24*SCALE + F(1, HUGE**3))
    return ratio, beta


def second_answer(first, v, w):
    a, beta = path(first)
    left = HUGE**2 + v[1] - a*w[1] + beta
    right = HUGE**2 + v[1] + a*w[1]
    g = max(left, right, left)
    rows = [v[i] + a*w[i] for i in COORD]
    rows[0] += g - first[0]
    # A dependent row mixing the earlier reading with a shared maximum.
    rows.append(3*rows[0] + first[1])
    return tuple(rows), g, (left > right)


def formal_test(ratio, sign):
    # Formal signals t,h,v[6],w[6],g. Constants have been discarded.
    e = [tuple(int(i == j) for i in range(15)) for j in range(15)]
    f = plus(e[0], times(2, e[1]))
    old = [f, times(3, f)]
    new = [plus(e[2+i], times(ratio, e[8+i])) for i in range(6)]
    new[0] = plus(plus(new[0], e[-1]), times(-1, f))
    new.append(plus(times(3, new[0]), old[1]))
    assert rank(old) == 1 and rank(old+new) == 7
    # Restrict to the affine part where the maximum is one fixed slot.
    dg = plus(e[3], times(sign*ratio, e[9]))
    pull = [plus(row, times(row[-1], dg))[2:14] for row in old+new]
    assert rank(pull) == rank([x[:6] for x in pull]) == rank([x[6:] for x in pull]) == 6


def coupled_test():
    tests = 0
    one = base((1, 2, 3), 0)
    two = base((0, 1, 0), 0)
    for t in (0, -1, -2, -3):
        first = first_answer(t)
        a, beta = path(first)
        sign = -1 if a > 0 else 1
        formal_test(a, sign)
        assert abs(beta - 2*a*base((0, 1, 0), 1)[1]) < F(1, HUGE)
        assert abs(beta - 2*a*two[1]) >= abs(a)*SCALE
        active_first = abs(a) >= 1
        fixed = None
        for v in product((0, -R, 1, R), repeat=3):
            # The currently selected block is pinned at its first bit.
            # The other block must move too, including a correction at bit 0.
            x = (0, v[0], v[1], 0, 0, v[2])
            if active_first:
                y = times(-1/a, x)
                y = (-(1-sign)*x[1]/a,) + y[1:]
                x = (PIN,) + x[1:]
            else:
                y = x
                x = times(-a, y)
                x = ((1-sign)*a*y[1],) + x[1:]
                y = (PIN,) + y[1:]
            u, w = embed(one, x), embed(two, y)
            answer, g, left = second_answer(first_answer(t), u, w)
            assert left == (sign < 0)
            if fixed is None:
                fixed = (answer, g)
            assert answer == fixed[0]
            assert g - fixed[1] == x[1] + sign*a*y[1]
            # Only observed answers control this deliberately discontinuous choice.
            order = (0, 1, 2) if answer[0] % 2 == 0 else (2, 1, 0)
            block, off = (u, one) if active_first else (w, two)
            read = tuple(block[i] - off[i] for i in (COORD[1], COORD[2], COORD[5]))
            bias = HUGE**3 if answer[1] > 0 else -HUGE**3
            slots = (read[0], read[1], sum(read))
            suffix = max(bias, *(bias+slots[i] for i in order)) - bias + PIN
            p, q = optimum(u), optimum(w)
            assert (p > q) == active_first and p != q
            assert max(p, q) == suffix == PIN + max(0, v[0], v[1], sum(v))
            tests += 1
    print("fixed transcript and true maximum, two coupled blocks", tests)


def probes():
    # Simplex envelope, unchanged by adding a free axis, with four scales and small
    # biases. Each tested column optimizer has a nonzero slope error on the box.
    d = 3
    words = list(product((0, 1), repeat=d))
    points = list(map(corr, words))
    count = 0
    for scale in (1, 8, 1024, 2**40):
        tilt = F(1, 8*d*d*scale)
        slopes = [plus(p, (tilt if i % 2 else -tilt,) + (0,)*5) for i, p in enumerate(points)]
        intercepts = [F((-1)**i, 2) for i in range(len(points))]

        def values(price):
            assert max(map(abs, price)) <= 4*d*d*scale
            vals = [b + dot(price, p) for b, p in zip(intercepts, slopes, strict=True)]
            assert abs(max(vals) - max(dot(price, p) for p in points)) <= 1
            return vals

        for x, point in zip(words, points, strict=True):
            z = times(2*d*d*scale, tuple(2*b-1 for b in x) + (0,)*3)
            at_z = values(z)
            col = at_z.index(max(at_z))
            assert points[col] == point
            assert -3 <= 2*at_z[col] - max(values(times(2, z))) <= intercepts[col]
            assert intercepts[col] <= max(values(times(0, z))) <= 1
            for a in words:
                if any(a):
                    w = times(scale, a + tuple(-2*i*j for i, j in combinations(a, 2)))
                    for u in (plus(z, w), plus(z, times(-1, w))):
                        assert max(dot(u, p) for p in points) == dot(u, point)
                        values(u)
                    row = values(w)
                    slack = max(row) - row[col]
                    assert abs(slack - scale*(1-dot(a, x))**2) <= 6
                else:
                    rows = [values((s*scale, 0, 0, 0, 0, 0)) for s in (1,-1)]
                    slack = sum(max(row) - row[col] for row in rows)
                    assert abs(slack - scale) <= 8
                count += 1
    print("unit-error envelope slacks including the empty row", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    group_test()
    coupled_test()
    probes()
