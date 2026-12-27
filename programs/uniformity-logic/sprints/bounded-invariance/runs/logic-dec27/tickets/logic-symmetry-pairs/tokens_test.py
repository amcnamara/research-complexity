"""Endpoint signs on fixed small diagrams. No logical input."""

from itertools import combinations, permutations, product
from math import factorial


def tokens(edges):
    return [(v, i, end) for i, a, b in edges
            for end, v in enumerate((a, b))]


def weight(word):
    assert len(set(word)) == len(word) and len(word) % 2 == 0
    inv = sum(t > u for j, t in enumerate(word) for u in word[j+1:])
    return (-1)**(inv + len(word)//2)


def insertion(old, fresh):
    return weight(fresh) * (-1)**sum(x > y for x in set(old) for y in fresh)


def marked_sum(tables):
    # Mark arbitrary subsets, then check balance for every symbol and vertex.
    full = [(j, a, b) for j, arcs in enumerate(tables) for a, b in arcs]
    result = 0
    for bits in product((0, 1), repeat=len(full)):
        choice = [e for e, bit in zip(full, bits) if bit]
        if {(j, a) for j, a, b in choice} != {(j, b) for j, a, b in choice}:
            continue
        w = weight(tokens(choice))
        assert w == weight(tokens(reversed(choice)))
        result += w
    return result


def permutations_with_cut(n):
    # All partial injections with n-1 nonloop edges.
    for subset in combinations(range(n), n-1):
        for image in permutations(range(n), n-1):
            edges = tuple(zip(subset, image))
            if all(a != b for a, b in edges):
                yield edges


def triples():
    cases = accepted = 0
    for n in (1, 2, 3):
        lines = {frozenset(zip(p, p[1:])) for p in permutations(range(n))}
        assert len(lines) == factorial(n)
        for tables in product(permutations_with_cut(n), repeat=3):
            expected = all(frozenset(t) in lines for t in tables)
            assert marked_sum(tables) == expected
            accepted += expected
            cases += 1
    print("three symbols, local tables and spanning triples", cases, accepted)


def blocks():
    for nmarks in (1, 2, 3):
        signs = []
        for targets in ((3, 4), (4, 3)):
            arcs = [(j, a, b) if j != 1 else (j, b, a)
                    for a, b in zip((1, 2), targets) for j in range(nmarks)]
            signs.append(weight(tokens(arcs)))
        assert signs[0] == (-1)**nmarks * signs[1]
        print("number of marks, two signs", nmarks, signs)
    # A mixture of coinciding, opposite and unrelated marked edges,
    # including a partly exposed directed triangle.
    table = [(0, 0, 1), (1, 1, 0), (2, 0, 1), (0, 1, 2),
             (0, 2, 0), (1, 0, 3), (2, 1, 3), (1, 3, 2)]
    tests = 0
    for bits in product((0, 1, 2), repeat=len(table)):
        old = tokens(e for e, b in zip(table, bits) if b == 1)
        new = tokens(e for e, b in zip(table, bits) if b == 2)
        assert weight(old + new) == weight(old) * insertion(old, new)
        for i in range(3):
            swap = {i: i+1, i+1: i}
            moved = [(swap.get(v, v), j, z) for v, j, z in old]
            a, b = [sum(x[0] == t for x in old) for t in (i, i+1)]
            assert weight(moved) == weight(old)*(-1)**(a*b)
        tests += 1
    print("prefix/append splits", tests)


if __name__ == "__main__":
    blocks()
    triples()
