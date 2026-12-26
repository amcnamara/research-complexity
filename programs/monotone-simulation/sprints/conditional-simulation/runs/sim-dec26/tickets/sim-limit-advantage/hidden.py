"""Finite controls for the equal-weight hiding and the monotone leaf averages."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial


def label_checks():
    single, separated = 0, 0
    for v in (4, 5, 6):
        edges = list(combinations(range(v), 2))
        n = len(edges)
        for w in range(3, v*v//4+1):
            triangle = [(0, 1), (0, 2), (1, 2)]
            yes = set((triangle+[e for e in edges if e not in triangle])[:w])
            no = set([e for e in edges if e[0] < v//2 <= e[1]][:w])
            assert len(yes) == len(no) == w
            pair_stats = []
            for g in (yes, no):
                masses = [0]*n
                both = 0
                for sigma in permutations(range(v)):
                    outcome = [tuple(sorted((sigma[i], sigma[j]))) in g
                               for i, j in edges]
                    both += outcome[0] and outcome[1]
                    for i, a in enumerate(outcome):
                        masses[i] += a
                assert all(z*n == factorial(v)*w for z in masses)
                for low, high in product((0, 1), repeat=2):
                    for z in masses:
                        assert n*((factorial(v)-z)*low+z*high) == (
                            factorial(v)*((n-w)*low+w*high))
                        single += 1
                pair_stats.append(both)
            separated += pair_stats[0] != pair_stats[1]
    assert separated
    return single, separated


def leaf_checks():
    # Compare a positive response on successive slices. The band oracle
    # is combined with actual raw positions and a second band.
    cases = 0
    for n in range(2, 9):
        for width in range(1, min(3, n)+1):
            for start, other in product(range(n+1), repeat=2):
                a = [0]*(n+1)
                b = [0]*(n+1)
                for x in range(2**n):
                    w = x.bit_count()
                    for counts, delay in ((a, width), (b, 0)):
                        via = ((x & 1) and w >= start+delay) or (
                            (x & 2) and w >= other+delay)
                        counts[w] += int(bool(via))
                u = [F(z, comb(n, j)) for j, z in enumerate(a)]
                v = [F(z, comb(n, j)) for j, z in enumerate(b)]
                assert all(x <= y for x, y in zip(u, v))
                assert all(v[j] <= u[j+width] for j in range(n-width+1))
                assert u == sorted(u)
                cases += 1
    return cases


if __name__ == "__main__":
    print("one-edge checks and separating wedge pairs", *label_checks())
    print("raw positive leaf examples", leaf_checks())
