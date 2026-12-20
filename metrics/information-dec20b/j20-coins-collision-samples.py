"""Exact product checks for deterministic one-bit reports."""
from fractions import Fraction as F
from itertools import product
from math import prod


def answers(means):
    for bits in product((-1, 1), repeat=len(means)):
        yield bits, prod((1+b*m)/2 for b, m in zip(bits, means))


def check():
    # Two distinct columns separated by 1/4 of the total span. The two
    # extremal contaminations make the report means agree exactly.
    rows = [[F(10, 25), F(11, 25), F(14, 25)]]
    rows += [[1-x for x in rows[0]], [F(1, 2)]*3]
    p, q = [F(4, 5), 0, F(1, 5)], [F(1, 5), F(4, 5), 0]
    mid = [(x+y)/2 for x, y in zip(p, q)]
    laws = []
    for w in (p, q, mid):
        means = [sum((2*z-1)*x for x, z in zip(w, row)) for row in rows]
        laws.append(list(answers(means)))
    assert laws[0] == laws[1] == laws[2]
    assert sum(x*x for x in p) - sum(x*x for x in mid) >= F(9, 50)

    beta = F(1, 8)
    cases = 0
    for raw in ((1, 0, 0, 0), (0, 1, 1, 0), (1, 2, 3, 5)):
        w = [F(x, sum(raw)) for x in raw]
        means = [beta*sum(x * (-1)**((j & i).bit_count()) for i, x in enumerate(w))
                 for j in range(4) for _ in range(2)]
        mass = mean = square = F(0)
        for bits, prob in answers(means):
            y = sum(x*z for x, z in zip(bits[::2], bits[1::2])) / (4*beta**2)
            mass += prob
            mean += prob*y
            square += prob*y*y
            cases += 1
        assert mass == 1 and mean == sum(x*x for x in w)
        assert square - mean**2 <= 1/(4*beta**4)
    print("common transcript cells, paired records", len(laws[0]), cases)


if __name__ == "__main__":
    check()
