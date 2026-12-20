"""Exact checks of the obstruction moments and parity derivatives."""
from itertools import product, combinations
from fractions import Fraction as F
from math import comb, prod


def obstruction(n):
    # E[Y^r] under uniform for Y=(sum of signs)^2/n
    m = [sum(comb(n, k) * F((2*k-n)**2, n)**j
             for k in range(n+1)) / (2**n) for j in range(4)]
    assert m[:3] == [1, 1, 3-F(2,n)]
    assert m[3] == 15 - F(30,n) + F(16,n*n)
    assert m[2] + m[3] <= 18


def local(k):
    # Every nonempty product of triple parities is orthogonal to
    # every first and second field derivative of the uniform density.
    n = 3*k
    pairs = list(combinations(range(n), 2))
    count = 0
    for mask in range(1, 1 << k):
        moments = [0] * (1+n+len(pairs))
        for x in product((-1, 1), repeat=n):
            parity = prod(s for i, s in enumerate(x) if mask >> (i//3) & 1)
            for j, val in enumerate((1, *x, *(x[a]*x[b] for a, b in pairs))):
                moments[j] += parity * val
        assert all(t == 0 for t in moments)
        count += len(moments)
    return count


if __name__ == "__main__":
    for size in (2, 3, 8, 17, 128, 513, 1024):
        obstruction(size)
    print("7 binomial moment checks passed")
    print(sum(local(k) for k in range(1, 5)), "parity orthogonalities passed")
