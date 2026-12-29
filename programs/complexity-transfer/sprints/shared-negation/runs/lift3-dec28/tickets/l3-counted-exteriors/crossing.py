"""Exact controls for count flows, the critical term and the small oracle."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb


def prob(n, r, k, j):
    if 0 <= j <= r and 0 <= k - j <= n - r:
        return Q(comb(r, j) * comb(n - r, k - j), comb(n, k))
    return Q(0)


def controls():
    total = blind = zero = price = 0
    for n in range(4, 35, 2):
        m = n//2
        for r in range(n+1):
            table = [[prob(n, r, k, i) for i in range(r+2)]
                     for k in range(m, n+1)]
            tails = []
            for row in table:
                assert sum(row) == 1
                t = [Q(0)] * (r+3)
                for i in range(r, -1, -1):
                    t[i] = t[i+1] + row[i]
                tails.append(t)
            for i in range(r+1):
                paid = Q(0)
                for d in range(1, m+1):
                    paid += table[d-1][i] * Q(r-i, m-d+1)
                    test = tails[0][i] - tails[d][i+1]
                    assert test == table[0][i] - paid
                    total += 1
                    if n-r < d:
                        assert test <= 0
                        blind += 1
                    if i == 0 and 0 < r < n:
                        first = sum(-Q(2, r) + Q(4*j, n-r) for j in range(d))
                        assert first == Q(2*d*(d*r-n), r*(n-r))
                        if d*r == n:
                            assert first == 0
                            zero += 1
                    if 2*d*r == n and i == r//2:
                        if r == 1:  # linear displacement, full top mask
                            assert d == m and test == 0
                        else:
                            assert test > 0
                        price += 1
    return total, blind, zero, price


def averaging():
    # Every input weight, every fixed input, every retained size and cutoff.
    count = 0
    for n in range(4, 10):
        basis = [set(z) for r in range(n+1) for z in combinations(range(n), r)]
        for r in range(n+1):
            exteriors = [e for e in basis if len(e) == r]
            for word in basis:
                hist = [0] * (r+1)
                for e in exteriors:
                    hist[len(e & word)] += 1
                for i in range(r+1):
                    assert Q(hist[i], len(exteriors)) == prob(n, r, len(word), i)
                    count += 1
    return count


if __name__ == "__main__":
    print("flows, blind, critical, half-threshold", controls())
    print("averaging controls", averaging())
