"""Prefix restriction, run moments and a fixed-link exception, all exact."""
from collections import defaultdict
from itertools import product
from fractions import Fraction as F

from chunk import records
from run import intervals


def words(q, blocks, step):
    for choice in product(range(q), repeat=blocks):
        offset = (q-1)*step+1
        yield choice, sum(((1 << (step*j))-1) << (i*offset) for i, j in enumerate(choice))


def moment(x, y, value):
    d = x ^ y
    runs = intervals(d)
    edges = d & (d >> 1)
    # gamma[j] is the sum of Fourier numerators on edge subsets of size j.
    gamma = defaultdict(int)
    aligned = 0
    poly = defaultdict(int)
    z = d
    while True:
        s = (x & ~d) | z
        g = value(s, s ^ d)
        walls = edges & (z ^ (z >> 1))
        poly[(edges ^ walls).bit_count()] += g
        if not walls:
            aligned += g
        subset = edges
        while True:
            gamma[subset.bit_count()] += g*(-1)**((walls & subset).bit_count())
            if not subset:
                break
            subset = (subset-1) & edges
        if not z:
            break
        z = (z-1) & d
    assert len(runs) == d.bit_count()-edges.bit_count()
    assert poly[edges.bit_count()] == aligned
    assert sum(gamma.values()) == aligned*(2**edges.bit_count())
    for a in (1, 2, 5):
        assert sum(u*a**j for j, u in poly.items()) == sum(
            v*(a-1)**j*(a+1)**(edges.bit_count()-j)
            for j, v in gamma.items()) / F(2**edges.bit_count())
    return aligned, poly, gamma


def restriction(q, blocks, step, chunk):
    k = blocks*((q-1)*step+1)-1
    directions = {}
    for key, rows in records(k, chunk).items():
        for word, sign, _ in rows:
            if all(not u % 2 for u in word):
                z = sum((a >> 1) << i for i, a in enumerate(word))
                directions[z] = (key, sign)
    def value(x, y):
        hx, a = directions[x]
        hy, b = directions[y]
        return a*b if hx == hy else 0
    letters = list(words(q, blocks, step))
    grouped = defaultdict(int)
    examples = {}
    for i, x in letters:
        for j, y in letters:
            key = tuple(tuple(sorted((a, b))) for a, b in zip(i, j))
            grouped[key] += value(x, y)
            examples[key] = (x, y)
    for key, (x, y) in examples.items():
        v, spectrum, gamma = moment(x, y, value)
        assert grouped[key] == v == int(x == y)
        if x != y:
            assert not any(spectrum.values()) and not any(gamma.values())
    return len(examples)


def exception():
    # Normalized 00,11 and 10,01 inner products are 1/sqrt(2) and -1.
    # Store coefficients by the basis 1, sqrt(2).
    def entry(x, y):
        assert x ^ y == 3
        return (0, F(1, 2)) if x in (0, 3) else (-1, 0)
    terms = [moment(0, 3, lambda x, y: entry(x, y)[i]) for i in range(2)]
    (u, p, _), (v, q, _) = terms
    assert u == 0 and v == 1
    assert p[0]+2*q[1] == p[1]+q[0] == 0
    assert p[0]+p[1] != 0
    print("exception coefficients", p[0], q[1])


if __name__ == "__main__":
    total = sum(restriction(*case) for case in
                [(2, 3, 1, 1), (3, 2, 1, 2), (4, 2, 1, 2), (2, 2, 3, 2)])
    print("prefix coefficient classes", total)
    exception()
