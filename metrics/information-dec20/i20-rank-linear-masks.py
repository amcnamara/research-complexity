"""Finite checks of normalized score masks."""
from itertools import product
from fractions import Fraction as F
from math import comb
import numpy as np


def partitions():
    # Four independent rate terms, some rows with zero rates.
    left = [[0, 0, 0, 0], [1, 0, 3, 1], [2, 4, 2, 0], [8, 0, 0, 3]]
    right = [[1, 0, 4, 0], [7, 4, 0, 1], [0, 1, 2, 1], [1, 1, 1, 3]]
    s, k = 4, 5
    # No ties across positive clocks for these small rational rates.
    primes = [101, 103, 107, 109]
    times = [[F(0)]+[F(d*d*primes[i]+i+1, primes[i]) for d in range(1, k+2)]
             for i in range(s)]
    cases = 0
    for a, b in product(left, right):
        x = [l*r for l, r in zip(a, b)]
        if sum(x) == 0:
            continue
        arrival = sorted((times[j][d]/x[j], j) for j in range(s) if x[j]
                         for d in range(1, k+1))
        assert len(set(t for t, _ in arrival)) == len(arrival)
        observed = [i for _, i in arrival[:k]]
        ref = tuple(observed.count(j) for j in range(s)), observed[-1]
        matches = []
        for d in product(range(k+1), repeat=s):
            if sum(d) != k:
                continue
            for j in range(s):
                if not d[j] or not x[j]:
                    continue
                cases += 1
                if all(times[i][d[i]] <= times[j][d[j]]*x[i]/x[j] < times[i][d[i]+1]
                       for i in range(s) if i != j):
                    matches.append((d, j))
        assert matches == [ref]
    print(f"{cases} exact clock cases checked")


def races():
    rng = np.random.default_rng(26)
    rates = np.array([[0., 1., 2., 2.], [3., 0., 1., 0.], [2., 4., 0., 2.]])
    k = 5
    ticks = np.cumsum(rng.exponential(size=(24000, 4, k)), axis=2)
    worst = 0.
    for x in rates:
        arrivals = np.divide(ticks, x[None, :, None], out=np.full_like(ticks, np.inf),
                             where=x[None, :, None] > 0)
        winners = np.argsort(arrivals.reshape(len(ticks), -1), axis=1)[:, :k]//k
        majority = ((winners < 2).sum(axis=1) > k/2).mean()
        p = x[:2].sum()/sum(x)
        exact = sum(comb(k, j)*p**j*(1-p)**(k-j) for j in range(3, k+1))
        worst = max(worst, abs(exact-majority))
    assert worst < .012
    print(f"common-clock majority max discrepancy {worst:.4g}")


def comparison():
    # Rare upper triangle x-y >= offset detected with margin 1/4.
    n, size = 32, 512
    labels = np.arange(size)
    offset = size-n
    bad = labels[:, None]-labels[None, :] >= offset
    assert np.sum(bad) == n*(n+1)//2
    assert np.linalg.matrix_rank(bad[-n:, :n].astype(float)) == n
    assert np.all(np.tril(bad[-n:, :n]) == bad[-n:, :n])
    assert np.all(bad[-n:, :n].diagonal())
    scores = [F(3)**(2*d-1) for d in range(-8, 9)]
    for d, odds in zip(range(-8, 9), scores):
        chance = odds/(1+odds)
        assert (chance <= F(1, 4) if d <= 0 else chance >= F(3, 4))
    print(f"triangular mask has {bad.sum()} bad cells and rank {n}")


if __name__ == "__main__":
    partitions()
    races()
    comparison()
