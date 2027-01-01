"""Small exact checks of the rank budget and patch incidences."""
from itertools import combinations, product
from math import comb, gcd, prod


def normal(x):
    return (1,) + tuple(-u for u in x) + tuple(-a*b for a, b in combinations(x, 2))


def capacity(r):
    if r == 0:
        return 0
    j = 0
    while 1 + (j+1)*(j+2)//2 <= r:
        j += 1
    v = r - 1 - j*(j+1)//2
    return 2**j + (2**(v-1) if v else 0)


def extend(basis, row):
    for pivot, v in basis:
        if row[pivot]:
            row = tuple(v[pivot]*u-row[pivot]*a for u, a in zip(row, v))
    if not any(row):
        return basis
    pivot = next(i for i, x in enumerate(row) if x)
    d = gcd(*row)
    return basis + [(pivot, tuple(t//d for t in row))]


def subsets():
    words = list(product((0, 1), repeat=4))
    rows = list(map(normal, words))
    maxima = [0]*(1+len(rows[0]))
    visits = 0

    def visit(start, basis, size):
        nonlocal visits
        visits += 1
        rank = len(basis)
        assert size <= capacity(rank)
        maxima[rank] = max(maxima[rank], size)
        for j in range(start, len(rows)):
            visit(j+1, extend(basis, rows[j]), size+1)

    visit(0, [], 0)
    assert visits == 2**len(rows)
    assert maxima == [capacity(r) for r in range(len(maxima))]
    print("subsets", visits, "maxima by rank", maxima)


def gap(x, y):
    return sum(5**i for i, (a, b) in enumerate(zip(x, y)) if a != b)


def difference(a, b, t):
    return tuple(v-t*w for v, w in zip(a, b))


def positive_germ(x, z):
    # The two projected columns are affine functions of z. The x contact
    # has gaps given by weighted Hamming distances.
    u, v = (z, 0, 0), (z, 1, 0)
    r, s = gap(x, u), gap(x, v)
    a, b = normal(u), normal(v)
    assert r != 3*s and s != 3*r
    e = 1 if r > 3*s else -1
    f = 1 if s > 3*r else -1
    value = 4*(r+s)-abs(r-3*s)-abs(s-3*r)
    grad = difference(difference(tuple(4*(i+j) for i, j in zip(a, b)),
                                 difference(a, b, 3), e), difference(b, a, 3), f)
    assert value >= 0
    if value == 0:
        assert grad == tuple(8*i for i in normal(x))
    assert (value == 0) == (x in (u, v))
    return int(value == 0)


def moments():
    words = list(product((0, 1), repeat=3))
    hits = [sum(positive_germ(x, z) for x, z in zip(words, zs))
            for zs in product((0, 1), repeat=len(words))]
    assert len(hits) == 256
    assert [hits.count(i) for i in range(5)] == [16*comb(4, i) for i in range(5)]
    for t in range(1, 9):
        total = sum(prod(v-j for j in range(t)) for v in hits)
        assert 2**t*total == len(hits)*prod(4-j for j in range(t))
        assert total <= len(hits)*capacity(2)**t
        for a in range(1, 9):
            assert sum(v >= a+t for v in hits)*a**t <= total
    print("assignments", len(hits), "wall checks", len(hits)*len(words),
          "hit histogram", [hits.count(i) for i in range(5)], "moments", 8)


if __name__ == "__main__":
    subsets()
    moments()
