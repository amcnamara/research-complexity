"""Adversarial finite search, not an upper bound. NumPy plus exact integer rescoring."""

from itertools import combinations
from math import comb

import numpy as np


def features(n):
    words = np.arange(4**n, dtype=np.int64)
    spins = 1 - 2 * ((words[:, None] >> np.arange(2*n)) & 1)
    g = 2 * ((spins[:, :n].prod(axis=1) == 1) & (spins[:, n:].prod(axis=1) == 1)) - 1
    cols = list(spins.T) + [spins[:, i] * spins[:, j] for i, j in combinations(range(2*n), 2)]
    return spins, np.array(cols).T.copy(), g


def square(w, offset):
    # Score -(w.x - offset)^2 up to an additive constant.
    return np.array([2*offset*v for v in w] + [-2*a*b for a, b in combinations(w, 2)])


def central(n):
    w = [1]*n
    if (n//2) % 2:
        w[0] = -1
    return square(w + [0]*n, n % 2) + square([0]*n + w, n % 2)


def optimum(scores, g):
    # Sort all words, disallow splitting ties.
    order = np.argsort(-scores, axis=1, kind="stable")
    value = g[order].cumsum(axis=1)
    sorted_scores = np.take_along_axis(scores, order, axis=1)
    value[:, :-1][sorted_scores[:, :-1] == sorted_scores[:, 1:]] = -len(g)
    return value.max(axis=1).clip(min=0)


def run(n, rng, steps, population):
    spins, basis, g = features(n)
    target = comb(n, n//2)**2
    base = central(n)
    assert optimum((basis @ base)[None, :], g)[0] == target
    family = rng.integers(-15, 16, size=(population, len(base)))
    family[0] = 4*base
    for i in range(1, population//2):
        w = rng.integers(-2, 3, size=2*n)
        family[i] = square(w, rng.integers(-3, 4))
    best = optimum(family @ basis.T, g)
    for _ in range(steps):
        # Small dense, sparse, and rank-one changes to arbitrary interactions.
        trial = family + rng.integers(-2, 3, size=family.shape) * (
            rng.random(family.shape) < rng.random((population, 1))**2)
        i = rng.integers(0, population)
        trial[i] = family[i] + rng.choice([-1, 1]) * square(
            rng.integers(-1, 2, size=2*n), rng.integers(-1, 2))
        fresh = optimum(trial @ basis.T, g)
        family[fresh >= best] = trial[fresh >= best]
        best = np.maximum(best, fresh)
    champion = family[np.argmax(best)]
    scores = basis @ champion
    # Recheck without sorting, at each distinct strict cutoff.
    assert max([0] + [sum(int(y) for y in g[scores >= t]) for t in set(scores)]) == best.max()
    print(n, "words", len(spins), "trials", (steps+1)*population,
          "max", best.max(), "central", target)
    if best.max() > target:
        print("exception", champion.tolist())


if __name__ == "__main__":
    random = np.random.default_rng(246)
    for size, steps in [(3, 400), (4, 300), (5, 200), (6, 100)]:
        run(size, random, steps, 40)
