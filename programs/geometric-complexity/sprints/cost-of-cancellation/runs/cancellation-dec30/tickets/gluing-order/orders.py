"""Exact checks on the three-disk control only. Run with python3 -B orders.py."""

from itertools import combinations, permutations, product
from math import prod


def bits(n):
    return product((0, 1), repeat=n)


def check_chain():
    # Triangle i in each disk runs along rim edge i. Consecutive
    # triangles in the same disk meet on their common radial edge.
    chains = set()
    for chain in bits(9):
        if any(chain[3*j + i] != chain[3*j + (i+1) % 3]
               for i in range(3) for j in range(3)):
            continue
        boundary = tuple(sum(chain[3*j+i] for j in range(3)) % 2 for i in range(3))
        a, b, c = chain[::3]
        assert boundary == (a ^ b ^ c,) * 3
        chains.add((a, b, c))
    assert chains == set(bits(3))


def best(rows):
    rows = list(rows)
    value = max(v for v, _ in rows)
    return value, {word for v, word in rows if v == value}


def letter(score):
    return [(0, {(0,)}), (score, {(1,)})]


def glue(left, right):
    return [best((left[y][0] + right[y ^ z][0], u + v)
                 for y in (0, 1)
                 for u in left[y][1] for v in right[y ^ z][1])
            for z in (0, 1)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def parity(word):
    return sum(word) % 2


def check_prices():
    pair_winners = set()
    ties = [0, 0]
    for x in product(range(-2, 3), repeat=3):
        a, b, c = map(letter, x)
        both = glue(glue(a, b), c)
        assert both == glue(a, glue(b, c))
        assert both == [best((dot(x, w), w) for w in bits(3) if parity(w) == z)
                        for z in (0, 1)]
        ties[0] += sum(len(words) > 1 for _, words in both)
        if all(len(words) == 1 for _, words in both):
            even, odd = (next(iter(words)) for _, words in both)
            pair_winners.add((even, tuple(1-i for i in odd)))
        for t in range(-2, 3):
            priced = best((value + t*z, w + (z,))
                          for z, (value, words) in enumerate(both) for w in words)
            assert priced == best((dot(x+(t,), w), w)
                                  for w in bits(4) if not parity(w))
            ties[1] += len(priced[1]) > 1
    assert pair_winners == set(permutations((w for w in bits(3) if not parity(w)), 2))
    print("125 triples, 625 priced inputs. Ties among 250 fixed and 625 priced:", ties)


def check_two_cycles():
    # The intermediate states are whole two-bit words here.
    count = 0
    for x in product(range(-1, 2), repeat=6):
        for z in bits(2):
            left = best((dot(x, a+b+c), a+b+c)
                        for y in bits(2) for a in bits(2)
                        for b in [tuple(i ^ j for i, j in zip(y, a))]
                        for c in [tuple(i ^ j for i, j in zip(y, z))])
            right = best((dot(x, a+b+c), a+b+c)
                         for y in bits(2) for c in bits(2)
                         for b in [tuple(i ^ j for i, j in zip(y, c))]
                         for a in [tuple(i ^ j for i, j in zip(y, z))])
            blocks = [glue(glue(letter(x[i]), letter(x[2+i])), letter(x[4+i]))[z[i]]
                      for i in range(2)]
            separated = (sum(v for v, _ in blocks),
                         {tuple(q for pair in zip(u, v) for q in pair)
                          for u, v in product(*(words for _, words in blocks))})
            assert left == right == separated
            count += 1
    print(count, "two-cycle prices with request, all ties retained")


def check_geometry():
    vertices = [tuple(2*i-1 for i in w) for w in bits(4) if not parity(w)]
    axes = [u for u in vertices if u[0] == 1]
    assert len(axes) == 4 and all(dot(u, v) == 0 for u, v in combinations(axes, 2))
    assert all(tuple(-i for i in u) in vertices for u in axes)
    # Six times the volume of a corner tetrahedron of [-1,1]^3.
    def vol6(corners):
        rows = [v+(1,) for v in corners]
        return abs(sum(prod(rows[i][p[i]] for i in range(4)) *
                       (-1)**sum(p[i] > p[j] for i, j in combinations(range(4), 2))
                       for p in permutations(range(4))))
    volumes = [vol6(t) for t in combinations(product((-1, 1), repeat=3), 4)]
    assert len(volumes) == 70 and max(volumes) == 16
    print("8 signed vertices, 4 orthogonal axes, 70 tetrahedra, max 6-volume 16")


if __name__ == "__main__":
    check_chain()
    check_prices()
    check_two_cycles()
    check_geometry()
