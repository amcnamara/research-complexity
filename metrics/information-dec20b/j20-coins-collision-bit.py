"""Small exact bipartite collision designs. Only private randomness is sampled."""
from fractions import Fraction as F
from itertools import product
from math import prod


def check(a):
    beta = F(1, 8)
    # Four orthogonal codewords on a 2-by-2 grid, padded for larger tests.
    def sign(i, j, x):
        return (-1)**(((2*i+j) & x).bit_count())

    choices = list(product(range(a), repeat=2*a))
    total = 0
    incidences = [[0]*a for _ in range(a)]
    count2 = 0
    for picks in choices:
        hits = [(i, j) for i, j in enumerate(picks[:a]) if picks[a+j] == i]
        count2 += len(hits)**2
        for i, j in hits:
            incidences[i][j] += 1
    assert all(z*a*a == len(choices) for row in incidences for z in row)
    assert F(count2, len(choices)) == 1 + F(a-1, a)**2
    if a != 2:
        return len(choices), total

    for raw in ((1, 0, 0, 0), (0, 1, 1, 0), (1, 2, 3, 5)):
        p = [F(x, sum(raw)) for x in raw]
        expectation = moment = mass = F(0)
        for picks in choices:
            edges = [(i, j) for i, j in enumerate(picks[:a])]
            edges += [(i, j) for j, i in enumerate(picks[a:])]
            means = [beta*sum(px*sign(i, j, x) for x, px in enumerate(p))
                     for i, j in edges]
            for signs in product((-1, 1), repeat=2*a):
                weight = prod((1 + s*m)/2 for s, m in zip(signs, means)) / len(choices)
                estimate = sum(signs[i]*signs[a+j] for i, j in edges[:a]
                               if picks[a+j] == i)/beta**2
                mass += weight
                expectation += weight*estimate
                moment += weight*estimate**2
                total += 1
        assert mass == 1 and expectation == sum(px**2 for px in p)
        assert moment <= 2 / beta**4
    return len(choices), total


if __name__ == "__main__":
    for size in (1, 2, 3, 4):
        print("side, index choices, full reports", size, *check(size))
