"""Arithmetic checks for recovering a coefficient and computing its grid."""
from fractions import Fraction as Q
from math import comb, prod


def choose(x, i):
    return 0 if i < 0 or i > x else comb(x, i)


def interpolate(k, target):
    return [prod(Q(target-i, j-i) for i in range(k+1) if j != i)
            for j in range(k+1)]


def test(k):
    c = comb(3*k, k)
    weights = interpolate(k, 3*k)
    assert sum(map(abs, weights)) <= 2**k*c
    for i in range(k+1):
        total = sum(a*choose(j, i)*choose(3*k-j, k-i)
                    for j, a in enumerate(weights))
        assert total == (c if i == k else 0)
    grid = interpolate(k, -1)
    for j in range(k+1):
        assert grid[j] == (-1)**j*comb(k+1, j+1)
        for h in range(k+1-j):
            # j source factors, h sink factors, independent uniform sets
            val = sum(grid[t]*choose(t, j)*choose(t+1, h)
                      for t in range(k+1))
            assert val == ((-1)**j if h == 0 else 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for degree in range(1, 33):
        test(degree)
    print("recovery, grid and sink cancellation passed for degrees 1 through 32")
