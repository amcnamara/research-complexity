"""Exact adverse checks for proof.md and conditioning.md. Python 3, no packages."""

from itertools import combinations, product


def split(a, i, j):
    n = len(a) // 2
    return [row[n*j:n*(j+1)] for row in a[n*i:n*(i+1)]]


def plus(a, b, sign=1):
    return [[x + sign*y for x, y in zip(row, col)] for row, col in zip(a, b)]


def minus(a, b):
    return plus(a, b, -1)


def leaves(a, side):
    if len(a) == 1:
        return [a[0][0]]
    w, x, y, z = (split(a, i, j) for i, j in product(range(2), repeat=2))
    if side == "left":
        nodes = [plus(w, z), plus(y, z), w, z, plus(w, x), minus(y, w), minus(x, z)]
    else:
        nodes = [plus(w, z), w, minus(x, z), minus(y, w), z, plus(w, x), plus(y, z)]
    return [v for child in nodes for v in leaves(child, side)]


def decode(iterator, d):
    if d == 1:
        return [[next(iterator)]]
    a, b, c, e, f, g, h = [decode(iterator, d//2) for _ in range(7)]
    nw = plus(minus(plus(a, e), f), h)
    ne = plus(c, f)
    sw = plus(b, e)
    se = plus(plus(minus(a, b), c), g)
    return [l+r for l, r in zip(nw+sw, ne+se)]


def block(m, g, radix):
    # Two sides of one block. Addresses do not inspect the left operand.
    d, count = 2**m, 7**m
    bound = d*(radix-1)
    patterns = list(product(range(-bound, bound+1), repeat=g))

    def select(a):
        right = [leaves([[(a[k*g+h]//radix**j) % radix
                          for j in range(d)] for k in range(d)], "right") for h in range(g)]
        return list(enumerate(zip(*right)))

    if m == 1:
        queries = list(product(range(radix**d), repeat=d*g))
    else:
        # Every digit unit and a pair of non-unit examples, including padding.
        queries = [tuple(radix**j if k == i else 0 for k in range(d*g))
                   for i, j in product(range(d*g), range(d))]
        queries += [(radix**d-1,)*(d*g), tuple((5*i+1) % radix**d for i in range(d*g-1))+(0,)]
    addresses = [select(a) for a in queries]
    for row, contracted in product(range(d), range(d*g)):
        left = [leaves([[int(i == row and k*g+h == contracted) for k in range(d)]
                        for i in range(d)], "left") for h in range(g)]
        table = {(s, v): sum(x*y for x, y in zip(xs, v))
                 for s, xs in enumerate(zip(*left)) for v in patterns}
        assert len(table) == count*(2*bound+1)**g
        for a, chosen in zip(queries, addresses):
            assert len(set(chosen)) == count
            stream = iter(table[idx] for idx in chosen)
            result = decode(stream, d)
            assert next(stream, None) is None
            for i, digits in enumerate(result):
                assert digits == [int(i == row)*(a[contracted]//radix**j % radix) for j in range(d)]
                assert sum(x*radix**j for j, x in enumerate(digits)) == a[contracted]*int(i == row)
    print("block", d, g, radix, "left units", d*d*g, "queries", len(queries),
          "stored", len(table), "read", count)


def dense():
    # Row-major 2 by 2 readings. Scale the two masks towards parallel directions.
    n = 10**20
    h = [(n**3*x, n**3, -n**3, n**3*x) for x in (n, n+1)]
    cells = h + [tuple(int(i == j) + h[0][j] + (i+1)*h[1][j] for j in range(4))
                 for i in range(6)]
    assert all(t != 0 for v in cells for t in v)
    for i in range(4):
        assert tuple(cells[i+2][j] - cells[0][j] - (i+1)*cells[1][j]
                     for j in range(4)) == tuple(int(i == j) for j in range(4))
    tests = 0
    for x, y in product(range(16), repeat=2):
        if not (x or y):
            continue
        # Left projection by (-y,x) has kernel E_(x,y).
        quotient = [(x*c-y*a, x*d-y*b) for a, b, c, d in cells]
        for (a, b), (c, d) in combinations(quotient, 2):
            assert a*d != b*c
            tests += 1
    print("dense pairs modulo query spaces", tests)


if __name__ == "__main__":
    block(1, 2, 2)
    block(2, 2, 2)
    block(2, 1, 4)
    dense()
