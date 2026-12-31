"""Exact checks for the two padding factors. No underlying circuit is evaluated."""
from itertools import combinations, permutations, product

from controls import add, dot, scale, strict


def block(t, z, c, height):
    return (0, c*t, (c+1)*t + 2*height*z)


def test():
    # Fixed parameters k=4 and an illustrative lattice coordinate bound 8.
    k, limit = 4, 8
    height = 2*limit
    for t, z in product(range(-48, 49), range(-5, 6)):
        a, b = block(t, z, 1, height), block(t, z, 3, height)
        assert (max(a) + max(b)) % 2 == 0
        assert (a[1] > max(a[0], a[2])) == (b[1] > max(b[0], b[2]))
    assert block(-height, 1, 1, height) == (0, -height, 0)
    assert all(x < 0 for x in block(-height, 1, 3, height)[1:])
    for i, j in combinations(range(limit + 1), 2):
        for a, b in product(range(limit + 1), repeat=2):
            assert b - height*j < a - height*i

    zero = (0,) * (k + 1)
    zaxis = zero[:-1] + (1,)
    terms = {}
    for c in (1, 3):
        factors = []
        for i in range(k):
            e = tuple(int(j == i) for j in range(k+1))
            factors.append([zero, scale(c, e), add(scale(c+1, e), scale(2*height, zaxis))])
        terms[c] = {add(*xs) for xs in product(*factors)}
        assert len(terms[c]) == 3**k
        for i in range(k):
            price = tuple(int(i == j)-1 for j in range(k)) + (0,)
            assert {x for x in terms[c] if dot(price, x) == 0} == set(factors[i])
            assert all(dot(price, x) <= 0 for x in terms[c])
        strict((-1,)*k + (0,), zero, terms[c])

    words = list(product(range(2), repeat=k))
    for x in words:
        price = tuple(3*bit - 1 for bit in x) + (-1,)
        assert all((price[i] - int(i == 0) > 0) == bool(x[i]) for i in range(k))
        for c in (1, 3):
            strict(price, scale(c, x + (0,)), terms[c])
    for x, y in permutations(words, 2):
        # The same supplied old term can be added to the entire identity.
        lo, hi = x + (0,), y + (0,)
        cross = add(lo, scale(3, hi))
        assert scale(4, cross) == add(scale(4, lo), scale(12, hi))
        assert lo != hi and lo in terms[1] and scale(3, hi) in terms[3]
    print("triangles: 1067 signed tests, 2916 strict coordinate gaps, "
          "81 terms per factor sum, 16 strict selections, 240 hidden crosses")


if __name__ == "__main__":
    assert __debug__, "run with assertions enabled"
    test()
