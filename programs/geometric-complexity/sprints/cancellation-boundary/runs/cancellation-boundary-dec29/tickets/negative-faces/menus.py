"""Exhaustive finite checks of the quadratic price, ties and projection bound."""

from itertools import combinations, product
from math import prod


def wire(m, g, h, menu):
    side = m * g
    terms = {}
    for base in (0, side):
        for u, v in combinations(range(side), 2):
            if u // m != v // m:
                terms[base + u, base + v] = -2 * h**2
    for u, v in product(range(side), repeat=2):
        a = menu[g * (u // m) + v // m]
        if a >> (u % m) & a >> (v % m) & 1:
            terms[u, side + v] = 2 * h * (u % m == v % m) - 1
    return tuple((i, j, c) for (i, j), c in terms.items())


def check(m, g, h):
    alphabet = [a for a in range(1 << m) if a.bit_count() >= h]
    words = list(product(range(1 << m), repeat=2 * g))
    vertices = [tuple((x >> i) & 1 for x in word for i in range(m)) for word in words]
    ties = checked = probes = 0
    for menu in product(alphabet, repeat=g * g):
        terms = wire(m, g, h, menu)
        scores = {}
        for word, bits in zip(words, vertices, strict=True):
            score = sum(c * bits[i] * bits[j] for i, j, c in terms)
            # Recode all pair terms in a single XOR dictionary, clearing 2.
            assert 2 * score == sum(
                c * (bits[i] + bits[j] - (bits[i] ^ bits[j])) for i, j, c in terms
            )
            scores[word] = score
            left = [i for i in range(g) if word[i]]
            right = [i for i in range(g) if word[g + i]]
            win = False
            if len(left) == len(right) == 1:
                i, j = left[0], right[0]
                a = menu[g * i + j]
                x, y = a & word[i], a & word[g + j]
                win = x == y and x.bit_count() == h
            assert score <= h * h and (score == h * h) == win
            ties += win
            checked += 1
        assert max(scores.values()) == h * h
        for i, j in product(range(g), repeat=2):
            for x in range(1 << m):
                col = [0] * (2 * g)
                col[i] = col[g + j] = x
                t = (x & menu[i * g + j]).bit_count()
                assert h * h - scores[tuple(col)] == (h - t) ** 2
                probes += 1
    return checked, ties, probes


def boxes():
    # All subfamilies of a 3 by 3 menu. Independent weights count
    # disjoint columns, with a row of size k carrying weight 2^(2-k).
    alpha = (1, 2, 3)
    space = list(product(alpha, repeat=2))
    w = {a: 2 ** (2 - a.bit_count()) for a in alpha}
    assert sum(w.values()) == 3**2 - 2**2
    strict = 0
    for mask in range(1 << len(space)):
        sub = [z for i, z in enumerate(space) if mask >> i & 1]
        mass = sum(prod(w[a] for a in z) for z in sub)
        bound = prod(sum(w[x] for x in {z[i] for z in sub}) for i in (0, 1))
        assert mass <= bound
        strict += mass < bound
    diagonal = [(a, a) for a in alpha]
    assert all(len({x for x, y in diagonal if y == a}) == 1 for a in alpha)
    assert {x for x, _ in diagonal} == set(alpha)
    return 1 << len(space), strict


if __name__ == "__main__":
    for args in ((2, 2, 1), (3, 1, 1), (3, 1, 2), (3, 2, 2)):
        print(args, "scores, ties, columns", check(*args))
    print("families, strict containments", boxes())
