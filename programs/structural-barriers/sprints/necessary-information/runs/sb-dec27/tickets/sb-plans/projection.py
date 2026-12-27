"""Exact matrix and projection checks for stability.md."""
from fractions import Fraction as Q
from itertools import product


def inverse():
    # Work in answer coordinates where the backward operator is a product.
    k = [[Q(2**(3 - (i ^ j).bit_count()), 27) for j in range(8)]
         for i in range(8)]
    l = [[(-1)**(i ^ j).bit_count() * 2**(3 - (i ^ j).bit_count())
          for j in range(8)] for i in range(8)]
    for i, j in product(range(8), repeat=2):
        assert sum(k[i][a] * l[a][j] for a in range(8)) == int(i == j)
    assert all(sum(map(abs, row)) == 27 for row in l)


def coefficients(values):
    return [Q(sum(v * (-1)**((a & z).bit_count()) for z, v in enumerate(values)), 64)
            for a in range(64)]


def projection():
    # Two outside triples encoded in a six-bit integer z. The local truth
    # x is held fixed. These are test functions, not a feasible protocol.
    counts = 0
    for x in range(8):
        def value(z):
            a, b = z % 8, z // 8
            signal = (a + (x ^ b) + (a & b)) % 8
            return ((signal >> 1) & 1) - (signal & 1)

        score = [value(z) for z in range(64)]
        plan = [(-1)**((z & (z >> 3) ^ x).bit_count()) for z in range(64)]
        r, f = coefficients(score), coefficients(plan)
        assert sum(a*b for a, b in zip(r, f)) == Q(sum(a*b for a, b in zip(score, plan)), 64)
        for t in (Q(0), Q(1, 11), Q(1, 2), Q(1)):
            predicted = sum(c*c*(1-t)**(int(a % 8 != 0) + int(a // 8 != 0))
                            for a, c in enumerate(r))
            actual = Q(0)
            for first, second in product((0, 1), repeat=2):
                hidden = first + second
                mask = 63 ^ (7*first + 56*second)
                subtotals = {}
                for z, v in enumerate(score):
                    subtotals[z & mask] = subtotals.get(z & mask, 0) + v
                mean_sq = Q(sum(v*v for v in subtotals.values()), 64 * 8**hidden)
                actual += t**hidden * (1-t)**(2-hidden) * mean_sq
            assert actual == predicted
            counts += 1
    print("8x8 inverse, row norm 27 and", counts, "projection identities passed")


if __name__ == "__main__":
    inverse()
    projection()
