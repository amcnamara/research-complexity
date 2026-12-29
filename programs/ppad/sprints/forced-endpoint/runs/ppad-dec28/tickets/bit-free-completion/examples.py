"""Exact replay of two finite restrictions, using only the standard library."""

from fractions import Fraction as F
from itertools import product


def bits(n):
    return product((0, 1), repeat=n)


def inspect(vertices, successor, predecessor):
    """Audit all proposals, including those outside the indicated paths."""
    s = vertices[0]
    assert predecessor[s] == s != successor[s] and predecessor[successor[s]] == s
    edges = {(x, y) for x, y in successor.items() if predecessor[y] == x}
    assert edges == {(x, y) for y, x in predecessor.items() if successor[x] == y}
    starts = {x for x, _ in edges}
    ends = {y for _, y in edges}
    colours = {v[0] for v in (starts ^ ends) - {s}}
    flow = sum(y[0] - x[0] for x, y in edges)
    return colours, flow, edges


def varying_pairs(k):
    vertices = list(bits(k + 3))  # colour, tag, tail of length k + 1
    q = 2 ** (k + 1)
    for b, u, v in bits(3):
        S, P = {}, {}
        for x in vertices:
            if x[1]:
                S[x] = ((u, 1 - v)[x[0]],) + x[1:]
                P[x] = ((v, 1 - u)[x[0]],) + x[1:]
            else:
                S[x] = (b, 0, 1) + (0,) * k
                P[x] = vertices[0]
        colours, flow, _ = inspect(vertices, S, P)
        assert colours == ({b} if u == v else {0, 1})
        assert flow == b + q * (u - v)
    print(f'{q} pairs, 8 descriptions, promise 1, signed {1 + 2*q}')


def word(s):
    return tuple(map(int, s))


rows = tuple(map(word, (
    '110011', '111100', '001111', '101010', '010101', '110000', '111111'
)))
U, W = rows[-2:]
labels = (1, 1, 1, 0, 0)


def family(z):
    vertices = list(bits(8))
    zero = vertices[0]
    S, P = {}, {}
    for x in vertices:
        c, t = x[:2]
        a = x[2:]
        S[x] = P[x] = zero
        if x == zero:
            S[x] = (0, 1) + z
        elif not t and any(a):
            P[x] = (0, 1) + a
        elif t and not any(a):
            S[x] = (1, 1) + z
        elif t and not c:
            S[x] = (int(a in rows[:3]), 0) + z
        elif t and a in (U, W):
            P[x] = (int(a == W), 1) + (0,) * 6
    colours, flow, edges = inspect(vertices, S, P)
    assert colours == ({0, 1} if z in (U, W) else {int(z in rows[:3])})
    assert flow == int(z in rows[:3] or z == U)
    assert len(edges) == 2 + (z in (U, W))
    return tuple(b for table in (S, P) for v in vertices for b in table[v])


def masks():
    """All conjunctions of six independent printed coordinates on these rows."""
    for p in product((0, 1, None), repeat=6):
        yield tuple(int(all(a is None or a == x for a, x in zip(p, z))) for z in rows)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def seven():
    # The remaining printed fields are constant wiring and length information.
    columns = set(zip(*(family(z) for z in rows)))
    assert columns == set(zip(*rows)) | {(0,) * 7, (1,) * 7}
    tests = list(masks())
    duals = [
        (4, (2, 2, 2, -3, -3, 0, 0)),
        (5, (3, 3, 3, -4, -4, 0, -1)),
        (4, (3, 3, 2, -3, -3, -1, -1)),
        (1, (0, 0, 1, -1, -1, 1, 0)),
    ]
    certs = []
    for scale, d in duals:
        assert sum(d) == 0 and max(abs(dot(d, test)) for test in tests) == scale
        certs.append(tuple(F(a, scale) for a in d))

    T = [tuple(z[i] * z[i + 1] for z in rows) for i in (0, 2, 4)]
    V = [tuple(int(all(z[i::2])) for z in rows) for i in (0, 1)]
    H = [tuple(z[i] * (1 - z[3-i]) * (1 - z[5-i]) for z in rows) for i in (0, 1)]
    point = tuple(int(z == rows[4]) for z in rows)

    def check(name, c, terms, pair, cost):
        assert all(term in tests for _, term in terms)
        output = tuple(c + sum(a * t[i] for a, t in terms) for i in range(7))
        assert output == labels + pair
        assert sum(abs(a) for a, _ in terms) == cost
        assert max(dot(d, output) for d in certs) == cost
        print(name, *(str(x) for x in pair), 'cost', cost)

    def triple(a, v, h):
        return [(a, t) for t in T] + [(-v, t) for t in V] + [(-h, t) for t in H]

    check('real', 0, triple(F(1, 2), 0, 0), (F(1, 2), F(3, 2)), F(3, 2))
    # The second dual has nonpositive off-promise entries, so (1,1) minimizes it.
    assert dot(certs[1], labels + (1, 1)) == F(8, 5)
    check('box', F(1, 5), triple(F(2, 5), F(1, 5), 0), (F(3, 5), 1), F(8, 5))
    check('bits', 1, triple(0, F(1, 2), F(1, 2)), (0, 0), 2)
    check('bits', F(1, 2), triple(F(1, 4), F(1, 8), F(3, 8)), (0, 1), F(7, 4))
    check('flow', 1, [(-1, V[0]), (-1, point)], (1, 0), 2)
    check('bits', 1, [(-1, tuple(int(z == r) for z in rows)) for r in rows[3:5]],
          (1, 1), 2)
    print(f'{len(columns)} column types, {len(tests)} masks, {len(certs)} duals')


if __name__ == '__main__':
    for k in (0, 1, 3):
        varying_pairs(k)
    seven()
