"""Replay local subdivision, tie, price and matching controls. No cover search."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def simplices(dim, length):
    """Unit simplex chains in ordered coordinates, written in vertex weights."""
    for start in product(range(length), repeat=dim):
        for order in permutations(range(dim)):
            u = list(start)
            chain = []
            for j in range(dim+1):
                if u != sorted(u):
                    break
                levels = [length, *reversed(u), 0]
                chain.append(tuple(x-y for x, y in zip(levels, levels[1:])))
                if j < dim:
                    u[order[j]] += 1
            else:
                yield tuple(sorted(chain))


def mesh():
    total = 0
    for length in (1, 2, 3, 5, 10):
        cells = list(simplices(3, length))
        assert len(set(cells)) == len(cells) == length**3
        stars = Counter(v for cell in cells for v in cell)
        assert max(stars.values()) <= 48
        facets = Counter(face for cell in cells for face in combinations(cell, 3))
        assert set(facets.values()) <= {1, 2}
        assert sum(k == 1 for k in facets.values()) == 4*length**2
        boundary = set(simplices(2, length))
        for i in range(4):
            projected = {tuple(v[:i] + v[i+1:] for v in face)
                         for face, count in facets.items()
                         if count == 1 and all(v[i] == 0 for v in face)}
            assert projected == boundary
        total += len(cells)
    return total


def local_faces(n):
    # Read the interleaved row as a path with all distance-one and -two edges.
    bits = [(i, k) for i in range(n) for k in range(2*n-1)]
    directed = {(i, j): (i, 2*k+1) for i in range(n)
                for k, j in enumerate(v for v in range(n) if v != i)}
    edges = [(a, b) for a, b in combinations(bits, 2)
             if a[0] == b[0] and b[1] - a[1] <= 2]
    cross = [(directed[i, j], directed[j, i]) for i, j in combinations(range(n), 2)]
    edges += cross
    assert len(bits) + len(edges) == 13 * comb(n, 2)

    def reading(s):
        return [int(a in s) for a in bits] + [int((a in s) ^ (b in s)) for a, b in edges]

    x, y = cross[0]
    # For every other edge, exhibit four tied readings whose alternating
    # difference is supported on just that edge.
    tested = 0
    for j, (a, b) in enumerate(edges):
        if (a, b) == (x, y):
            continue
        fixed = {x} if y in (a, b) else set()
        words = [fixed, fixed | {a}, fixed | {b}, fixed | {a, b}]
        assert all(y not in w or x in w for w in words)
        diff = [r - s - t + u for r, s, t, u in zip(*(reading(w) for w in words))]
        assert diff[len(bits) + j] == -2 and sum(map(abs, diff)) == 2
        tested += 1
    return tested


def ties():
    for Q in range(1, 12):
        smallest = None
        for a, b, c in product(range(-Q-1, Q+2), repeat=3):
            if (Q+1)*a == -Q*b == -Q*c and Q*(b+c) < 0:
                norm = max(abs(a), abs(b), abs(c))
                smallest = norm if smallest is None else min(smallest, norm)
        assert smallest == Q+1
    return 11


def matching():
    total = 0
    # Two complementary edge pairs. The repeated prices are arbitrary
    # signed integers in a radius-one box.
    for weights in ((F(1, 2),)*2, (F(1, 4),)*2, (F(2, 3), -F(3, 5))):
        amplitude = sum(map(abs, weights))
        errors = set()
        for q in product((-1, 0, 1), repeat=8):
            old = [sum(u*v for u, v in zip(weights, q[i:i+2]))
                   for i in range(0, 8, 2)]
            first, second = sum(old[:2]), sum(old[2:])
            errors.add(abs(max(first, second) - (first+second)/2 - amplitude))
            total += 1
        assert max(errors) == amplitude
    return total


def price_maps():
    for length in (1, 2, 3, 11, 1009):
        for h in (1, length, length**2):
            alpha = F(1, h)
            for w in (-31, -1, 0, 2, 31):
                q = [w]+[0]*(length-1) if h == 1 else [w*(h//length)]*length
                assert sum(q)*alpha == w
            assert sum([31]*length)*alpha == F(length*31, h)
    # A rational shrink with more denominator bits than the price radius.
    M, B = 78, 2**70
    assert F(M*B, M*B+1) < 1


if __name__ == "__main__":
    price_maps()
    print("tetrahedra", mesh())
    print("outside XOR isolations", sum(local_faces(n) for n in (4, 6)))
    print("tie multipliers", ties())
    print("matching prices", matching())
