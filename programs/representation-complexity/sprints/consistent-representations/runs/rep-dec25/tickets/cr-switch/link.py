"""A fixed-link example with a nonsymmetric polar factor. Integer arithmetic."""

from fractions import Fraction
from itertools import combinations, product


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    cols = transpose(b)
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in cols)
                 for row in a)


def scale(n, a):
    return tuple(tuple(n*x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(x+y for x, y in zip(row, col)) for row, col in zip(a, b))


def sub(a, b):
    return add(a, scale(-1, b))


def rank(a):
    pivots = {}
    for row in a:
        v = list(map(Fraction, row))
        for j, c in enumerate(v):
            if c and j in pivots:
                v = [x-c*y for x, y in zip(v, pivots[j])]
            elif c:
                pivots[j] = [x/c for x in v]
                break
    return len(pivots)


# Seven imaginary octonion units acting by left multiplication.
n = 8
I = tuple(tuple(int(i == j) for i in range(n)) for j in range(n))


def generators():
    table = {}
    lines = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7),
             (3, 4, 7), (3, 6, 5)]
    for i, j, k in lines:
        for x, y, z in ((i, j, k), (j, k, i), (k, i, j)):
            table[x, y] = I[z]
            table[y, x] = tuple(-c for c in I[z])
    result = []
    for i in range(1, 8):
        table[i, 0] = I[i]
        table[i, i] = tuple(-c for c in I[0])
        g = transpose(tuple(table[i, j] for j in range(8)))
        assert transpose(g) == scale(-1, g) and mul(g, g) == scale(-1, I)
        result.append(g)
    for g, h in combinations(result, 2):
        assert mul(g, h) == scale(-1, mul(h, g))
    return result


gens = generators()
# A link from the note. G exits, T enters. The weighted stay at state
# one is sqrt(2) W = I - G T. The other stay has operator I.
links = [(g, t, sub(I, mul(g, t))) for g, t in zip(gens[::2], gens[1::2])]
exit_map = gens[-1]


def evaluate(x, change=False):
    p, q = I, scale(x[0], I)
    a, b = 1, x[0]**2
    for i, ((g, t, stay), y) in enumerate(zip(links, x[1:])):
        if change and i == 1:
            stay = transpose(stay)
        p, q = add(p, mul(g, q)), scale(y, add(mul(t, p), mul(stay, q)))
        a, b = a+b, y*y*(a+2*b)
    return add(p, mul(exit_map, q)), a+b


def test_triple():
    # Work with sqrt(2) times the second excursion to avoid irrationals.
    x, y, z, w = links[0][1], links[1][0], links[2][0], links[1][2]
    a, b = mul(y, x), mul(z, mul(w, x))
    center = add(b, transpose(b))
    skew = sub(b, transpose(b))
    assert mul(transpose(b), b) == scale(2, I)
    assert mul(a, b) == mul(transpose(b), a)
    assert mul(center, a) == mul(a, center)
    assert mul(center, b) == mul(b, center)
    assert mul(skew, a) == scale(-1, mul(a, skew))
    assert rank(center) == rank(skew) == 8
    assert mul(center, center) == scale(4, I)
    # A nonzero projection onto each of the two real eigenspaces.
    for sign in (-1, 1):
        proj = add(scale(2, I), scale(sign, center))
        images = [transpose(mul(f, proj)) for f in (I, a, b)]
        for j in range(8):
            if any(proj[j]):
                assert rank([h[j] for h in images]) >= 2


if __name__ == '__main__':
    test_triple()
    all_inputs = list(product((1, 2, 4), repeat=4))
    columns = [[] for _ in I]
    bad = 0
    for word in all_inputs:
        f, weight = evaluate(word)
        assert mul(transpose(f), f) == scale(weight, I)
        for i, v in enumerate(transpose(f)):
            columns[i].append(v)
        changed, _ = evaluate(word, change=True)
        bad += mul(transpose(changed), changed) != scale(weight, I)
    assert bad > 0
    print(len(all_inputs), "matrix identities passed, seed ranks", [rank(c) for c in columns])
    print("symmetric and skew ranks both eight, altered stay fails on", bad, "inputs")
