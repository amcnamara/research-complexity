"""Exact examples for the exchangeable cover and its limits."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import sys

from core import basis, pivots
HERE = Path(__file__).resolve()
sys.path[:0] = [str(HERE.parents[4]), str(HERE.parents[1]/"cc-marginal-coupling"),
                str(HERE.parents[1]/"cc-marginal-quadratic")]
from background import observed
from faces import Grid, pairs, total, trade


def bank(s):
    n = 3**s
    r, k, h = 2*n, 6*n, 15+3*s
    blocks = [list(range(i*n, (i+1)*n)) for i in range(6)]
    T = {b[0] for b in blocks}
    L = 16*2**h
    residual = [(a+b, L+2**j) for j, (a, b) in enumerate(combinations(blocks, 2))]
    for j in range(s):
        for v in range(3):
            residual.append(([i for i in range(k) if i//(3**j) % 3 == v], 2**len(residual)))
    assert len(residual) == h
    clean = observed(r, residual, 0)
    assert min(clean[i][j] for i, j in combinations(range(k), 2)) >= L
    assert len(basis(dict(enumerate(clean)))) <= h
    K = 1 << (h+257)
    assert (8*r*K+31).bit_length() <= comb(k, 2)  # W = dJ is at least d.
    base = observed(r, residual, K)
    pool = sorted(set(range(k))-T)
    rng = Random(27)
    cases = []
    for _ in range(4):
        S = set(rng.sample(pool, 2*r))

        def increase(i, j):
            if i == j:
                if i in T:
                    return F(2*r*(2*r-1), r-1)
                return 6*(2*r-1)*int(i in S)
            if i in S and j in S:
                return 6*(r-2)
            return (2*r-1)*int((i in S and j in T) or (j in S and i in T))

        y = [[base[i][j]+K*increase(i, j) for j in range(k)] for i in range(k)]
        assert len({y[i][i] for i in range(k)}) == k
        assert all(sum(row) == r*row[i] for i, row in enumerate(y))
        mi = min(y[i][j] for i, j in combinations(range(k), 2))
        assert mi >= K+L
        mass = sum(y[i][j]-mi for i, j in combinations(range(k), 2))/comb(r, 2)
        single = sum(y[i][i]-mi*F(k-1, r-1) for i in T)
        inside = sum(y[i][j]-mi for i, j in combinations(T, 2))
        assert mass-single+inside < -L
        # Subtract fixed terms and the variable diagonal, leaving rank at most two.
        remainder = {i: [increase(i, j)-F(2*r*(2*r-1), r-1)*int(i == j and i in T)
                         -6*(r+1)*int(i == j and i in S) for j in range(k)]
                     for i in range(k)}
        assert len(basis(remainder)) == 2
        cases.append(S)
    assert len({frozenset(x) for x in cases}) == len(cases)
    return k, h, len(cases)


def near_uniform(r):
    k = 3*r
    C = 128*k**3
    x = [C+i for i in range(k)]
    Y = {(i, j): x[i]*x[j] for i, j in combinations(range(k), 2)}
    M = F(sum(Y.values()), comb(r, 2))
    H = [F(xi*(sum(x)-xi), r-1) for xi in x]
    assert len({u-xi**2 for u, xi in zip(H, x)}) == k
    a = F(r-2, k-2)
    b = a*F(r-3, k-3)
    D = 1-2*a+b
    S = [(u-a*M)/(1-a) for u in H]
    q = {(i, j): (v-(a-b)*(S[i]+S[j])-b*M)/D for (i, j), v in Y.items()}
    assert min(q.values()) > 0 and sum(q.values()) == M
    assert all(sum(v for e, v in q.items() if i in e) == S[i] for i in range(k))
    if r <= 5:
        weights = {frozenset(A): sum(q[e] for e in combinations(A, 2))/comb(k-2, r-2)
                   for A in combinations(range(k), r)}
        assert pairs(weights) == Y
    m = [[F(x[i]*x[j]) for j in range(k)] for i in range(k)]
    p, exceptional = pivots(m)
    assert len(p) == 2 and not exceptional
    return len(q)


def repair():
    grid = Grid(5, [(1, 1)]*2, markers=3)
    f, t = grid.fill[:2]
    count = 0
    for x in grid.cuts:
        shifts = [(grid.ends[i, 1-b][0], grid.markers[0], grid.B**11)
                  for i, b in enumerate(x)]
        actual = dict(grid.base)
        predicted = dict(grid.H)
        for j, (u, v, weight) in enumerate(shifts+[(*grid.markers[:2], 1)]):
            w = next(i for i in grid.markers if i not in (u, v))
            common = frozenset([w]+grid.fill[2:grid.r-1])
            for a, b, sign in [(u, t, -1), (v, f, -1), (f, t, 1), (u, v, 1)]:
                mask = common | {a, b}
                assert len(mask) == grid.r
                if sign < 0:
                    assert mask in grid.base
                actual[mask] = actual.get(mask, 0) + sign*weight
                assert actual[mask] >= 0
            predicted = total((1, predicted), (weight, trade(u, v, f, t)))
            assert pairs(actual) == predicted
            if j >= len(shifts)-1:
                count += 1
    return count


if __name__ == "__main__":
    print("three-cell full support (k, rank cap, layouts)", [bank(s) for s in (2, 3)])
    print("pair mixture slots", [near_uniform(r) for r in (3, 4, 5, 10, 20)])
    print("fixed ties and positive repairs", repair())
