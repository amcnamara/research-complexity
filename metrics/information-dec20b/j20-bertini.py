"""Finite exact checks only. The Zariski density and phase claims require proof."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def determinant(rows):
    a = [list(row) for row in rows]
    value = F(1)
    for j, row in enumerate(a):
        assert row[j] != 0
        value *= row[j]
        for other in a[j+1:]:
            ratio = other[j]/row[j]
            for i in range(j, len(row)):
                other[i] -= ratio*row[i]
    return value


def wt(k):
    return 1 + F(1, 2**k) + F(1, 3**k)


def verify():
    for degree in range(1, 6):
        bases = [F(1, 2**a * 3**b) for a in range(degree+1)
                 for b in range(degree+1-a)]
        assert len(set(bases)) == len(bases)
        v = [[b**i for b in bases] for i in range(len(bases))]
        assert determinant(v) == prod(y-x for j, y in enumerate(bases) for x in bases[:j])
    assert determinant([[wt(i+j) for i in range(3)] for j in range(3)]) == F(1, 324)
    checks = 0
    for m in range(2, 65):
        z = sum(comb(2*m, k)*wt(k) for k in range(2*m+1))
        assert z == sum((1+b)**(2*m) for b in [F(1), F(1, 2), F(1, 3)])
        for i, j in product(range(m+1), repeat=2):
            assert wt(i+j) == 1 + F(1, 2**i)*F(1, 2**j) + F(1, 3**i)*F(1, 3**j)
            checks += 1
    print(f"5 Vandermonde tests, rank-three minor, 63 normalizers, {checks} entries")


if __name__ == "__main__":
    verify()
