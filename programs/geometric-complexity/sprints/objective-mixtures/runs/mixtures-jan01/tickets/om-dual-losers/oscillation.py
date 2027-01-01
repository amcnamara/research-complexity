"""Finite support, threshold and entropy identities on a direct mixture grid."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


def collision_cost(items):
    # Exponentiated denominator of the empirical entropy.
    return prod(f**f for f in Counter(items).values())


def check_entropy(values, fibers):
    denominator = prod(collision_cost(values[i] for i in line) for line in fibers)
    # Each of the three coordinates is uniform. Numerators cancel.
    assert denominator <= collision_cost(values)


def fixture(n):
    # Three tight r=3 masks have private pair coordinates (2,3),(4,5),(6,7).
    # Only the zero word is used. A small support of tangent planes supplies
    # a control gap table on the honest probability rows.
    grid = list(product(range(n), repeat=3))
    N = len(grid)
    probs = []
    for i, j, k in grid:
        raw = (101+i, 151+j, 201+k)
        probs.append(tuple(Q(x, sum(raw)) for x in raw))
    assert len(set(probs)) == N
    fibers = []
    for l in range(3):
        for v in product(range(n), repeat=2):
            line = [i for i, x in enumerate(grid) if x[:l]+x[l+1:] == v]
            assert len(line) == n
            fibers.append(line)

    def plane(a, b):
        return sum((2*x-y)*y for x, y in zip(a, b))

    gap = [[plane(a, a)-plane(a, b) for b in probs] for a in probs]
    for i, j in product(range(N), repeat=2):
        assert gap[i][j] == sum((x-y)**2 for x, y in zip(probs[i], probs[j]))
        assert (gap[i][j] == 0) == (i == j)
    # Shared factors for the gap via the two halves of its identity product.
    # Test both exact and nonzero diagonal errors after column normalization.
    M = max(map(max, gap))
    g = min(x for row in gap for x in row if x)
    b = 2*N
    eps = g*g/(32*b*b*M)
    rng = Random(1234)
    if n == 2:
        selections = list(range(1 << b))
    else:
        selections = [rng.getrandbits(b) for _ in range(127)]
    count = 0
    for shift in (0, eps):
        rows, cols = [], []
        rcut, ccut = (g/(2*b), g/(4*b*M)) if shift else (0, 0)
        for i in range(N):
            row = col = 0
            for j in range(N):
                s = max(gap[j])+shift
                row |= int((gap[i][j]+shift)/2 > rcut) << j
                row |= int(int(i == j)*s/2 > rcut) << (N+j)
                col |= int(int(i == j) > ccut) << j
                col |= int((gap[j][i]+shift)/s > ccut) << (N+j)
            rows.append(row)
            cols.append(col)
        for i, j in product(range(N), repeat=2):
            assert bool(rows[i] & cols[j]) == (i != j)
        for mask in selections:
            key = [(x & mask) | (y & ~mask) for x, y in zip(rows, cols)]
            assert len(set(key)) == N
            if count % 127 == 0:
                sub = rng.getrandbits(b)
                check_entropy([v & sub for v in key], fibers)
                for line in fibers:
                    changes = sum(((key[i] ^ key[j]) & sub).bit_count()
                                  for i, j in zip(line, line[1:]))
                    assert len({key[i] & sub for i in line}) <= 1+changes
            count += 1
    return count


def all_events():
    # Every binary output on the independent 2x2x2 input grid.
    grid = list(product(range(2), repeat=3))
    fibers = [[i for i, x in enumerate(grid) if x[:l]+x[l+1:] == v]
              for l in range(3) for v in product(range(2), repeat=2)]
    for values in product(range(2), repeat=8):
        check_entropy(values, fibers)


if __name__ == "__main__":
    all_events()
    print("tested mixed keys", sum(fixture(n) for n in (2, 3, 4)))
