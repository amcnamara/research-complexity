"""Finite part of the surplus argument for arbitrary global questions."""
from fractions import Fraction
from math import comb


def shortfall(n):
    # n-2 constant words and t rows of binary strings.
    t = 4
    while comb(t-1, t//2-1) < n:
        t += 1
    return t-3


def sampling(n, k, q, t):
    d = k+t-1
    # The q nonsingleton positions can be enlarged to exactly q.
    error = (k+q)*n**q*sum(comb(d-q, j)*(n-1)**j for j in range(q))
    ratio = Fraction(q, t)
    return n**(k-1)*ratio**t + error*sum(ratio**i for i in range(t))


def all_cases(n, k, qmax):
    assert n >= 4 and k >= n and 0 <= qmax < k
    best = n**(k-1)  # m <= k
    for q in range(1, qmax+1):
        m = k+q
        # This is conditional on m < C_n(k) throughout.
        best = max(n**k-(n-1)**k,
                   best+(n-1)*n**(k-2),
                   sum(comb(m, j)*n**(j-1) for j in range(1, q+1)),
                   max((sampling(n, k, q, t) for t in range(2, q+1)), default=0))
    return best


if __name__ == "__main__":
    ratios = []
    for n in range(4, 256):
        q = shortfall(n)
        if n <= 8:
            assert q <= 3
            continue
        s = all_cases(n, n, q)
        assert s < n**n, (n, q)
        ratios.append((Fraction(s, n**n), n, q))
    print("Largest upper fraction, alphabet, surplus:", *max(ratios))
