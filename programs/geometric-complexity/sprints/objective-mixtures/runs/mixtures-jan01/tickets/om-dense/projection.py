"""Small exact tests for the invisible graph and rank alternatives."""
from fractions import Fraction as F
from itertools import combinations
from slices import rank_mod


def mat(n):
    # This tests the minor claim with one tied column, independently of
    # the asymptotic mask sizes. The chosen coordinate bid is zero at 0.
    c = []
    for i in range(n):
        row = [F(1, 200*n + i+j+2) for j in range(n)]
        c.append([x/sum(row) for x in row])
    t = [[int(i == 0)+F(1, 5000*(13+i+j)) for j in range(n)] for i in range(n)]
    bid = [0, -1, 1, 1] + [0]*(n-4)
    t[1][0] = t[2][0] + t[3][0]
    assert sum(b*t[i][0] for i, b in enumerate(bid)) == 0
    delta = F(1, 10**100)
    jmat = [[delta/(31+i+3*j) for j in range(n)] for i in range(n)]
    assert all(sum(row) < F(1, 100) for row in jmat)
    final = [[sum(c[i][l]*t[l][j] for l in range(n))-jmat[i][j]
              for j in range(n)] for i in range(n)]
    prime = 2147483647
    identity = [[F(i == j) for j in range(n)] for i in range(n)]
    rows = [[(x.numerator*pow(x.denominator, -1, prime)) % prime for x in row]
            for row in [[-x for x in row] for row in t] + identity + final]
    count = 0
    for basis in combinations(rows, n):
        assert rank_mod(basis, prime) == n
        count += 1
    return count


if __name__ == "__main__":
    print("nonzero minors", sum(mat(n) for n in (4, 5, 6)))
    tests = 0
    for k in range(3, 41):
        d = k*(k-1)//2
        for j in range(3*d+1):
            rank = min(j, d)
            excess = 10*k+j-rank
            left = d+6*k-rank
            assert excess <= 10*k or left <= 6*k
            tests += 1
    print("support size alternatives", tests)
