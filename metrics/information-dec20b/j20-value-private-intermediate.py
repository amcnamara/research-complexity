"""Exact finite tests of occupancy, product covariance and the walk truncation."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def collisions():
    labels = list(product(range(3), repeat=2))
    maps = [[(a*i+b*j) % 3 for i, j in labels]
            for a, b in ((0, 1), (1, 0), (1, 1), (1, 2))]
    lost = {}
    for active in product((0, 1), repeat=9):
        k = sum(active)
        loss = sum(k-len({row[i] for i in range(9) if active[i]}) for row in maps)
        assert 0 <= loss <= comb(k, 2)
        if k == 2:
            assert loss == 1
        lost[active] = loss
    # For each vector of hit probabilities strictly below one, normalize
    # x_i = -q log(1-hit_i) by choosing q. Identity (4) divided by q.
    cases = 0
    for start, step in product(range(8), repeat=2):
        hits = [F((start+i*step) % 8, 8) for i in range(9)]
        if sum(hits) == 0:
            continue
        lhs = 0
        for row in maps:
            folded = sum(1-prod(1-hits[i] for i in range(9) if row[i] == j)
                         for j in range(3))
            lhs += sum(hits)-folded
        rhs = sum(loss*prod(p if b else 1-p for p, b in zip(hits, active))
                  for active, loss in lost.items())
        assert lhs == rhs
        cases += 1
    return len(lost), cases


def private(n, q, p):
    beta = F(1, 8)
    m = len(p)
    signs = [[(-1)**(s+(w & i).bit_count()) for i in range(m)]
             for w, s in product(range(4), (0, 1))]
    rows = [[(1+beta*z[i])/8 for z in signs] for i in range(m)]
    assert all(sum(row) == 1 for row in rows)
    assert all(2*max(col) <= 3*min(col) for col in zip(*rows))
    law = [sum(a*b for a, b in zip(p, col)) for col in zip(*rows)]
    y = [[v/beta for v in z] for z in signs]
    cov = [[F(i == j)/beta**2 - p[i]*p[j] for i in range(m)] for j in range(m)]
    for i in range(m):
        assert sum(a*b[i] for a, b in zip(law, y)) == p[i]
        for j in range(m):
            assert sum(a*(b[i]-p[i])*(b[j]-p[j]) for a, b in zip(law, y)) == cov[i][j]
    base = [1-x/(n*q) for x in p]
    center = sum(x-q+q*r**n for x, r in zip(p, base))
    actual = mean = 0
    for word in product(range(8), repeat=n):
        mass = prod(law[k] for k in word)
        estimate = sum(sum(y[k][i] for k in word)/n-q +
                       q*prod(1-y[k][i]/(n*q) for k in word) for i in range(m))
        mean += mass*estimate
        actual += mass*(estimate-center)**2
    assert mean == center
    theory = 0
    for j in range(1, n+1):
        coeff = [(1-r**(n-1))/n if j == 1 else q*(-1/(n*q))**j*r**(n-j)
                 for r in base]
        second = sum(coeff[i]*coeff[k]*cov[i][k]**j
                     for i, k in product(range(m), repeat=2))
        assert 0 <= second <= sum(a*a for a in coeff)/beta**(2*j)
        theory += comb(n, j)*second
    assert actual == theory
    return 8**n


def walk():
    cases = 0
    for k in range(17):
        law = [(2*i-k, F(comb(k, i), 2**k)) for i in range(k+1)]
        assert sum(j**4*p for j, p in law) == 3*k*k-2*k
        for t in range(11):
            x = 1-2*F(t, 10)
            basis = [1, x]
            for _ in range(k):
                basis.append(2*x*basis[-1]-basis[-2])
            assert sum(p*basis[abs(j)] for j, p in law) == x**k
            for degree in range(1, 9):
                truncated = sum(p*basis[abs(j)] for j, p in law if abs(j) < degree)
                assert abs(truncated-x**k)*degree**4 <= 3*k*k-2*k
                cases += 1
    return cases


if __name__ == "__main__":
    print("sets and normalized occupancy laws", collisions())
    print("private transcripts", sum(private(3, q, p)
          for q in (F(1), F(2)) for p in product((F(0), F(1, 2), F(1)), repeat=3)
          if sum(p) == 1))
    print("walk truncations", walk())
