"""Small finite checks of the sphere mixture and the bilinear obstruction."""

from itertools import combinations, product
from math import comb


def bits(n):
    return range(1 << n)


def span(xs):
    s = {0}
    for x in xs:
        s |= {x ^ z for z in s}
    return s


def rk(xs):
    return len(span(xs)).bit_length()-1


def chi(u, x):
    return (-1)**((x & u).bit_count())


def sphere(n):
    count = 0
    spaces = {frozenset(span([x, y])) for x, y in product(bits(n), repeat=2)}
    for a in range(n+1):
        ball = [x for x in bits(n) if x.bit_count() == a]
        mass = [0]*(1 << n)
        for x, y in product(ball, repeat=2):
            mass[x ^ y] += 1
        fourier = [sum(chi(u, x) for x in ball) for u in bits(n)]
        assert sum(f*f for f in fourier) == (1 << n)*len(ball)
        for s in range(n+1):
            want = 0 if s % 2 else comb(a, s//2)*comb(n-a, s//2)*len(ball)
            assert sum(mass[x] for x in bits(n) if x.bit_count() == s) == want
        for space in spaces:
            values = sum(fourier[z]**2 for z in space)
            assert values == len(space)*sum(mass[x] for x in bits(n)
                                           if all(chi(z, x) == 1 for z in space))
            count += 1
    return count


def matrix(rows, cols, value):
    return [sum(value(x, y) << i for i, y in enumerate(cols)) for x in rows]


def flatten():
    # Two output rows and names, three residual coordinates and two RHS rows.
    a, b, q, w = 2, 2, 3, 2
    rows = list(product(range(a), range(q), range(b)))
    cols = list(product(range(a), range(w), range(b)))
    pairs = single = 0
    for E in product(bits(w), repeat=q):
        def required(x, y):
            u, v, l = x
            i, h, j = y
            return int(u == i and l == j) * (E[v] >> h & 1)

        assert rk(matrix(rows, cols, required)) == a*b*rk(E)
        pairs += 1
    for L in product(bits(b), repeat=w):
        for f, U in product((0, 3, 17, 61), bits(a*b)):
            def term(x, y):
                u, v, l = x
                i, h, j = y
                return (L[h] >> l) & (f >> (u*q+v)) & (U >> (i*b+j)) & 1

            rank = rk(matrix(rows, cols, term))
            assert rank == (rk(L) if f and U else 0)
            single += 1
    return pairs, single


def common():
    # Fix one map. Audit all pairs of 3-sets and all equal-difference fibers.
    images = [1, 2, 3, 1, 2, 3]

    def D(x):
        total = 0
        for i, z in enumerate(images):
            if x >> i & 1:
                total ^= z
        return total

    count = 0
    for s, t in product(combinations(range(6), 3), repeat=2):
        X, Y = (span(1 << i for i in u) for u in (s, t))
        both = {D(z) for z in X & Y}
        fibers = {}
        for x, y in product(X, Y):
            if D(x) == D(y):
                fibers.setdefault(x ^ y, set()).add(D(x))
        for replies in fibers.values():
            assert all(x ^ y in both for x, y in product(replies, repeat=2))
            assert len(replies) <= len(both)
            count += 1
    return count


if __name__ == "__main__":
    print("sphere", sphere(6), "flatten", flatten(), "differences", common())
